"""Single supervised left wall / right inside corner pass, using C1 sweeps.

Only a continuously fitted, stationary side plane gets the tire-based spacing
during forward travel. Pivoting and all other returns use the indoor buffers.
The body frame origin is the drive axle midpoint, x forward and y left.
"""
from dataclasses import dataclass
import math

import cv2
import numpy as np

from .indoor import CELL, Lost, Room, cells, rotate

TIRE_REACH = .185
GAP = .045
TRACK = TIRE_REACH + GAP
# The floor sits 30 mm beyond the tire reach: the C1's full 30 mm accuracy
# allowance (observed wall scatter is ~10 mm). Track is only 15 mm above
# this floor, so floor breaches are debounced by persistence in _side() and
# _forward_clear(); a return inside the tire reserve itself still stops
# instantly. Never classify an object by fitting it away below this floor.
MIN_SIDE = TIRE_REACH + .030
# A wall-line return inside the reserve pauses the robot, and only stops the
# run when seen on this many consecutive scans. A single C1 spike (spec is
# +/-30 mm) must not end a trial; a real persistent protrusion still does.
CLOSE_CONFIRM_SCANS = 3
# Same persistence idea for a lost wall fit: one dropped C1 bin can empty a
# consensus gate for a single sweep. Hold still for this many consecutive
# fit failures (~0.5 s at 10 Hz) before giving up on the wall. Motion is
# zero throughout, and a refit must still match the tracked wall plane.
WALL_LOSS_CONFIRM_SCANS = 5
# And the same for corridor/side hazards: a wall return a few mm outside
# the wall-line band is classified as an off-line point and used to veto
# the run on one sweep. Pause instead, and stop only if the hazard is
# present on this many consecutive scans. Motion is zero while paused.
HAZARD_CONFIRM_SCANS = 3
# The fitted-wall floor itself (tire gap / sharp approach in _side) gets the
# same treatment: pause at zero, stop only on the FLOOR_CONFIRM_SCANS-th
# consecutive breach. At the 45 mm track the margin above the floor is
# smaller than C1 scatter, so a one-scan dip must not end the run; a wall
# genuinely parked inside the reserve still stops it.
FLOOR_CONFIRM_SCANS = 3
# Self-repositioning: a floor/close breach that persists while stationary is
# real geometry (the robot is parked too close or too nose-in), not noise.
# Instead of ending the run, enter "Recover": drive a slow forward arc away
# from the wall until the gap is back in a healthy band, then re-Acquire.
# Bounded: a few attempts per run and a per-attempt timeout, and any lost fit
# or persistent hazard during recovery still stops the run.
RECOVER_MAX_ATTEMPTS = 3
RECOVER_TARGET_GAP = .060
RECOVER_TIMEOUT_S = 12.
# Blind back-out fallback. Only when the forward recovery arc cannot start
# because a lateral/front hazard blocks it, the robot may instead reverse a
# short, bounded distance: it reverses while every return stays outside a
# conservative rear+side envelope, for at most BACKOUT_MAX_DIST measured in
# pose space or BACKOUT_TIMEOUT_S, then re-Acquires. The user explicitly
# sanctioned this exception to the historical no-reverse rule for corner
# recovery only; reverse remains forbidden everywhere else. The 8% cap is
# below the 12% trial cap and keeps the blind leg slow.
BACKOUT_MAX_DIST = .18
BACKOUT_TIMEOUT_S = 6.
BACKOUT_WHEEL = 8
# Rear/side envelope for the blind leg: any non-wall return inside this
# box (behind the axle midpoint, to either side) pauses the back-out.
# Wider than the tire reserve because reversing is blind. The tracked
# left wall itself is excluded: parallel returns on the wall plane stay
# the same distance away while reversing straight back.
BACKOUT_REAR = .55
BACKOUT_SIDE = .42
# Wall-line band: returns within this distance of the fitted wall plane
# count as wall, not obstacle. Base 13 mm is the C1 near-field fit scatter;
# the per-metre tangent term covers fit-angle error growing ahead of the
# robot. The far side (behind the plane, projection > wall distance) is
# wider still — field returns there bend up to ~25 mm off-plane at
# tangent 0.32 m (runs ...434/...918 died at 57 mm gap on a +25 mm return
# vs a 24 mm band), and a return behind the wall plane cannot be an
# obstacle between robot and wall. The near side keeps the old band, so
# a genuine protrusion toward the robot still vetoes.
WALL_BAND_BASE = .013
WALL_BAND_NEAR = .035
WALL_BAND_FAR = .075
RELEASE = 1.22
TURN_AT = .66
INTERCEPT = .60
# Follow approach shaping: desired heading offset per metre of gap error,
# capped so a far start never commands a steep nose-in approach. Tuned
# against the laggy hardware plant, not just the ideal test plant: the
# softer cap keeps the commanded approach shallow enough that the real
# robot's yaw lag and body scrub cannot wind it into the tire reserve
# before the unwind takes hold (field runs at 4.1/.12 died at 32-35 mm).
APPROACH_GAIN = 2.5
APPROACH_CAP = .06


@dataclass(frozen=True)
class Plane:
    distance: float
    angle: float
    normal: np.ndarray


def fit_wall(points, front=False, short=False):
    """Consensus fit with range and span gates, including support on both sides.

    Reject isolated posts and short furniture edges. Front returns must extend
    into the proposed right lane. Distances are measured near the normal, where
    the C1's nearest return per five-degree bin has the least angular bias.
    """
    x, y = points.T
    a, b = (y, x) if front else (x, y)
    lo, hi, limit = ((0., .54, 1.46) if short else (-.87, .27, 1.46)) if front else (-.32, .52, .95)
    valid = (a >= lo) & (a <= hi) & (b > (.50 if front else .13)) & (b < limit)
    a, b = a[valid], b[valid]
    minimum = (5 if short else 7) if front else 8
    if len(a) < minimum:
        return None
    i, j = np.triu_indices(len(a), 1)
    span = np.abs(a[i] - a[j]) > .19
    i, j = i[span], j[span]
    slope = (b[j] - b[i]) / (a[j] - a[i])
    ok = np.abs(slope) < .72
    if not ok.any():
        return None
    slope = slope[ok, None]
    offset = b[i[ok], None] - slope*a[i[ok], None]
    err = abs(b - (offset + slope*a))
    best = np.argmax((err < .020).sum(axis=1) - np.minimum(err, .020).sum(axis=1))
    mask = err[best] < .020
    for _ in range(3):
        if mask.sum() < minimum or mask.sum() < .52*len(a):
            return None
        u, v = a[mask], b[mask]
        s, c = np.linalg.lstsq(np.column_stack((u, np.ones_like(u))), v, rcond=None)[0]
        mask = abs(s*a + c - b) < .020
    # Max inlier spacing allows one to two dropped C1 bins (5-degree steps at
    # wall range) without rejecting a wall that is otherwise fully supported.
    if (abs(s) > .68 or np.ptp(u) < ((.26 if short else .52) if front else .34)
            or u.min() > ((0.01 if short else -.36) if front else -.08) or u.max() < .065
            or np.max(np.diff(np.sort(u))) > (.30 if front else .20)):
        return None
    norm = math.hypot(s, 1.)
    normal = np.array([1., -s] if front else [-s, 1.]) / norm
    along = (u + s*v)/norm
    projected = (v - s*u)/norm
    near = np.abs(along) < .125
    distance = np.median(projected[near]) if near.sum() >= 3 else c/norm
    return Plane(float(distance), math.atan(s), normal)


class CornerRoom(Room):
    """One pass. No searching on lost walls or second turn.

    Reverse is forbidden except the bounded blind back-out in Recover
    (BACKOUT_*), entered only when the forward recovery arc is blocked.
    """

    def __init__(self):
        super().__init__(.23)
        self.phase = "Acquire"
        self.confirm = 0
        self.angle_goal = None
        self.turn_start = None
        self.wall = None
        self.front = None
        self.wall_normal = None
        self.wall_offset = None
        self.finish_origin = None
        self.finished = False
        self._stopped = None
        self._recover = 0
        self.close_confirm = 0
        self.wall_lost = 0
        self.hazard_confirm = 0
        self.hazard_reason = None
        self.floor_confirm = 0
        self.floor_reason = None
        self.recover_attempts = 0
        self.recover_start = None
        self.recover_good = 0
        self.recover_mode = None  # None, "arc" or "reverse" (blind back-out)
        self.backout_origin = None
        self.backout_start = None

    def scan_paused(self):
        # A partial sweep has already caused a zero output in the runner.
        self.confirm = 0
        self.close_confirm = 0
        self.wall_lost = 0
        self.hazard_confirm = 0
        self.floor_confirm = 0
        self.floor_reason = None
        self.recover_good = 0
        # A partial sweep forgets hazard evidence; the back-out origin and
        # start time deliberately survive so a paused blind leg cannot
        # quietly gain a fresh distance/time budget on resume.
        self._recover = 2
        self.finish_origin = None

    def telemetry(self):
        return dict(phase=self.phase, tire_gap_mm=(
            round(1000*(self.wall.distance-TIRE_REACH)) if self.wall else None),
            front_mm=round(1000*self.front.distance) if self.front else None,
            recover_mode=self.recover_mode,
            backout_mm=(round(1000*float(np.linalg.norm(self.pose[:2]-self.backout_origin)))
                        if self.backout_origin is not None else None))

    def _side(self):
        # Fit in the expected exit frame. An oblique approach otherwise
        # mixes the old wall into the left sector, breaking the line fit.
        axis = (self.right_heading - self.pose[2]
                if self.phase in ("Reacquire", "Follow exit") else 0.)
        if abs(axis) > .72:
            raise Lost("Unexpected exit heading")
        wall = fit_wall(rotate(self.points, -axis) if axis else self.points)
        if wall is None:
            # Debounced by the caller: a single failed fit pauses the robot
            # instead of ending the run. A changed wall still stops
            # immediately; the tire-gap floor below is debounced too.
            return None
        if axis:
            wall = Plane(wall.distance, wall.angle + axis, rotate(wall.normal, axis))
        normal = rotate(wall.normal, self.pose[2])
        offset = float(self.pose[:2] @ normal + wall.distance)
        if self.wall_normal is not None:
            if (self.wall_normal @ normal < math.cos(.10) or
                    abs(self.wall_offset - self.pose[:2] @ self.wall_normal
                        - wall.distance) > .035):
                raise Lost("Left wall changed")
        else:
            self.wall_normal, self.wall_offset = normal, offset
        self.wall = wall
        # Floor breaches return False (pause) instead of raising: the caller
        # counts consecutive breaches and stops only on persistence. The
        # robot holds still while paused, so it never drives into the wall.
        if wall.distance <= MIN_SIDE:
            self.floor_reason = "Tire gap too small"
            return False
        if wall.distance - .055*max(0., -math.sin(wall.angle)) <= MIN_SIDE:
            self.floor_reason = "Approaching wall too sharply"
            return False
        return wall

    def _wall_line(self, wall, projection, tangent):
        """Mask of returns on the tracked wall plane (see WALL_BAND_*)."""
        x, y = self.points.T
        off = projection - wall.distance
        rate = np.where(off >= 0, WALL_BAND_FAR, WALL_BAND_NEAR)
        band = WALL_BAND_BASE + rate*np.abs(tangent)
        return (np.abs(off) <= band) & (np.abs(tangent) < .70) & (y > 0)

    def _forward_clear(self, wall):
        """True if this scan may drive; False to pause at zero and re-check.

        Every hazard here is debounced the same way: it pauses motion while
        seen, counts consecutive scans, and stops the run only when the
        hazard persists (CLOSE_CONFIRM_SCANS for a wall-line return inside
        the tire reserve, HAZARD_CONFIRM_SCANS for off-line hazards beside
        the wall, in the side clearance, or in the forward corridor). A
        clean scan resets the counts. The robot never moves toward a seen
        hazard: the first sighting already holds it still, so persistence
        can only be confirmed at zero speed. A single C1 spike — including
        a wall return a few mm outside the wall-line band — never ends
        the trial.
        """
        x, y = self.points.T
        projection = self.points @ wall.normal
        tangent = x*wall.normal[1] - y*wall.normal[0]
        close_line = self._wall_line(wall, projection, tangent)
        # An off-line return at or beyond the fitted wall plane is behind
        # the wall, not between the robot and it, so it can never be a
        # corridor/side obstacle. Only returns on the robot side of the
        # plane (projection < wall.distance) classify as hazards. This is
        # belt-and-braces with the wider far-side band in _wall_line.
        other = ~close_line & (projection < wall.distance)
        hazard = None
        if np.any(other & (np.hypot(x, y) <= .29)):
            hazard = "Obstacle beside wall"
        elif np.any(other & (abs(x) <= .29) & (abs(y) <= .34)):
            hazard = "Side clearance too small"
        elif np.any(other & (x >= 0) & (x <= .54) & (abs(y) <= .34)):
            hazard = "Forward corridor obstructed"
        if hazard is not None:
            if hazard != self.hazard_reason:
                self.hazard_reason = hazard
                self.hazard_confirm = 0
            self.hazard_confirm += 1
            if self.hazard_confirm >= HAZARD_CONFIRM_SCANS:
                if self.phase == "Recover" and self.recover_mode == "reverse":
                    # The blind leg is gated by its own rear envelope and
                    # budgets in _backout_command. A persistent *forward*
                    # hazard is precisely why we are reversing; it must not
                    # abort the escape. Hold still this scan.
                    return False
                if self.phase == "Recover" and self.recover_mode == "arc":
                    # The forward arc cannot start: this lateral/front
                    # hazard will not clear while stationary. Fall back to
                    # the bounded blind back-out (its own rear-envelope gate
                    # in _command decides; see there). Resetting the count
                    # lets the caller hold still instead of ending the run;
                    # the recovery timeout bounds a rear-blocked hold.
                    if self.last - self.recover_start > RECOVER_TIMEOUT_S:
                        raise Lost("Recovery timed out")
                    self.hazard_confirm = 0
                    self._enter_backout()
                    return False
                raise Lost(hazard)
            return False
        self.hazard_confirm = 0
        self.hazard_reason = None
        if np.any(close_line & (np.abs(tangent) < .105) & (projection <= MIN_SIDE)):
            if self.phase == "Recover":
                # Inside Recover the recovery arc drives away from the wall;
                # a wall-line return in the reserve is the condition being
                # recovered from, not a reason to stop. The attempt timeout
                # bounds this.
                self.close_confirm = 0
                return True
            self.close_confirm += 1
            if self.close_confirm >= CLOSE_CONFIRM_SCANS:
                # Parked too close on the wall line: in Follow/Acquire that
                # is recoverable geometry, so pause and let the caller enter
                # Recover. Exhausted attempts (or other phases) still stop.
                if (self.phase in ("Follow", "Acquire")
                        and self.recover_attempts < RECOVER_MAX_ATTEMPTS):
                    return False
                raise Lost("Close point at tire")
            return False
        self.close_confirm = 0
        return True

    def _try_recover(self):
        """Enter Recover if attempts remain; raise Lost otherwise."""
        if self.recover_attempts >= RECOVER_MAX_ATTEMPTS:
            return False
        self.recover_attempts += 1
        self.phase = "Recover"
        self.recover_start = self.last
        self.recover_good = 0
        self.recover_mode = "arc"
        self.backout_origin = None
        self.backout_start = None
        self.confirm = 0
        self.finish_origin = None
        return True

    def _enter_backout(self):
        """Arm the blind back-out from the current pose (arc blocked)."""
        self.recover_mode = "reverse"
        self.backout_origin = self.pose[:2].copy()
        self.backout_start = self.last
        self.recover_good = 0

    def _rear_blocked(self, wall):
        """True if any return sits in the blind reverse envelope.

        Behind the axle midpoint (x in [-BACKOUT_REAR, 0]) and within
        BACKOUT_SIDE laterally, excluding returns on the tracked left
        wall plane (same wall-line band as _forward_clear): reversing
        straight back keeps the wall at constant distance, so those
        returns are not a rear obstacle. Everything else — including a
        return dead astern — blocks the blind leg.
        """
        x, y = self.points.T
        projection = self.points @ wall.normal
        tangent = x*wall.normal[1] - y*wall.normal[0]
        close_line = self._wall_line(wall, projection, tangent)
        # Behind the wall plane cannot be a rear obstacle on the robot
        # side of the wall; only robot-side off-line returns block here.
        return bool(np.any(~close_line & (projection < wall.distance)
                           & (x >= -BACKOUT_REAR) & (x <= 0.)
                           & (np.abs(y) <= BACKOUT_SIDE)))

    def _backout_command(self, side):
        """Bounded blind reverse, only from Recover's reverse mode.

        Reverses straight back at BACKOUT_WHEEL while the rear envelope
        stays clear, the reverse distance budget (BACKOUT_MAX_DIST from
        the entry pose, pose space) and time budget (BACKOUT_TIMEOUT_S)
        hold. On budget exhaustion or a blocked rear it hands back to
        Acquire; _command only calls this with a fresh wall fit, so
        Acquire's placement gates still vet the result before Follow.
        """
        if (self.last - self.backout_start > BACKOUT_TIMEOUT_S
                or np.linalg.norm(self.pose[:2] - self.backout_origin) >= BACKOUT_MAX_DIST):
            self.phase = "Acquire"
            self.recover_mode = None
            self.backout_origin = None
            self.backout_start = None
            self.recover_good = 0
            self.hazard_confirm = 0
            self.hazard_reason = None
            self.confirm = 0
            return 0, 0, "Checking wall"
        if self._rear_blocked(side):
            return 0, 0, "Confirming rear"
        return -BACKOUT_WHEEL, -BACKOUT_WHEEL, "Backing out"

    def _recover_command(self, side):
        # Ease out to a healthy gap, then back to Acquire. The wall fit and
        # hazard checks have already passed this scan (a lost fit still
        # stops; a persistent hazard routes to the back-out fallback in
        # _command instead of raising here), and the floor is clear by
        # construction (we only arrive here on a clean side fit).
        if self.last - self.recover_start > RECOVER_TIMEOUT_S:
            raise Lost("Recovery timed out")
        gap = side.distance - TIRE_REACH
        if gap >= RECOVER_TARGET_GAP and abs(side.angle) < .09:
            self.recover_good += 1
            if self.recover_good >= 3:
                self.phase = "Acquire"
                self.recover_mode = None
                self.confirm = 0
                self.recover_good = 0
                return 0, 0, "Checking wall"
        else:
            self.recover_good = 0
        correction = -.45 if side.distance < .45 else -.32
        steering = int(np.clip(round(41*(side.angle + correction)), -6, 6))
        return 8 - max(steering, 0), 8 + min(steering, 0), "Recover"

    def _early_exit_check(self, side):
        # Predict the exit before steering away from the left wall. Even a
        # single measured obstruction vetoes the proposed path. This check
        # never grants clearance; that requires a connected map at the turn.
        offset = np.linalg.solve([side.normal, self.front.normal],
                                 [side.distance - .45, self.front.distance - TURN_AT])
        right = -math.pi/2 - self.front.angle
        x, y = rotate(self.points - offset, -right).T
        if np.any((x >= -.29) & (x <= .54) & (abs(y) <= .34)):
            raise Lost("Right exit blocked")

    def _check_exit(self, delta):
        # Full rotation disk, braking corridor and mapped approach, at every
        # sweep during the turn. No tracked-wall exception applies here.
        if np.min(np.linalg.norm(self.points, axis=1)) <= .29:
            raise Lost("Insufficient room to rotate")
        x, y = rotate(self.points, -delta).T
        if np.any((x >= -.29) & (x <= .54) & (abs(y) <= .34)):
            raise Lost("Right exit blocked")
        heading = self.pose[2] + delta
        end = self.pose[:2] + .24*np.array([math.cos(heading), math.sin(heading)])
        route = cells(np.linspace(self.pose[:2], end, 20))
        dist = cv2.distanceTransform((self.grid < 0).astype("uint8"), cv2.DIST_L2, 5)
        if not np.all(dist[route[:, 1], route[:, 0]]*CELL > .32):
            raise Lost("Right exit not mapped")

    def _pivot(self):
        delta = self.angle_goal - self.pose[2]
        if self.last - self.turn_start > 23 or delta > .075:
            raise Lost("Corner turn not converging")
        self._check_exit(delta)
        if delta < -.018:
            return 10, -10, "Aligning"
        self.phase = "Reacquire"
        self.wall_normal = self.wall_offset = None
        self.confirm = 0
        return 0, 0, "Settle after turn"

    def command(self):
        if self._stopped:
            raise Lost(self._stopped)
        if self.finished:
            return 0, 0, "Corner complete"
        try:
            return self._command()
        except Lost as error:
            self._stopped = str(error)
            raise

    def _command(self):
        self.wall = self.front = None
        if np.min(np.linalg.norm(self.points, axis=1)) <= MIN_SIDE:
            if self.phase == "Recover":
                # Already inside the reserve by definition (that's why we're
                # recovering): hold still this scan and let clean scans drive
                # the arc out. Timeout bounds the attempt.
                return 0, 0, "Recover"
            raise Lost("Return inside tire reserve")
        if self._recover:
            self._recover -= 1
            return 0, 0, "Confirm fresh scans"
        if self.phase == "Pivot":
            return self._pivot()
        side = self._side()
        if side is None:
            # Wall fit failed this sweep. Hold still and re-check; only a
            # wall that stays lost for WALL_LOSS_CONFIRM_SCANS ends the run.
            # A refit still has to pass _side()'s tracked-plane continuity.
            self.wall_lost += 1
            if self.wall_lost >= WALL_LOSS_CONFIRM_SCANS:
                raise Lost("No continuous left wall")
            return 0, 0, "Confirming wall"
        if side is False:
            if self.phase == "Recover":
                # Still inside the reserve: pause (never raise) and let
                # clean scans drive out. The timeout is the bound.
                if self.last - self.recover_start > RECOVER_TIMEOUT_S:
                    raise Lost("Recovery timed out")
                return 0, 0, "Recover"
            # Fitted wall breaches the tire-reserve floor this scan. Hold
            # still and re-check; if it persists, the robot is parked inside
            # the reserve: recover (ease out) rather than stop, within the
            # attempt cap. Outside Follow/Acquire there is no recovery.
            self.floor_confirm += 1
            if self.floor_confirm >= FLOOR_CONFIRM_SCANS:
                if self.phase in ("Follow", "Acquire") and self._try_recover():
                    return 0, 0, "Recover"
                raise Lost(self.floor_reason)
            gap = ("tire gap" if self.floor_reason == "Tire gap too small"
                   else "wall approach")
            return 0, 0, "Confirming " + gap
        self.wall_lost = 0
        self.floor_confirm = 0
        self.floor_reason = None
        if self.phase == "Recover" and self.recover_mode == "reverse":
            # Blind back-out: _forward_clear's forward hazards are the
            # reason for reversing, so they never gate or abort the leg;
            # _backout_command's rear envelope and budgets do. The wall
            # fit above (side) still had to pass, including its tracked
            # plane continuity and floor checks. The overall recovery
            # timeout still bounds a stalled leg (no measured motion
            # spends neither budget): past it, stop instead of holding.
            if self.last - self.recover_start > RECOVER_TIMEOUT_S:
                raise Lost("Recovery timed out")
            return self._backout_command(side)
        if not self._forward_clear(side):
            # Debounced hazard: hold still this scan. A persistent hazard
            # raises Lost inside _forward_clear after enough scans — except
            # a persistent close point on the wall line, which is the same
            # parked-too-close geometry as a floor breach: recover instead.
            if self.hazard_reason:
                return 0, 0, "Confirming " + self.hazard_reason.lower()
            if (self.close_confirm >= CLOSE_CONFIRM_SCANS
                    and self.phase in ("Follow", "Acquire")
                    and self._try_recover()):
                return 0, 0, "Recover"
            return 0, 0, "Confirming close point"
        if self.phase == "Recover" and self.recover_mode == "arc":
            # The arc may only drive forward on a scan where the forward
            # corridor is clear; a hazard here already returned above.
            # _recover_command re-checks the timeout and healthy gap.
            return self._recover_command(side)
        self.front = fit_wall(self.points, front=True)
        if self.front is None:
            self.front = fit_wall(self.points, front=True, short=True)
        if self.phase == "Recover":
            # Recover with no mode set: only reachable from a hand-built
            # state (_try_recover always sets one). Hold still rather
            # than drive on an unlabelled recovery.
            return 0, 0, "Recover"
        if self.phase == "Acquire":
            # Placement gates: the Follow steering converges in distance but
            # holds a nose-in start angle (at the approach governor's cap the
            # angle only unwinds as fast as it closes), so a start beyond
            # ~5 degrees walks straight into the floor (field: -6.3 degree
            # start, died at 35 mm). Reject beyond that; Recover handles
            # breaches that develop after a good start.
            if abs(side.angle) > .09 or side.distance > .36:
                raise Lost("Start parallel to a nearby left wall")
            if self.front and self.front.distance < .90:
                raise Lost("Start farther back from the corner")
            self.confirm += 1
            if self.confirm < 5:
                return 0, 0, "Checking wall"
            self.phase = "Follow"
            self.confirm = 0

        if self.phase in ("Follow", "Ease out", "Check exit"):
            perpendicular = self.front and abs(self.front.angle + side.angle) < .115
            if self.phase == "Follow":
                self.confirm = self.confirm + 1 if perpendicular and self.front.distance <= RELEASE else 0
                if self.confirm >= 3:
                    self.phase = "Ease out"
                    self.confirm = 0
            if self.phase in ("Ease out", "Check exit"):
                if not perpendicular:
                    raise Lost("Corner wall lost")
                self._early_exit_check(side)
                if self.front.distance <= TURN_AT or self.phase == "Check exit":
                    self.phase = "Check exit"
                    # Check the actual right lane and the shallow intercept.
                    right = -math.pi/2 - self.front.angle
                    if not -1.75 < right < -.81:
                        raise Lost("Unexpected corner angle")
                    self._check_exit(right)
                    self._check_exit(right + INTERCEPT)
                    self.confirm += 1
                    if self.confirm >= 4:
                        self.phase = "Pivot"
                        self.angle_goal = self.pose[2] + right + INTERCEPT
                        self.turn_start = self.last
                        self.right_heading = self.pose[2] + right
                    return 0, 0, "Check right exit"
        if self.phase == "Reacquire":
            if abs(self.pose[2] + side.angle - self.right_heading) > .10:
                raise Lost("Unexpected exit wall")
            self.confirm += 1
            if self.confirm < 4:
                return 0, 0, "Confirm next wall"
            self.phase = "Follow exit"
        error_m = side.distance - TRACK
        if self.phase == "Follow exit":
            if abs(error_m) < .006 and abs(side.angle) < .044:
                if self.finish_origin is None:
                    self.finish_origin = self.pose[:2].copy()
                if np.linalg.norm(self.pose[:2] - self.finish_origin) >= .085:
                    self.finished = True
                    return 0, 0, "Corner complete"
            else:
                self.finish_origin = None
        # Open space before rotation, then straighten along the second wall.
        # During Follow the positive clip is an approach governor: from a far
        # start the raw correction would command a ~17 degree nose-in
        # approach, and at hardware speed the unwind lags so badly that the
        # gap overshoots through track to the floor (field: 119 mm start,
        # -10 degree peak, died at 34 mm). Capping the commanded approach
        # near 7 degrees slows convergence but keeps the overshoot bounded.
        # Follow exit keeps full authority: the lane there is short and the
        # finish gate needs it to settle.
        correction = float(np.clip(APPROACH_GAIN*error_m, -.13,
                INTERCEPT if self.phase == "Follow exit" else APPROACH_CAP))
        if self.phase == "Ease out":
            correction = -.525 if side.distance < .45 else -.32
        steering = int(np.clip(round(41*(side.angle + correction)), -6, 6))
        return 12 - max(steering, 0), 12 + min(steering, 0), self.phase

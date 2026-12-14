"""Perimeter, alternating lanes, then missed patches on known reachable floor."""
from collections import deque
import json

import cv2
import numpy as np

from .indoor import CELL, SIZE, Lost, Room, cells, xy


class CoverageRoom(Room):
    # Provisional 16 cm modeled swath. Never infer cleaning from LiDAR visibility.
    half_width = 2
    lane_step = 3  # 12 cm between center lines
    phase = "Mapping"

    def __init__(self, radius):
        super().__init__(radius)
        self.targets = deque()
        self.remaining = None

    def masks(self):
        distance = cv2.distanceTransform((self.grid < 0).astype('uint8'), cv2.DIST_L2, 5)*CELL
        obstacles = cv2.distanceTransform((self.grid <= 0).astype('uint8'), cv2.DIST_L2, 5)*CELL
        clear = distance > self.radius + .09
        start = tuple(cells(self.pose[:2]))
        if not clear[start[1], start[0]]:
            raise Lost("Insufficient mapped starting clearance")
        _, labels = cv2.connectedComponents(clear.astype('uint8'), connectivity=4)
        connected = labels == labels[start[1], start[0]]
        return start, connected, connected & (obstacles > self.radius + .40)

    def schedule(self, start, area):
        contours, _ = cv2.findContours(area.astype('uint8'), cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
        for contour in sorted(contours, key=cv2.contourArea, reverse=True):
            edge = contour[:, 0, :]
            first = np.argmin(((edge-start)**2).sum(axis=1))
            for point in np.roll(edge, -first, axis=0):
                self.targets.append(("Perimeter", tuple(point)))
        rows = np.flatnonzero(area.any(axis=1))
        if len(rows):
            for i, y in enumerate(range(rows[0], rows[-1]+1, self.lane_step)):
                columns = np.flatnonzero(area[y])
                for x in (columns[::-1] if i % 2 else columns):
                    self.targets.append(("Lanes", (x, y)))

    def plan(self):
        start, connected, area = self.masks()
        missing = area & (self.visited == 0)
        self.remaining = int(missing.sum())
        self.path, self.goal = [], None
        if self.phase == "Mapping":
            self.schedule(start, area)
        while self.targets:
            phase, (x, y) = self.targets[0]
            if missing[y, x]:
                break
            self.targets.popleft()
        if not self.remaining:
            self.phase = "No eligible floor" if not area.any() else "Eligible cells visited"
            return

        # Search the current clearance mask, including when moving between lanes.
        queue, parent = deque([start]), {start: None}
        target = self.targets[0][1] if self.targets else None
        self.phase = self.targets[0][0] if self.targets else "Missed patches"
        while queue:
            here = queue.popleft()
            x, y = here
            if here == target or (target is None and missing[y, x]):
                break
            for nxt in ((x+1,y), (x-1,y), (x,y+1), (x,y-1)):
                u, v = nxt
                if 0 <= u < SIZE and 0 <= v < SIZE and connected[v,u] and nxt not in parent:
                    queue.append(nxt)
                    parent[nxt] = here
        else:
            raise Lost("Coverage route disconnected")
        while here is not None:
            self.path.append(here)
            here = parent[here]
        self.path.reverse()
        for end in self.path[1:12]:
            line = np.rint(np.linspace(start, end, 26)).astype(int)
            if not connected[line[:,1], line[:,0]].all():
                break
            self.goal = xy(end)
        if self.goal is None:
            raise Lost("No clear approach to coverage target")

    def command(self):
        left, right, state = super().command()
        if state == "Exploring":
            state = self.phase
        return left, right, state

    def save(self, folder):
        super().save(folder)
        known = self.grid < 0
        covered = known & (self.visited != 0)
        image = np.full((*self.grid.shape, 3), 205, dtype=np.uint8)
        image[self.grid > 0] = 0
        image[known] = (70, 175, 245)
        image[covered] = (100, 170, 40)
        if not cv2.imwrite(str(folder/"coverage.png"), image):
            raise OSError("Coverage image write failed")
        report = dict(phase=self.phase, assumed_swath_m=2*self.half_width*CELL,
                      modeled_pass_m2=round(covered.sum()*CELL**2, 3),
                      known_unvisited_m2=round((known & ~covered).sum()*CELL**2, 3),
                      unknown_cells=int((self.grid == 0).sum()))
        (folder/"coverage.json").write_text(json.dumps(report, indent=2))

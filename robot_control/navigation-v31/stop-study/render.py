from PIL import Image,ImageDraw,ImageFont
import subprocess,json,math,functools
W,H=1280,720
bg='#0a1523'; white='#eff5fb'; gray='#a6bbcf'; cyan='#4ce1ce'; orange='#ffb856'; red='#ff8274'
@functools.lru_cache(None)
def font(n,b):
 return ImageFont.truetype('/usr/share/fonts/truetype/lato/Lato-'+('Bold' if b else 'Regular')+'.ttf',n)
def tx(x,y,s,n=24,c=white,b=False,anchor='lm'):
 d.text((x,y),s,fill=c,font=font(n,b),anchor=anchor)
def bot(x,y,c):
 d.ellipse((x-48,y-48,x+48,y+48),'#223950',outline=c,width=4)
 for j in [-1,1]:
  d.rounded_rectangle((x-16,y+j*46-6,x+16,y+j*46+6),4,white)
 d.ellipse((x-18,y-18,x+18,y+18),bg,outline=c,width=3)
 d.polygon([(x+38,y),(x+23,y-11),(x+23,y+11)],c)
def lane(name,title,y,idx):
 a=traces[name]; f=a[idx]; x=136+f['x']*5000
 stop=next((v for v in a if v['stop_path']!=None),None)
 phase=f['phase'];col=red if phase=='fault' else orange if phase=='braking' else cyan
 d.rounded_rectangle((44,y,1236,y+219),20,'#12243a')
 tx(70,y+32,title,26,white,True)
 label={'assessing':'Checking path','forward':'Forward request','braking':'Stop sent','settled':'Stop verified','fault':'Over limit' if name!='blocked' else 'Start refused'}[phase]
 tx(1205,y+32,label,24,col,True,'rm')
 yy=y+118
 for k in range(15):
  xx=136+k*50
  d.line((xx,yy-44,xx,yy+46),'#213953',1)
 d.line((136,yy,840,yy),'#34516b',3)
 if f['stop_path'] is not None:
  base=136+stop['stop_path']*5000
  for dx,lab,cc in [(0,'Stop reference',orange),(200,'40 mm limit',red)]:
   for j in range(-58,60,13):d.line((base+dx,yy+j,base+dx,yy+j+7),cc,3)
   tx(base+dx,y+194,lab,19,cc,True,'mm')
  d.line((136,yy,base,yy),cyan,7)
  d.line((base,yy,x,yy),col,8)
 else:
  d.line((136,yy,x,yy),cyan,7)
  tx(75,y+193,'Target speed: zero' if name=='blocked' else 'Travel from start: %.1f mm'%(f['x']*1000),20,gray)
 bot(x,yy,col)
 tx(890,y+77,'Wheel speed',19,gray)
 tx(1204,y+77,'%.0f mm/s'%(f['v']*1000),25,white,True,'rm')
 d.rounded_rectangle((890,y+99,1205,y+108),4,'#314960')
 if f['v']>0:d.rounded_rectangle((890,y+99,890+315*f['v']/.16,y+108),4,col)
 tx(890,y+141,'Stop distance',19,gray)
 tx(1205,y+141,'%.1f mm'%((f['x']-f['stop_path'])*1000) if f['stop_path']!=None else '—',25,col,True,'rm')
 tx(890,y+186,'Pending commands: %d'%f['pending'],19,gray)
traces={k:json.load(open(k+'.json')) for k in ['timer','lag','obstacle','blocked']}
for ep,head,lanes,caption in [
 (1,'Why a stop command is not a stop',[('timer','A   /   No extra delay'),('lag','B   /   Unexpected 200 ms delay')],'Same timer, different outcome. Delayed commands keep the wheels moving.'),
 (2,'Two ways to prevent a collision',[('obstacle','A   /   Obstacle appears at 0.60 s'),('blocked','B   /   Known delay exceeds budget')],'A reacts to a simulated obstacle. B rejects the run before requesting motion.')]:
 proc=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','25','-i','-','-an','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart','Argus-Stop-%d.mp4'%ep],stdin=subprocess.PIPE)
 for i in range(325):
  idx=max(0,min(99,(i-25)//3 if False else (i-25)//2))
  im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im)
  tx(50,32,'ARGUS   /   SIMULATION     •     0%d     /     4× SLOW MOTION'%ep,20,cyan,True)
  tx(48,86,head,44,white,True)
  tx(1226,82,'%.2f s'%((idx+1)*.02),34,white,True,'rm')
  for j,(name,title) in enumerate(lanes):lane(name,title,131+233*j,idx)
  d.rounded_rectangle((52,612,1226,620),4,'#273f59')
  d.rounded_rectangle((52,612,52+1174*(idx+1)/100,620),4,cyan)
  tx(52,653,caption,24,white,True)
  tx(52,692,'Illustrative model, not hardware data. Distance includes the sample before Stop. Robot icons not to scale.',19,gray)
  if i==260:im.resize((640,360)).save('check%d.png'%ep)
  proc.stdin.write(im.tobytes())
 proc.stdin.close()
 assert proc.wait()==0

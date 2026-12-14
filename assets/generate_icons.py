from PIL import Image, ImageDraw
from pathlib import Path
import math
OUT=Path(__file__).parent
BG='#100B0B'; RED='#F32B36'; WHITE='#FFF3F0'
def icon(n,mask=False):
 im=Image.new('RGB',(n,n),BG);d=ImageDraw.Draw(im);cx=cy=n/2; r=n*(.35 if mask else .43)
 for rad,col,w in [(r,RED,max(2,n//64)),(r*.72,WHITE,max(2,n//90)),(r*.44,RED,max(2,n//70))]: d.ellipse((cx-rad,cy-rad,cx+rad,cy+rad),outline=col,width=w)
 for deg in (0,45,90,135):
  a=math.radians(deg);dx=math.cos(a)*r;dy=math.sin(a)*r;d.line((cx-dx,cy-dy,cx+dx,cy+dy),fill=WHITE,width=max(1,n//180))
 d.ellipse((cx-n*.05,cy-n*.05,cx+n*.05,cy+n*.05),fill=RED)
 # Dart silhouette, aligned from bull toward upper right.
 d.line((cx+n*.07,cy-n*.07,cx+n*.31,cy-n*.31),fill=RED,width=max(2,n//32))
 d.polygon([(cx+n*.31,cy-n*.31),(cx+n*.41,cy-n*.42),(cx+n*.38,cy-n*.27)],fill=RED)
 return im
for name,n,mask in [('icon-192.png',192,False),('icon-512.png',512,False),('icon-maskable-512.png',512,True),('tv-icon.png',512,False)]:icon(n,mask).save(OUT/name)
im=Image.new('RGB',(1280,720),BG);d=ImageDraw.Draw(im);d.rectangle((0,0,1280,720),fill=BG);d.text((76,78),'DARTSLIP',fill=WHITE,stroke_width=1);d.text((79,130),'TABLEAU LIVE',fill='#B79C98');d.text((78,260),'À VOUS DE JOUER',fill=RED,stroke_width=2);d.text((84,370),'501',fill=WHITE);d.text((990,220),'2A8F4C',fill=RED);icon(180).save('/tmp/dartslip-mark.png');mark=Image.open('/tmp/dartslip-mark.png').resize((160,160));im.paste(mark,(1020,38));im.save(OUT/'tv-preview-1280x720.png')

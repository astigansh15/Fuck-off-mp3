"""STANDARD THUMBNAIL (user, 2026-12-10, "make this thumbnail making standard to all the future video").
Pampanga / Sagada style, 1080x1920: a frame of the finished video (border kept), the scene inside the frame
ZOOMED so the characters are big (z 1.4-1.7), dark fade at the top, brand pill, GIANT 2-line title
(line 1 white, line 2 yellow, may run past the frame), yellow place/topic pill.
usage: python3 std_thumb.py <video> <time_s> <out.jpg> <LINE1> <LINE2> <PILL> <center_x> <feet_y> <zoom> [BRAND]
  center_x = x between the featured characters, feet_y = y just under their feet (in the 1080x1920 frame).
  BRAND defaults to ANDINGTV; use GANGSTASHORTS for gangstashorts videos."""
import sys, subprocess, io
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
vid, t, out, l1, l2, tag, cx, bot, z = sys.argv[1:10]; BRAND = sys.argv[10] if len(sys.argv) > 10 else 'ANDINGTV'; cx, bot, z = float(cx), float(bot), float(z)
png = subprocess.run(['ffmpeg','-v','error','-ss',t,'-i',vid,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True,check=True).stdout
im = Image.open(io.BytesIO(png)).convert('RGB').resize((1080,1920)); W,H = im.size
bx0,by0,bx1,by1 = 160,95,922,1772           # inside the ANDINGTV frame, above the caption strip
iw,ih = bx1-bx0, by1-by0; cw,ch = iw/z, ih/z
x0 = min(max(cx-cw/2, bx0), bx1-cw); y0 = min(max(bot-ch, by0), by1-ch)
zoom = im.crop((int(x0),int(y0),int(x0+cw),int(y0+ch))).resize((iw,ih), Image.LANCZOS)
im.paste(zoom,(bx0,by0)); im = ImageEnhance.Contrast(im).enhance(1.1)
d = ImageDraw.Draw(im,'RGBA')
for y in range(95, 880):
    a = int(225*min(1,(y-95)/120)*min(1,(880-y)/160)); d.line([(bx0,y),(bx1,y)], fill=(0,0,0,a))
F='/root/.fonts/Anton-Regular.ttf'; B='/root/.fonts/BebasNeue-Regular.ttf'
def fit(s0, txt, mw):
    s=s0
    while d.textlength(txt, font=ImageFont.truetype(F,s))>mw: s-=4
    return ImageFont.truetype(F,s)
def ct(y,txt,f,fill,st=12):
    w=d.textlength(txt,font=f); d.text(((W-w)/2,y),txt,font=f,fill=fill,stroke_width=st,stroke_fill='black')
bf=ImageFont.truetype(B,84); bw=d.textlength(BRAND,font=bf)
d.rounded_rectangle([(W-bw)/2-34,200,(W+bw)/2+34,288],24,fill='#e63946'); ct(205,BRAND,bf,'white',0)
f1=fit(190,l1,780); f2=fit(190,l2,940)
ct(345,l1,f1,'white'); ct(345+f1.size+10,l2,f2,'#ffd60a')
pf=ImageFont.truetype(B,110); pw=d.textlength(tag,font=pf); y=345+f1.size+f2.size+50
d.rounded_rectangle([(W-pw)/2-40,y,(W+pw)/2+40,y+112],30,fill='#ffd60a'); ct(y+6,tag,pf,'black',0)
im.save(out,quality=93)

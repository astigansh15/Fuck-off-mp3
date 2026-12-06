"""Vertical 1080x1920 FB Reels cover: video frame + big title.
usage: fb_thumb.py <video> <time_s> <out.jpg> <part_label> <line1> <line2> [accent_hex]"""
import subprocess, sys, io
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

vid, t, out, part, l1, l2 = sys.argv[1:7]
acc = sys.argv[7] if len(sys.argv) > 7 else '#ffd60a'
png = subprocess.run(['ffmpeg', '-v', 'error', '-ss', t, '-i', vid, '-frames:v', '1', '-f', 'image2pipe', '-vcodec', 'png', '-'],
                     capture_output=True, check=True).stdout
im = Image.open(io.BytesIO(png)).convert('RGB').resize((1080, 1920))
im = ImageEnhance.Contrast(im).enhance(1.12)
W, H = im.size
d = ImageDraw.Draw(im, 'RGBA')
# dark band behind the title (upper third, inside the Reels safe zone)
for y in range(150, 900):
    a = int(215 * min(1, (y - 150) / 90) * min(1, (900 - y) / 140))
    d.line([(0, y), (W, y)], fill=(0, 0, 0, a))
F = '/root/.fonts/Anton-Regular.ttf'
B = '/root/.fonts/BebasNeue-Regular.ttf'


def fit(txt, path, maxw, start):
    s = start
    while s > 40:
        f = ImageFont.truetype(path, s)
        if d.textlength(txt, font=f) <= maxw:
            return f
        s -= 4
    return ImageFont.truetype(path, s)


def ctext(y, txt, f, fill, stroke=10):
    w = d.textlength(txt, font=f)
    d.text(((W - w) / 2, y), txt, font=f, fill=fill, stroke_width=stroke, stroke_fill='black')


# brand pill
bf = ImageFont.truetype(B, 64)
bw = d.textlength('ANDINGTV', font=bf)
d.rounded_rectangle([(W - bw) / 2 - 30, 200, (W + bw) / 2 + 30, 285], 22, fill='#e63946')
ctext(207, 'ANDINGTV', bf, 'white', 0)
f1 = fit(l1, F, 960, 170)
f2 = fit(l2, F, 960, 150)
ctext(320, l1, f1, 'white')
ctext(320 + f1.size + 20, l2, f2, acc)
pf = ImageFont.truetype(B, 90)
pw = d.textlength(part, font=pf)
y = 320 + f1.size + f2.size + 70
d.rounded_rectangle([(W - pw) / 2 - 34, y, (W + pw) / 2 + 34, y + 110], 26, fill=acc)
ctext(y + 8, part, pf, 'black', 0)
im.save(out, quality=92)
print(out)

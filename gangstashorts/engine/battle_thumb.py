"""Vertical 1080x1920 thumbnail in the Motor City Cypher style (red GANGSTASHORTS pill, 2 big lines, yellow tag),
plus a <prefix>_POST.mp4 with the thumbnail as a 0.3 s cover frame.
usage: python3 battle_thumb.py <dir> <prefix> <frame_time> <line1> <line2> <tag>"""
import sys, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
D, P, T, l1, l2, tag = sys.argv[1:7]
os.chdir(D)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', T, '-i', f'{P}_FINAL.mp4', '-frames:v', '1', '_tf.png'], check=True)
im = Image.open('_tf.png').convert('RGB').resize((1080, 1920)); im = ImageEnhance.Contrast(im).enhance(1.12); W, H = im.size
d = ImageDraw.Draw(im, 'RGBA')
for y in range(150, 980):
    a = int(225 * min(1, (y - 150) / 90) * min(1, (980 - y) / 140)); d.line([(160, y), (W - 160, y)], fill=(0, 0, 0, a))
F = '/root/.fonts/Anton-Regular.ttf'; B = '/root/.fonts/BebasNeue-Regular.ttf'
def fit(t, p, mw, s):
    while s > 40:
        f = ImageFont.truetype(p, s)
        if d.textlength(t, font=f) <= mw: return f
        s -= 4
    return ImageFont.truetype(p, s)
def ct(y, t, f, fill, st=10):
    w = d.textlength(t, font=f); d.text(((W - w) / 2, y), t, font=f, fill=fill, stroke_width=st, stroke_fill='black')
bf = ImageFont.truetype(B, 64); bw = d.textlength('GANGSTASHORTS', font=bf)
d.rounded_rectangle([(W - bw) / 2 - 30, 200, (W + bw) / 2 + 30, 285], 22, fill='#e63946'); ct(207, 'GANGSTASHORTS', bf, 'white', 0)
f1 = fit(l1, F, 740, 170); f2 = fit(l2, F, 740, 170)
ct(320, l1, f1, 'white'); ct(320 + f1.size + 20, l2, f2, '#ffd60a')
pf = ImageFont.truetype(B, 80); pw = d.textlength(tag, font=pf); y = 320 + f1.size + f2.size + 70
d.rounded_rectangle([(W - pw) / 2 - 34, y, (W + pw) / 2 + 34, y + 100], 26, fill='#ffd60a'); ct(y + 8, tag, pf, 'black', 0)
th = f'{P}_thumbnail_vertical_1080x1920.jpg'
im.save(th, quality=92); os.remove('_tf.png')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', '0.3', '-framerate', '30', '-i', th, '-f', 'lavfi', '-t', '0.3',
                '-i', 'anullsrc=r=48000:cl=stereo', '-i', f'{P}_FINAL.mp4', '-filter_complex',
                '[0:v]format=yuv420p,setsar=1[c];[2:v]setsar=1[m];[c][1:a][m][2:a]concat=n=2:v=1:a=1[v][a]',
                '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p',
                '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{P}_POST.mp4'], check=True)
print('ok', th, f'{P}_POST.mp4')

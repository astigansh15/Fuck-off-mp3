"""Cow-world thumbnail art: python3 cow_thumb_art.py <scenes_mod> <out.png> <FEAT:O_FEAT[:expr]> [SIDE:O_SIDE[:expr] ...]
env BG='#2a0a4a,#12051f,#050208' GLOW='#ffd166'.  Featured artist big in the middle, up to 2 side characters."""
import sys, os
sys.path.insert(0, '/home/user/gangstashorts/engine')
os.environ['COW_ALL'] = '1'
import cows, engine as EE
EE.STYLE.update(head=2.45, legs=cows.COW_LEGS, norm=0.93, eye=1.28, shade=True)
import importlib, cairo
SC = importlib.import_module(sys.argv[1])
from engine import *
from scenes_nwa import night_city
out = sys.argv[2]
specs = [a.split(':') for a in sys.argv[3:]]
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(s)
bg = os.environ.get('BG', '#2a0a4a,#12051f,#050208').split(',')
vgrad(ctx, 0, 0, W, H, [(0, bg[0]), (0.6, bg[1]), (1, bg[2])])
radial_glow(ctx, 540, 950, 700, os.environ.get('GLOW', '#ffd166'), 0.25)
night_city(ctx, 1.0, 1250, seed=11)
rect(ctx, 0, 1250, W, H - 1250, '#140a1f')
getattr(SC, specs[0][0]).featured = True
pos = [(130, 1500, 600), (950, 1500, 600)]
for k, sp in enumerate(specs[1:3]):
    x, y, h = pos[k]
    draw_person(ctx, getattr(SC, sp[0]), getattr(SC, sp[1]), x, y, h, 'front', 1.0, 'stand', sp[2] if len(sp) > 2 else 'smirk', phase=0.5 * k)
f = specs[0]
draw_person(ctx, getattr(SC, f[0]), getattr(SC, f[1]), 560, 1330, 1000, 'front', 1.2, 'stand', f[2] if len(f) > 2 else 'smirk', phase=0.2)
s.write_to_png(out)

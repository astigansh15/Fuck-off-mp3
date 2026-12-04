"""Render ONLY the frames an under-60s cut needs (cow world etc.), then build it via make_short.
usage: SCENES=scenes_x COW_ALL=1 FEATURED=FIFTY python3 render_short.py <proj> <prefix> "0-2,6,8"
"""
import sys, os, json, re, subprocess
from multiprocessing import Pool
R = '/home/user/gangstashorts'
proj, PFX, spec = sys.argv[1:4]
D = f'{R}/{proj}'
sys.argv = [sys.argv[0], D, 'video']
import render as RD
import cairo
w = json.load(open(D + '/words.json'))
sents = []; cur = []
for i, x in enumerate(w):
    cur.append(i)
    if re.search(r'[.!?]["”’)]*$', x['w']): sents.append(cur); cur = []
if cur: sents.append(cur)
idx = []
for part in spec.split(','):
    a, _, b = part.partition('-'); idx += list(range(int(a), int(b or a) + 1))
groups = []; g = [idx[0]]
for k in idx[1:]:
    if k == g[-1] + 1: g.append(k)
    else: groups.append(g); g = [k]
groups.append(g)
segs = []
for g in groups:
    fw, lw = sents[g[0]][0], sents[g[-1]][-1]
    s = w[fw]['s'] - 0.12
    if fw > 0: s = max(s, w[fw - 1]['e'] + 0.02)
    e = w[lw]['e'] + 0.35
    if lw + 1 < len(w): e = min(e, w[lw + 1]['s'] - 0.05)
    segs.append((max(0, s), e))
dur = sum(e - s for s, e in segs)
print('final', round(dur + 0.3, 2), flush=True)
assert dur + 0.3 < 90.5, 'too long'
OUT = D + '/short_segs'; os.makedirs(OUT, exist_ok=True)
FPS = RD.FPS
jobs = []
for i, (s0, e0) in enumerate(segs):
    n = int(round((e0 - s0) * FPS))
    for c, f0 in enumerate(range(0, n, 75)):
        jobs.append((i, c, s0, f0, min(n, f0 + 75)))


def slide_at(tg):
    for sl in RD.SC.SLIDES:
        if sl['start'] <= tg < sl['end']:
            return sl
    return RD.SC.SLIDES[-1]


def work(j):
    i, c, s0, f0, f1 = j
    out = f'{OUT}/v{i}_{c:03d}.mp4'
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, RD.W, RD.H); ctx = cairo.Context(surf)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{RD.W}x{RD.H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', out],
                         stdin=subprocess.PIPE)
    for f in range(f0, f1):
        tg = s0 + f / FPS
        sl = slide_at(tg)
        ctx.save(); ctx.set_operator(cairo.OPERATOR_SOURCE); RD.rect(ctx, 0, 0, RD.W, RD.H, '#000000'); ctx.restore()
        RD.frame(ctx, sl, tg - sl['start'])
        surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()
    return out


if __name__ == '__main__':
    for f in os.listdir(OUT): os.remove(f'{OUT}/{f}')
    with Pool(int(os.environ.get('PROCS', 4))) as pool:
        for o in pool.imap_unordered(work, jobs): pass
    for i in range(len(segs)):
        parts = sorted(f for f in os.listdir(OUT) if f.startswith(f'v{i}_'))
        open(f'{OUT}/l{i}.txt', 'w').write(''.join(f"file '{OUT}/{p}'\n" for p in parts))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/l{i}.txt', '-c', 'copy', f'{OUT}/v{i}.mp4'], check=True)
    subprocess.run(['python3', R + '/engine/make_short.py', proj, PFX, spec], check=True, env={**os.environ, 'PRERENDERED': OUT})

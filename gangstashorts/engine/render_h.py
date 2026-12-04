"""Horizontal 16:9 renderer (full ~6 min, never split).
python3 render_h.py <proj_h> <master_proj> [preview t1,t2,...|video]
env SCENES_H (default scenes_fatjoe_h): module with SLIDES (master) + NEW {n: (name, title, fn)}.

Method: a virtual 3413x1920 canvas (the vertical 1080x1920 frame in the middle, scenes widened to the sides),
drawn as vectors straight onto a 1920x1080 surface (uniform scale 0.5625), so characters keep exactly the
vertical proportions. Street scenes use streetscape (engine.VIEW = the visible x range)."""
import sys, os, json, math, subprocess, importlib
import engine as E

VW, VH = 3413, 1920
OUT_W, OUT_H = 1920, 1080
SCL = OUT_H / VH
OFF = (VW - 1080) / 2
E.W = VW
E.VIEW = (-OFF, 1080 + OFF)
E.SAFE.update(left=90, right=OUT_W - 90, top=112, bottom=OUT_H - 62)
_r, _v = E.rect, E.vgrad


# side dressing state: FR['kind'] is the scenario for bare-background rooms (set per frame from SIDE_MAP);
# it is drawn right after the room's full-width background / floor, before any character.
FR = {'kind': None, 't': 0.0, 'seed': 0, 'busy': False}


def _hook(ctx):
    if FR['kind'] and not FR['busy']:
        FR['busy'] = True
        try:
            SD.dress(ctx, FR['t'], FR['kind'], seed=FR['seed'])
        finally:
            FR['busy'] = False


def _rect(ctx, x, y, w, h, *a, **k):
    full = x <= 0 and w >= 1080
    if full:
        x, w = -OFF - 10, VW + 20
    r = _r(ctx, x, y, w, h, *a, **k)
    if full and 900 <= y <= 1200 and h > 300:        # floor of a room
        _hook(ctx)
    return r


def _vgrad(ctx, x, y, w, h, *a, **k):
    full = x <= 0 and w >= 1080
    if full:
        x, w = -OFF - 10, VW + 20
    r = _v(ctx, x, y, w, h, *a, **k)
    if full and y <= 0 and h >= 1500:                # room background
        _hook(ctx)
    return r


E.rect, E.vgrad = _rect, _vgrad
import sides as SD
import cairo
E.BASE['m'] = cairo.Matrix(SCL * 1.3, 0, 0, SCL * 1.3, SCL * (OFF + 540 - 1.3 * 540), 0)
from multiprocessing import Pool

PROJ, MPROJ = sys.argv[1], sys.argv[2]
MODE = sys.argv[3] if len(sys.argv) > 3 else 'video'
SC = importlib.import_module(os.environ.get('SCENES_H', 'scenes_fatjoe_h'))
# scene modules did `from engine import *` before our patch of rect/vgrad: patch their globals too
for _m in list(sys.modules.values()):
    if getattr(_m, '__name__', '').startswith(('scenes', 'batch2', 'props', 'streetscape')) or _m is SC:
        for nm, fn in (('rect', _rect), ('vgrad', _vgrad)):
            if getattr(_m, nm, None) in (_r, _v):
                setattr(_m, nm, fn)
        if hasattr(_m, 'W') and getattr(_m, 'W') == 1080:
            setattr(_m, 'W', VW)

ENV_KIND = {'apartment': 'apartment', 'record_store': 'records', 'club': 'club', 'tax_desk': 'office',
            'courtroom_bg': 'court', 'stage_rig': 'stage', 'studio_gear': 'studio'}


def _wrap_env(fn, kind):
    def w(ctx, t, *a, **k):
        FR['busy'] = True                            # the env draws its own bg: no bare-room hook inside
        try:
            r = fn(ctx, t, *a, **k)
            SD.dress(ctx, t, kind, night=k.get('night', False), seed=FR['seed'])
        finally:
            FR['busy'] = False
        return r
    w._wrapped = True
    return w


for _m in list(sys.modules.values()):
    if getattr(_m, '__name__', '').startswith(('scenes', 'batch2')) or _m is SC:
        for nm, kd in ENV_KIND.items():
            f = getattr(_m, nm, None)
            if callable(f) and not getattr(f, '_wrapped', False):
                setattr(_m, nm, _wrap_env(f, kd))

# bare rooms (clip name, master tg range) -> scenario
SIDE_MAP = [('01_number_one', 10.2, 99, 'stage'), ('07_platinum', 107.5, 999, 'awards'), ('07a_albums', -1, 999, 'records'),
            ('08_loss', -1, 999, 'memorial'), ('11_keep_going', 153.2, 999, 'stage'), ('13_taxes', -1, 190.8, 'office'),
            ('14_sentence', 221.0, 999, 'prison'), ('16_today', 249.9, 999, 'living'), ('17_surviving', -1, 999, 'awards'),
            ('15a_plata', 8.5, 999, 'living')]

WORDS = json.load(open(os.path.join(PROJ, 'words.json')))
LINES = E.build_sub_lines(WORDS)
SENT = []
_pe = True
for _w in WORDS:
    if _pe:
        SENT.append(_w['s'])
    _pe = _w['w'].endswith(('.', '?', '!'))
SEG = json.load(open(os.path.join(PROJ, 'segmap.json')))
SKIP = ('09_link', '10_recap')

# ---- horizontal clip list
CLIPS = []
for kind, a, b, t0 in SEG:
    if kind == 'm':
        for s in SC.SLIDES:
            if s['name'] in SKIP or s['end'] <= a or s['start'] >= b:
                continue
            h0, h1 = max(s['start'], a) - a + t0, min(s['end'], b) - a + t0
            CLIPS.append(dict(h0=h0, h1=h1, fn=s['fn'], title=s['title'], trivia=s.get('trivia'), name=s['name'],
                              tg=lambda th, a=a, t0=t0, s=s: (a + th - t0 - s['start'], a + th - t0)))
    else:
        name, title, fn = SC.NEW[a]
        h0, h1 = b - 0.6, t0 + 0.6
        CLIPS.append(dict(h0=h0, h1=h1, fn=fn, title=title, trivia=False, name=name,
                          tg=lambda th, h0=h0: (th - h0, th - h0)))
CLIPS.sort(key=lambda c: c['h0'])
for i in range(len(CLIPS) - 1):       # close tiny rounding gaps
    CLIPS[i]['h1'] = CLIPS[i + 1]['h0']
TOTAL = CLIPS[-1]['h1']


def gold_frame(ctx):
    """Horizontal brand frame: thin gold double line + diamond corners (the vertical marquee does not fit 16:9)."""
    for inset, lw, c in ((14, 6, E.THEME['gold']), (26, 2, E.THEME['red'])):
        ctx.rectangle(inset, inset, VW - 2 * inset, VH - 2 * inset)
        ctx.set_line_width(lw); E.col(ctx, c); ctx.stroke()


def frame(ctx, c, th, idx):
    t, tg = c['tg'](th)
    E.FACE_BOXES.clear()
    FR['kind'] = next((kd for (nm, a_, b_, kd) in SIDE_MAP if nm == c['name'] and a_ <= tg < b_), None)
    FR['t'] = t; FR['seed'] = sum(map(ord, c['name'])); FR['busy'] = False
    lt = th - c['h0']
    dur = max(0.1, c['h1'] - c['h0'])
    E.TITLE_Y['y'] = 150
    import engine as _E
    _E.STYLE['head'] = 2.45; _E.STYLE['eye'] = 1.28; _E.STYLE['legs'] = 0.62; _E.STYLE['norm'] = 0.93; _E.STYLE['shade'] = True; _E.STYLE['face'] = 'ref'
    pp = E.ease(E.clamp(lt / dur))
    sgn = 1 if idx % 2 == 0 else -1
    z = 1.0 + 0.05 * pp + (0.12 * (1 - E.ease(E.clamp(lt / 0.5))) if c['h0'] > 0 else 0.0)
    for ts in SENT:
        if c['h0'] <= ts <= th and th - ts < 1.2:
            d_ = th - ts
            z += 0.05 * math.sin(E.clamp(d_ / 0.18) * E.PI / 2) * math.exp(-max(0.0, d_ - 0.18) / 0.32)
    _E.STYLE['fg_dx'] = sgn * 30 * (pp - 0.5); _E.STYLE['fg_dy'] = 0.0
    ctx.save()
    ctx.translate(VW / 2, VH / 2); ctx.scale(z, z)
    ctx.translate(-VW / 2 + sgn * 40 * (pp - 0.5), -VH / 2 - 14 * (pp - 0.5))
    ctx.translate(OFF, 0)
    c['fn'](ctx, t, tg)
    ctx.restore()
    vg = cairo.RadialGradient(VW / 2, VH * 0.45, VH * 0.35, VW / 2, VH * 0.45, VW * 0.62)
    vg.add_color_stop_rgba(0, 0, 0, 0, 0.0); vg.add_color_stop_rgba(1, 0, 0, 0, 0.5)
    ctx.set_source(vg); ctx.paint()
    gold_frame(ctx)
    ctx.save(); ctx.translate(VW / 2, 150); ctx.scale(1.3, 1.3); ctx.translate(-VW / 2, -150)
    E.title_bar(ctx, c['title'], lt)
    ctx.restore()
    if c['trivia']:
        ctx.save(); ctx.translate(VW - 260, 250); ctx.scale(1.4, 1.4); E.trivia_badge(ctx, lt, 0, 0); ctx.restore()
    if lt < 0.12 and c['h0'] > 0:
        _r(ctx, 0, 0, VW, VH, '#000000', 1 - lt / 0.12)
    ctx.save(); ctx.translate(VW / 2, 1700); ctx.scale(1.35, 1.35); ctx.translate(-VW / 2, -1428)
    E.subtitles(ctx, WORDS, LINES, th)
    ctx.restore()


def new_ctx():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, OUT_W, OUT_H)
    ctx = cairo.Context(surf)
    ctx.scale(SCL, SCL)
    return surf, ctx


def render_clip(i):
    c = CLIPS[i]
    os.makedirs(os.path.join(PROJ, 'slides'), exist_ok=True)
    out = os.path.join(PROJ, 'slides', f'h{i:02d}_{c["name"]}.mp4')
    f0, f1 = int(round(c['h0'] * E.FPS)), int(round(c['h1'] * E.FPS))
    ra = float(os.environ.get('RESUME_AFTER', '0') or 0)
    if ra and os.path.exists(out) and os.path.getmtime(out) > ra:
        r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True)
        if r.returncode == 0 and r.stdout.strip() and float(r.stdout.strip()) > 0.1:
            return out, -1
    surf, ctx = new_ctx()
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{OUT_W}x{OUT_H}',
                          '-r', str(E.FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-pix_fmt', 'yuv420p', out],
                         stdin=subprocess.PIPE)
    for f in range(f0, f1):
        _r(ctx, 0, 0, VW, VH, '#000000')
        frame(ctx, c, f / E.FPS, i)
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()
    return out, f1 - f0


if __name__ == '__main__':
    if MODE == 'preview':
        ts = [float(x) for x in sys.argv[4].split(',')]
        outd = sys.argv[5]
        for th in ts:
            i = max(k for k, c in enumerate(CLIPS) if c['h0'] <= th)
            surf, ctx = new_ctx()
            _r(ctx, 0, 0, VW, VH, '#000000')
            frame(ctx, CLIPS[i], th, i)
            fn = os.path.join(outd, f'hp_{th:06.1f}.png'); surf.write_to_png(fn); print(fn, CLIPS[i]['name'])
    else:
        print('clips', len(CLIPS), 'total', round(TOTAL, 2), flush=True)
        with Pool(4) as pool:
            for out, n in pool.imap_unordered(render_clip, range(len(CLIPS))):
                print(out, n, flush=True)
        print('HDONE', flush=True)

"""Render slides: python3 render.py <project_dir> [preview|video] [slide_index...]"""
import sys, os, json, subprocess, importlib, math
import cairo
from multiprocessing import Pool
from engine import *

PROJ = sys.argv[1]
MODE = sys.argv[2] if len(sys.argv) > 2 else 'video'
ONLY = [int(x) for x in sys.argv[3:]]
if os.environ.get('COW_ALL') == '1':
    import cows
SC = importlib.import_module(os.environ.get('SCENES', 'scenes_tupac'))
if os.environ.get('COW_ALL') == '1' and os.environ.get('FEATURED'):
    cows.feature(SC, os.environ['FEATURED'].split(','))
WORDS = json.load(open(os.path.join(PROJ, 'words.json')))
SENT_STARTS = []
_prev_end = True
for _w in WORDS:
    _ww = _w['w'] if isinstance(_w, dict) else _w[0]
    _st = _w['s'] if isinstance(_w, dict) else _w[1]
    if _prev_end:
        SENT_STARTS.append(_st)
    _prev_end = _ww.endswith(('.', '?', '!'))
LINES = build_sub_lines(WORDS)


def frame(ctx, sl, t, subs=True):
    TITLE_Y['y'] = getattr(SC, 'TITLE_Y', 150)
    tg = sl['start'] + t
    import engine as _E0; _E0.FACE_BOXES.clear()
    fit = getattr(SC, 'FIT_SCALE', None)
    FLUSH['sy'] = int(round(H / 2 * (1 - fit))) if fit else 90
    ctx.save()
    if fit:
        # shrink the whole picture so it sits inside the flush border
        ctx.translate(W / 2 * (1 - fit), H / 2 * (1 - fit))
        ctx.scale(fit, fit)
    d25 = getattr(SC, 'STYLE_25D', False) or os.environ.get('STYLE_25D') == '1'
    if d25:
        import engine as _E
        _E.STYLE['head'] = float(os.environ.get('HEAD', 2.45)); _E.STYLE['eye'] = float(os.environ.get('EYE', 1.28)); _E.STYLE['blush'] = float(os.environ.get('BLUSH', 0.2)); _E.STYLE['legs'] = float(os.environ.get('LEGS', 0.62)); _E.STYLE['norm'] = float(os.environ.get('NORM', 0.93)); _E.STYLE['shade'] = True; _E.STYLE['face'] = os.environ.get('FACE', 'ref')
        dur = max(0.1, sl['end'] - sl['start'])
        pp = ease(clamp(t / dur))
        idx = SC.SLIDES.index(sl)
        sgn = 1 if idx % 2 == 0 else -1
        z = 1.0 + 0.07 * pp
        # zoom effects: ease-out from a zoomed-in start, plus a quick punch-in at every sentence start
        z += 0.16 * (1 - ease(clamp(t / 0.5))) if sl['start'] > 0 else 0.0
        for _ts in SENT_STARTS:
            if sl['start'] <= _ts <= tg and tg - _ts < 1.2:
                d_ = tg - _ts
                z += 0.07 * math.sin(clamp(d_ / 0.18) * PI / 2) * math.exp(-max(0.0, d_ - 0.18) / 0.32)
        cdx = sgn * 26 * (pp - 0.5)
        cdy = -14 * (pp - 0.5)
        _E.STYLE['fg_dx'] = sgn * 30 * (pp - 0.5)     # foreground moves more than the background (parallax)
        _E.STYLE['fg_dy'] = 0.0
        ctx.translate(W / 2, H / 2); ctx.scale(z, z); ctx.translate(-W / 2 + cdx, -H / 2 + cdy)
    sl['fn'](ctx, t, tg)
    ctx.restore()
    if d25:
        # vignette + warm glow for depth
        vg = cairo.RadialGradient(W / 2, H * 0.45, H * 0.25, W / 2, H * 0.45, H * 0.75)
        vg.add_color_stop_rgba(0, 0, 0, 0, 0.0)
        vg.add_color_stop_rgba(1, 0, 0, 0, 0.55)
        ctx.set_source(vg); ctx.paint()
    border(ctx, tg, loop_text=getattr(SC, 'LOOP_BORDER', False))
    title_bar(ctx, sl['title'], t)
    if sl.get('trivia'):
        trivia_badge(ctx, t, *getattr(SC, 'BADGE_POS', (150, 158)))
    # slide fade-in from black
    if t < 0.12 and sl['start'] > 0:
        rect(ctx, 0, 0, W, H, '#000000', 1 - t / 0.12)
    if subs:
        subtitles(ctx, WORDS, LINES, tg)


def _valid(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f], capture_output=True, text=True)
    try:
        return r.returncode == 0 and float(r.stdout.strip()) > 0.1
    except ValueError:
        return False


def render_slide(i):
    sl = SC.SLIDES[i]
    out = os.path.join(PROJ, 'slides', f"{getattr(SC, 'PREFIX', 'gangstashorts_tupac_death')}_slide{sl['name']}.mp4")
    ra = float(os.environ.get('RESUME_AFTER', '0') or 0)     # skip slides already rendered (valid) after this epoch time
    if ra and os.path.exists(out) and os.path.getmtime(out) > ra and _valid(out):
        return out, -1
    n = int(round((sl['end'] - sl['start']) * FPS))
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    ctx = cairo.Context(surf)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra',
                          '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium',
                          '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out],
                         stdin=subprocess.PIPE)
    for f in range(n):
        ctx.save()
        ctx.set_operator(cairo.OPERATOR_SOURCE)
        rect(ctx, 0, 0, W, H, '#000000')
        ctx.restore()
        frame(ctx, sl, f / FPS)
        surf.flush()
        p.stdin.write(bytes(surf.get_data()))
    p.stdin.close()
    p.wait()
    return out, n


def preview(i, times):
    sl = SC.SLIDES[i]
    outs = []
    for t in times:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
        ctx = cairo.Context(surf)
        rect(ctx, 0, 0, W, H, '#000000')
        frame(ctx, sl, t)
        fn = os.path.join(PROJ, 'preview', f'p{i + 1}_{t:.1f}.png')
        surf.write_to_png(fn)
        outs.append(fn)
    return outs


if __name__ == '__main__':
    idx = ONLY or list(range(len(SC.SLIDES)))
    if MODE == 'preview':
        os.makedirs(os.path.join(PROJ, 'preview'), exist_ok=True)
        for i in idx:
            sl = SC.SLIDES[i]
            d = sl['end'] - sl['start']
            print(preview(i, [d * 0.25, d * 0.8]))
    else:
        os.makedirs(os.path.join(PROJ, 'slides'), exist_ok=True)
        with Pool(4) as pool:
            for out, n in pool.imap_unordered(render_slide, idx):
                print(out, n, flush=True)

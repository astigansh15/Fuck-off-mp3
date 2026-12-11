"""Cow-voice re-cut: new narration (+ cow small talk) laid over an existing project's scenes.
usage: SCENES=scenes_x COW_ALL=1 FEATURED=X LEGS=0.5 python3 render_cowvoice.py <plan.json>
plan.json: {"src": "fifty-beefs", "out": "fifty-cowvoice", "prefix": "...", "narr": "raw_cow.wav",
  "tempo": 1.04, "maxgap": 0.6,
  "groups": [[raw_s, raw_e, old_s, old_e], ...],            # narration pieces -> old timeline span
  "banter": [[after_group_idx, "raw_linda.wav", s, e, "linda", [words...]], ...],
  "words": "wx.json:cow", "fix": {"old": "new"}}
"""
import sys, os, json, subprocess, math
import numpy as np
from multiprocessing import Pool
R = '/home/user/gangstashorts'
plan = json.load(open(sys.argv[1]))
OUTD = f"{R}/{plan['out']}"
sys.argv = [sys.argv[0], f"{R}/{plan['src']}", 'video']
import render as RD
import cairo
import engine as E
import cows
SR = 48000


def load(f, s=0, e=None, af=None):
    cmd = ['ffmpeg', '-v', 'error', '-i', f"{OUTD}/{f}", '-ss', str(s)] + (['-to', str(e)] if e else [])
    if af:
        cmd += ['-af', af]
    cmd += ['-f', 'f32le', '-ac', '1', '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).copy()


# ---------- narration: per-scene speed (group[4] = tempo), cap long silences ----------
wx = json.load(open(f"{OUTD}/wx.json"))
RAWW = [dict(w) for w in wx[plan['words']]]
for k, v in plan.get('fix', {}).items():
    for w in RAWW:
        if w['w'] == k:
            w['w'] = v
RAWW = [w for w in RAWW if w['w']]
fr = int(SR * 0.02)
maxgap = plan.get('maxgap', 0.6)
pieces = []
timeline = []
GI = []
subs = []
t = 0.0


def add_audio(a):
    global t
    pieces.append(a)
    t += len(a) / SR


for gi, g in enumerate(plan['groups']):
    rs0, re0, os_, oe = g[:4]
    tempo = g[4] if len(g) > 4 else plan.get('tempo', 1.0)
    src = g[5] if len(g) > 5 else plan['narr']
    narr = load(src, rs0, re0, af=f'atempo={tempo}' if tempo != 1 else None)
    WW = RAWW if len(g) <= 6 else [w for w in wx[g[6]] if w['w']]
    for w in WW:
        w['w'] = plan.get('fix', {}).get(w['w'], w['w'])
    WW = [w for w in WW if w['w']]
    NW = [dict(w, s=(w['s'] - rs0) / tempo, e=(w['e'] - rs0) / tempo) for w in WW if rs0 <= w['s'] < re0]
    en = np.array([20 * np.log10(np.sqrt(np.mean(narr[i:i + fr] ** 2)) + 1e-9) for i in range(0, len(narr), fr)])
    loud = en > -42
    f1 = len(en)
    seg_map = []
    i = 0; cur = 0
    while i < f1:
        if not loud[i]:
            j = i
            while j < f1 and not loud[j]:
                j += 1
            if (j - i) * 0.02 > maxgap and i > 0 and j < f1:
                keep = int(maxgap / 2 / 0.02)
                seg_map.append((cur * 0.02, (i + keep) * 0.02))
                cur = j - keep
            i = j
        else:
            i += 1
    seg_map.append((cur * 0.02, f1 * 0.02))
    glen = len(narr) / SR
    starts = []
    for (s, e) in seg_map:
        ns = t
        add_audio(narr[int(s * SR):int(e * SR)])
        timeline.append((ns, t, 'narr', (s, e, 0.0, glen, os_, oe)))
        GI.append(gi)
        starts.append((s, e, ns))
    for w in NW:
        for (s, e, ns) in starts:
            if w['s'] < e:
                ws = max(w['s'], s)
                subs.append({'w': w['w'], 's': ns + ws - s, 'e': ns + max(ws + 0.1, min(w['e'], e)) - s})
                break
    for bt in plan['banter']:
        if bt[0] == gi:
            _, f, s, e, who, words = bt[:6]
            mood = bt[6] if len(bt) > 6 else 'light'
            a = load(f, s, e, af=plan.get('banter_af'))
            a = np.concatenate([np.zeros(int(SR * 0.12), np.float32), a * 1.15, np.zeros(int(SR * 0.15), np.float32)])
            ns = t
            add_audio(a)
            timeline.append((ns, t, 'banter', (who, oe, mood)))
            dur = t - ns - 0.3
            tot = sum(len(x) for x in words)
            p = ns + 0.15
            for x in words:
                d = dur * len(x) / tot
                subs.append({'w': x, 's': p, 'e': p + d})
                p += d
if plan.get('tail'):
    td, tos, toe, ttxt = plan['tail']
    ns = t
    add_audio(np.zeros(int(SR * td), np.float32))
    timeline.append((ns, t, 'narr', (0.0, td, 0.0, td, tos, toe)))
    GI.append(-1)
    TAIL = (ns, ttxt)
else:
    TAIL = None
audio = np.concatenate(pieces)
TOTAL = len(audio) / SR
os.makedirs(f"{OUTD}/short/slides", exist_ok=True)
import wave
with wave.open(f"{OUTD}/short/narration.wav", 'wb') as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((np.clip(audio, -1, 1) * 32767).astype(np.int16).tobytes())
SUBS = subs
LINES = E.build_sub_lines(SUBS)
print('total', round(TOTAL, 2), 'final', round(TOTAL + 0.3, 2), flush=True)

SAL = cows.make_cow('#ffffff', '#2b2b2b', seed=21, hair='tuft', hair_color='#3a2a1a')
LINDA = cows.make_cow('#e9d8b8', '#a0522d', female=True, seed=33, bow='#ff4d6d', hair='tuft', hair_color='#5a3618')
O_PLAIN = None


def chat_panel(ctx, who, lt, mood='light'):
    """two friendly cows in a bubble at the bottom; the speaker bounces and talks"""
    global O_PLAIN
    if O_PLAIN is None:
        O_PLAIN = {'sal': dict(RD.SC.O_DJ, tag=None, shirt='#e63946'), 'linda': dict(RD.SC.O_DJ, tag=None, shirt='#ff8fab')}
    pop = E.ease_out_back(E.clamp(lt / 0.25))
    ctx.save()
    ctx.translate(540, 1690); ctx.scale(pop, pop); ctx.translate(-540, -1690)
    E.fill_rrect(ctx, 150, 1530, 780, 300, 60, '#120a1f', 0.82)
    ctx.set_line_width(5); E.rrect(ctx, 150, 1530, 780, 300, 60); E.col(ctx, '#ffd166'); ctx.stroke()
    for P, x, name, me in ((SAL, 360, 'SAL', who == 'sal'), (LINDA, 720, 'LINDA', who == 'linda')):
        b = abs(math.sin(lt * 9)) * 10 if (me and mood != 'serious') else 0
        E.draw_person(ctx, P, O_PLAIN[name.lower()], x, 1905 - b, 330, 'front', lt, 'idle_talk' if me else 'stand',
                      ('sad' if mood == 'serious' else 'happy') if me else ('worried' if mood == 'serious' else 'smirk'), talk=me, upper_only=True)
        E.fill_rrect(ctx, x - 70, 1755, 140, 44, 14, '#ffd166' if me else '#3a2a4a')
        E.text(ctx, name, x, 1787, 30, '#120a1f' if me else '#ffffff')
    ctx.restore()


def overlays(ctx, tn):
    if plan.get('badge'):
        E.fill_rrect(ctx, 250, 1772, 580, 40, 14, '#000000', 0.55)
        E.text(ctx, plan['badge'], 540, 1799, 22, '#ffd166')
    if TAIL and tn >= TAIL[0]:
        k = E.ease_out_back(E.clamp((tn - TAIL[0]) / 0.35))
        ctx.save(); ctx.translate(540, 1180); ctx.scale(k, k)
        E.fill_rrect(ctx, -430, -90, 860, 180, 40, '#120a1f', 0.9)
        ctx.set_line_width(6); E.rrect(ctx, -430, -90, 860, 180, 40); E.col(ctx, '#ffd166'); ctx.stroke()
        E.text(ctx, 'Stay tuned to', 0, -12, 52, '#ffffff')
        E.text(ctx, 'gangstashorts', 0, 58, 64, '#ffd166')
        ctx.restore()


def slide_at(tg):
    for sl in RD.SC.SLIDES:
        if sl['start'] <= tg < sl['end']:
            return sl
    return RD.SC.SLIDES[-1]


def set_expr(tn):
    ex = plan.get('exprs')
    if not ex:
        return
    g = -1
    for k, (ns, ne, kind, d) in enumerate(timeline):
        if ns <= tn < ne:
            g = GI[k]; break
    cows.EXPR_OVERRIDE['v'] = ex[g] if 0 <= g < len(ex) else None


def old_time(tn):
    for ns, ne, kind, d in timeline:
        if ns <= tn < ne:
            if kind == 'narr':
                s, e, rs, re_, os_, oe = d
                raw = s + (tn - ns)
                return os_ + (raw - rs) / max(0.01, re_ - rs) * (oe - os_), None
            who, oe, mood = d
            return oe - 0.25 + 0.2 * (tn - ns), (who, tn - ns, mood)
    ns, ne, kind, d = timeline[-1]
    return (d[5] if kind == 'narr' else d[1]) - 0.02, None



FPS = RD.FPS
N = int(round(TOTAL * FPS))
JOBS = [(i, min(N, i + 60)) for i in range(0, N, 60)]


def work(j):
    f0, f1 = j
    out = f"{OUTD}/short/part_{f0:06d}.mp4"
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, RD.W, RD.H); ctx = cairo.Context(surf)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{RD.W}x{RD.H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', out],
                         stdin=subprocess.PIPE)
    for f in range(f0, f1):
        tn = f / FPS
        to, chat = old_time(tn)
        set_expr(tn)
        sl = slide_at(to)
        ctx.save(); ctx.set_operator(cairo.OPERATOR_SOURCE); RD.rect(ctx, 0, 0, RD.W, RD.H, '#000000'); ctx.restore()
        RD.frame(ctx, sl, max(0.0, to - sl['start']), subs=False)
        if chat:
            chat_panel(ctx, *chat)
        E.subtitles(ctx, SUBS, LINES, tn)
        overlays(ctx, tn)
        surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()
    return out


if __name__ == '__main__':
    if os.environ.get('STILLS'):
        for tn in map(float, os.environ['STILLS'].split(',')):
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, RD.W, RD.H); ctx = cairo.Context(surf)
            to, chat = old_time(tn); set_expr(tn); sl = slide_at(to)
            RD.rect(ctx, 0, 0, RD.W, RD.H, '#000'); RD.frame(ctx, sl, max(0, to - sl['start']), subs=False)
            if chat: chat_panel(ctx, *chat)
            E.subtitles(ctx, SUBS, LINES, tn)
            overlays(ctx, tn)
            surf.write_to_png(f"{OUTD}/still_{tn:.0f}.png")
        sys.exit()
    for f in os.listdir(f"{OUTD}/short"):
        if f.startswith('part_'): os.remove(f"{OUTD}/short/{f}")
    with Pool(int(os.environ.get('PROCS', 4))) as pool:
        parts = sorted(pool.map(work, JOBS))
    open(f"{OUTD}/short/l.txt", 'w').write(''.join(f"file '{x}'\n" for x in parts))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f"{OUTD}/short/l.txt", '-c', 'copy', f"{OUTD}/short/slides/cut.mp4"], check=True)
    for x in parts: os.remove(x)
    import glob, shutil
    beat = glob.glob(f"{R}/{plan['src']}/music/*.wav")[0]
    subprocess.run(['python3', f'{R}/engine/mix_audio.py', f"{OUTD}/short", beat, f'{TOTAL:.3f}'], check=True, stdout=subprocess.DEVNULL)
    th = glob.glob(f"{R}/{plan['src']}/{plan['prefix']}_thumbnail_vertical_1080x1920.jpg")
    if th: shutil.copy(th[0], f"{OUTD}/short/")
    subprocess.run(['bash', f'{R}/build_final.sh', f"{plan['out']}/short", plan['prefix'], f'{TOTAL:.3f}'], check=True, cwd=R,
                   env={**os.environ, 'AUDIO': 'narration_music.wav'})
    shutil.move(f"{OUTD}/short/{plan['prefix']}_FINAL.mp4", f"{OUTD}/{plan['prefix']}_COWVOICE.mp4")
    print('OK', f"{OUTD}/{plan['prefix']}_COWVOICE.mp4")

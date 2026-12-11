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
    a = a.copy()
    n = min(len(a) // 2, int(SR * 0.012))
    if n > 0:
        r = np.linspace(0, 1, n, dtype=np.float32)
        a[:n] *= r; a[-n:] *= r[::-1]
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
                subs.append({'w': w['w'], 's': ns + ws - s, 'e': ns + max(ws + 0.1, min(w['e'], e)) - s, 'g': gi})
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
    td, tos, toe, ttxt = plan['tail'][:4]
    ns = t
    if len(plan['tail']) > 4:
        fa = load(plan['tail'][4])
        lead = 0.25
        add_audio(np.concatenate([np.zeros(int(SR * lead), np.float32), fa, np.zeros(int(SR * max(0.3, td - lead - len(fa) / SR)), np.float32)]))
        for w in wx[plan['tail'][5]]:
            ww = plan.get('fix', {}).get(w['w'], w['w'])
            if ww: subs.append({'w': ww, 's': ns + lead + w['s'], 'e': ns + lead + w['e']})
        td = t - ns
    else:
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
    if TAIL and TAIL[1] and tn >= TAIL[0]:
        k = E.ease_out_back(E.clamp((tn - TAIL[0]) / 0.35))
        ctx.save(); ctx.translate(540, 1180); ctx.scale(k, k)
        E.fill_rrect(ctx, -430, -90, 860, 180, 40, '#120a1f', 0.9)
        ctx.set_line_width(6); E.rrect(ctx, -430, -90, 860, 180, 40); E.col(ctx, '#ffd166'); ctx.stroke()
        l1, l2 = (TAIL[1].split('|') + [''])[:2] if '|' in TAIL[1] else ('Stay tuned to', 'gangstashorts')
        E.text(ctx, l1, 0, -12, 52, '#ffffff')
        E.text(ctx, l2, 0, 58, 64, '#ffd166')
        ctx.restore()


def slide_at(tg):
    for sl in RD.SC.SLIDES:
        if sl['start'] <= tg < sl['end']:
            return sl
    return RD.SC.SLIDES[-1]


def set_look(tn):
    lk = plan.get('looks')
    if not lk:
        cows.LOOK['v'] = None; return
    g = -1
    for k, (ns, ne, kind, d) in enumerate(timeline):
        if ns <= tn < ne:
            g = GI[k]; break
    name = lk[g] if 0 <= g < len(lk) else lk[-1]
    cows.LOOK['v'] = plan.get('outfits', {}).get(name) if name else None


cows.LIPSYNC['others_quiet'] = bool(plan.get('speakers'))


def set_speaker(tn):
    sp = plan.get('speakers')
    if not sp:
        return
    g = -1
    for k, (ns, ne, kind, d) in enumerate(timeline):
        if ns <= tn < ne:
            g = GI[k]; break
    who = sp[g] if 0 <= g < len(sp) else None
    for n in plan.get('members', []):
        P = getattr(RD.SC, n, None)
        if P is not None:
            P.featured = (n == who)


def set_expr(tn):
    ex = plan.get('exprs')
    if not ex:
        return
    g = -1
    for k, (ns, ne, kind, d) in enumerate(timeline):
        if ns <= tn < ne:
            g = GI[k]; break
    cows.EXPR_OVERRIDE['v'] = ex[g] if 0 <= g < len(ex) else None


GSPAN = {}
for (ns_, ne_, kind_, d_), g_ in zip([x for x in timeline if x[2] == 'narr'], GI):
    a_, b_ = GSPAN.get(g_, (ns_, ne_))
    GSPAN[g_] = (min(a_, ns_), max(b_, ne_))


def old_time(tn):
    nk = -1
    for ns, ne, kind, d in timeline:
        if kind == 'narr': nk += 1
        if ns <= tn < ne:
            if kind == 'narr':
                s, e, rs, re_, os_, oe = d
                g0, g1 = GSPAN[GI[nk]] if GI[nk] >= 0 else (ns, ne)
                return os_ + (tn - g0) / max(0.01, g1 - g0) * (oe - os_), None
            who, oe, mood = d
            return oe - 0.25 + 0.2 * (tn - ns), (who, tn - ns, mood)
    ns, ne, kind, d = timeline[-1]
    return (d[5] if kind == 'narr' else d[1]) - 0.02, None



FPS = RD.FPS
N = int(round(TOTAL * FPS))
# lip-sync envelope from the artist's voice (the sign-off tail is another speaker -> mouth closed)
_hop = SR // FPS
_env = np.array([np.sqrt(np.mean(audio[i * _hop:(i + 1) * _hop] ** 2) + 1e-12) for i in range(N + 1)])
_db = 20 * np.log10(_env)
_raw = np.clip((_db + 38) / 22, 0, 1)
MOUTHV = np.zeros_like(_raw)
for i in range(1, len(_raw)):
    a_ = 0.75 if _raw[i] > MOUTHV[i - 1] else 0.45          # fast open, softer close
    MOUTHV[i] = MOUTHV[i - 1] + a_ * (_raw[i] - MOUTHV[i - 1])
MOUTH2V = np.zeros_like(MOUTHV)
if TAIL:
    MOUTH2V[int(TAIL[0] * FPS):] = MOUTHV[int(TAIL[0] * FPS):]
    MOUTHV[int(TAIL[0] * FPS):] = 0
TAIL_PEACE = max([w['s'] for w in subs if TAIL and w['s'] >= TAIL[0]] or [99]) - (TAIL[0] if TAIL else 0) - 0.1


# talking state for body language: on if voice within +-0.35 s, eased over ~0.4 s (no arm jumps)
_on = (_raw > 0.15).astype(float)
_w = int(0.35 * FPS)
_on = np.array([_on[max(0, i - _w):i + _w + 1].max() for i in range(len(_on))])
KV = np.zeros_like(_on); KV[0] = _on[0]
for i in range(1, len(_on)):
    KV[i] = KV[i - 1] + 0.12 * (_on[i] - KV[i - 1])


def set_mouth(tn):
    i = min(len(MOUTHV) - 1, int(round(tn * FPS)))
    cows.MOUTH['v'] = float(MOUTHV[i])
    E.ARTIST['k'] = float(KV[i]); E.ARTIST['g'] = float(MOUTHV[i])
JOBS = [(i, min(N, i + 60)) for i in range(0, N, 60)]



# ---------------- speech bubble + "never cover a side character's face" ----------------
BUBBLE = plan.get('bubble', True) and not os.environ.get('BUBBLE_OFF')
COMIC = plan.get('comic') or os.environ.get('COMIC') == '1'
PLACES = {}
LINE_SIDE = {}


def _mbox(m, x0, y0, x1, y1):
    M = cairo.Matrix(*m)
    pts = [M.transform_point(a, b) for a, b in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]
    xs = [q[0] for q in pts]; ys = [q[1] for q in pts]
    return (min(xs), min(ys), max(xs), max(ys))


def _ov(a, b, m=8):
    w = min(a[2], b[2] + m) - max(a[0], b[0] - m)
    h = min(a[3], b[3] + m) - max(a[1], b[1] - m)
    return w * h if w > 0 and h > 0 else 0.0


def cur_line(tn):
    for k, ln in enumerate(LINES):
        if ln['s'] <= tn < ln['e']:
            return k, ln
    return None, None


def bubble_geom(ctx, k, hb, side):
    ln = LINES[k]
    ws = [E.clean_word(SUBS[i]['w']) for i in ln['idx']]
    size = 46
    tw = E.text_w(ctx, ' '.join(ws), size)
    bw, bh = tw + 64, size * 1.9
    hc = (hb[0] + hb[2]) / 2
    if side == 'above':
        bx, by = min(max(hc - bw / 2, 165), 915 - bw), hb[1] - bh - 48
    elif side == 'right':
        bx, by = hb[2] + 28, hb[1] - bh * 0.55
    elif side == 'left':
        bx, by = hb[0] - 28 - bw, hb[1] - bh * 0.55
    elif side == 'right_mid':
        bx, by = hb[2] + 22, (hb[1] + hb[3]) / 2 - bh / 2
    elif side == 'left_mid':
        bx, by = hb[0] - 22 - bw, (hb[1] + hb[3]) / 2 - bh / 2
    elif side == 'right_low':
        bx, by = hb[2] + 28, hb[3] + 10
    else:
        bx, by = hb[0] - 28 - bw, hb[3] + 10
    ok = 150 <= bx and bx + bw <= 930 and 240 <= by and by + bh <= 1500
    return (bx, by, bx + bw, by + bh), ok, ws, size


def draw_bubble(ctx, tn, k, side, hb=None):
    hb = hb or cows.FEAT_HEAD[0]
    (x0, y0, x1, y1), ok, ws, size = bubble_geom(ctx, k, hb, side)
    x0 = min(max(x0, 150), 930 - (x1 - x0)) if not ok else x0
    x1 = x0 + (E.text_w(ctx, ' '.join(ws), size) + 64)
    y0 = max(y0, 240); y1 = y0 + size * 1.9
    ln = LINES[k]
    pop = E.ease_out_back(E.clamp((tn - ln['s']) / 0.18))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    hc = (hb[0] + hb[2]) / 2
    ctx.save(); ctx.identity_matrix()
    ctx.translate(cx, cy); ctx.scale(0.8 + 0.2 * pop, 0.8 + 0.2 * pop); ctx.translate(-cx, -cy)
    # tail toward his mouth
    if side.endswith('_low'):
        r_ = side.startswith('right')
        b1, b2, tip = ((x0 + 30, y0 + 2), (x0 + 70, y0 + 2), (hb[2] - 20, hb[3] - 10)) if r_ else ((x1 - 70, y0 + 2), (x1 - 30, y0 + 2), (hb[0] + 20, hb[3] - 10))
    elif side == 'above':
        b1, b2, tip = (hc - 26 if x0 < hc - 26 < x1 else cx - 26, y1 - 2), (hc + 18 if x0 < hc + 18 < x1 else cx + 18, y1 - 2), (hc + 10, hb[1] + 6)
    elif side in ('right', 'right_mid'):
        b1, b2, tip = (x0 + 2, cy - 14), (x0 + 2, cy + 20), (hb[2] - 18, hb[1] + (hb[3] - hb[1]) * 0.55)
    else:
        b1, b2, tip = (x1 - 2, cy - 14), (x1 - 2, cy + 20), (hb[0] + 18, hb[1] + (hb[3] - hb[1]) * 0.55)
    def shape():
        E.rrect(ctx, x0, y0, x1 - x0, y1 - y0, 34)
        ctx.move_to(*b1); ctx.line_to(*tip); ctx.line_to(*b2); ctx.close_path()
    shape(); ctx.set_source_rgba(0, 0, 0, 0.35); ctx.save(); ctx.translate(5, 7); ctx.restore(); 
    ctx.set_line_width(10); ctx.set_source_rgb(0.07, 0.04, 0.12); ctx.stroke()
    shape(); ctx.set_source_rgb(1, 1, 1); ctx.fill()
    sp = E.text_w(ctx, ' ', size)
    x = x0 + 32
    for i, wd in zip(ln['idx'], ws):
        live = SUBS[i]['s'] <= tn < SUBS[i]['e'] + 0.12
        said = SUBS[i]['s'] - 0.02 <= tn
        c = '#7b2cbf' if live else ('#111111' if said else '#9a9a9a')
        x += E.text(ctx, wd, x, cy + size * 0.36, size, c, align='left') + sp
    ctx.restore()


if os.environ.get('COW_ALL') == '1':
    MASCOT = cows.make_cow('#c99a6b', '#8a5a2b', seed=77, hair='tuft', hair_color='#5a3618') if cows.DOG else cows.make_cow('#f4f1ea', '#1b1b1b', seed=77, hair='tuft', hair_color='#1b1b1b')
else:   # human mode: a human gangstashorts host
    MASCOT = E.Person('#8d5524', 'waves', '#111111', facial='goatee', build=1.05)
MASCOT.lipsync2 = True
O_MASCOT = E.outfit(shirt='#f8f9fa', pants='#1d1d1d', shoes='#e63946', jacket='#e63946', tag='GANGSTASHORTS', chain='gold')
O_MASCOT['fit'] = 'baggy'; O_MASCOT['acc'] = ('shades',)


def draw_mascot(ctx, tn):
    lt = tn - TAIL[0]
    k = E.ease_out_back(E.clamp(lt / 0.5))
    i = min(len(MOUTH2V) - 1, int(round(tn * FPS)))
    cows.MOUTH2['v'] = float(MOUTH2V[i])
    n0 = len(E.FACE_BOXES)
    ctx.save(); ctx.identity_matrix()
    E.draw_person(ctx, MASCOT, O_MASCOT, 540, 1640 + (1 - k) * 1000, 660, 'front', lt, 'mic',
                  'cheer' if lt > TAIL_PEACE else 'happy', talk=False)
    ctx.restore()
    cows.MOUTH2['v'] = None
    return max(E.FACE_BOXES[n0:], key=lambda b: b[2] - b[0]) if len(E.FACE_BOXES) > n0 else None



# ---------------- COMIC BUBBLES (user 2026-12-11): narration = yellow caption box at the top, dialogue = round white
# balloon with a tail to the speaker's mouth; both wrap to max 2 rows, karaoke highlight, never the bottom subtitle bar.
def _comic_lines():
    try:
        sp = json.load(open(f"{R}/{plan['src']}/spec.json"))
        narr_g = {k + 1 for k, L in enumerate(sp.get('lines', [])) if L.get('narr')}
    except Exception:
        narr_g = set()
    out, cur = [], []
    for i, w in enumerate(SUBS):
        if cur and SUBS[cur[-1]].get('g') != w.get('g'):
            out.append(cur); cur = []
        cur.append(i)
        txt = ' '.join(SUBS[j]['w'] for j in cur)
        endp = w['w'][-1:] in '.?!'
        if endp or len(cur) >= 8 or len(txt) >= 40 or (w['w'][-1:] in ',:' and len(cur) >= 4):
            out.append(cur); cur = []
    if cur:
        out.append(cur)
    res = []
    for k, idx in enumerate(out):
        s_ = SUBS[idx[0]]['s'] - 0.08
        e_ = SUBS[idx[-1]]['e'] + 0.45
        if k + 1 < len(out):
            e_ = min(e_, SUBS[out[k + 1][0]]['s'] - 0.04)
        res.append(dict(idx=idx, s=max(0.0, s_), e=e_, narr=SUBS[idx[0]].get('g') in narr_g))
    return res


CLINES = _comic_lines() if COMIC else []
CFONT = 'Comic Neue'


def _cwrap(ctx, idx, size, maxw):
    rows, row = [], []
    for i in idx:
        trial = ' '.join(E.clean_word(SUBS[j]['w']) for j in row + [i])
        if row and E.text_w(ctx, trial, size) > maxw:
            rows.append(row); row = [i]
        else:
            row.append(i)
    if row:
        rows.append(row)
    return rows


def _cwords(ctx, tn, rows, x0, y0, size, lh, center=None):
    sp = E.text_w(ctx, ' ', size)
    for r, row in enumerate(rows):
        ws = [E.clean_word(SUBS[i]['w']) for i in row]
        rw = E.text_w(ctx, ' '.join(ws), size)
        x = (center - rw / 2) if center is not None else x0
        y = y0 + r * lh
        for i, wd in zip(row, ws):
            live = SUBS[i]['s'] <= tn < SUBS[i]['e'] + 0.12
            said = SUBS[i]['s'] - 0.02 <= tn
            c = '#c1121f' if live else ('#111111' if said else '#8d8d8d')
            x += E.text(ctx, wd, x, y, size, c, align='left', family=CFONT) + sp


def comic_bubble(ctx, tn):
    ln = next((c for c in CLINES if c['s'] <= tn < c['e']), None)
    if ln is None:
        return
    pop = E.ease_out_back(E.clamp((tn - ln['s']) / 0.16))
    ctx.save(); ctx.identity_matrix()
    if ln['narr']:                                  # narration caption box (comic "meanwhile..." panel)
        size, lh = 46, 58
        rows = _cwrap(ctx, ln['idx'], size, 620)
        w = max(E.text_w(ctx, ' '.join(E.clean_word(SUBS[i]['w']) for i in r), size) for r in rows) + 70
        h = len(rows) * lh + 40
        x0, y0 = 540 - w / 2, 372
        ctx.translate(540, y0 + h / 2); ctx.scale(0.85 + 0.15 * pop, 0.85 + 0.15 * pop); ctx.translate(-540, -(y0 + h / 2))
        E.rect(ctx, x0 + 9, y0 + 9, w, h, '#000000', 0.45)
        E.rect(ctx, x0, y0, w, h, '#ffe45c')
        ctx.rectangle(x0, y0, w, h); ctx.set_line_width(6); ctx.set_source_rgb(0.07, 0.05, 0.05); ctx.stroke()
        tw = E.text_w(ctx, 'ANDING · KUWENTO', 24) + 28                     # small name tab on the corner
        E.rect(ctx, x0 + 18, y0 - 30, tw, 36, '#111111')
        E.text(ctx, 'ANDING · KUWENTO', x0 + 18 + tw / 2, y0 - 12 + 9, 24, '#ffe45c')
        _cwords(ctx, tn, rows, 0, y0 + 20 + lh * 0.72, size, lh, center=540)
    else:                                           # dialogue balloon with tail to the speaker
        hb = cows.FEAT_HEAD[0] if cows.FEAT_HEAD else None
        size, lh = 48, 58
        rows = _cwrap(ctx, ln['idx'], size, 500)
        w = max(E.text_w(ctx, ' '.join(E.clean_word(SUBS[i]['w']) for i in r), size) for r in rows) + 84
        h = len(rows) * lh + 46
        hc = (hb[0] + hb[2]) / 2 if hb else 540
        top = hb[1] if hb else 1150
        cx = min(max(hc, 190 + w / 2), 890 - w / 2)
        y1 = max(top - 46, 420 + h); y0 = y1 - h
        tip = (hc + (14 if hc < cx else -14), (top + 10) if hb else y1 + 60)
        ctx.translate(cx, y1); ctx.scale(0.8 + 0.2 * pop, 0.8 + 0.2 * pop); ctx.translate(-cx, -y1)
        bx = min(max(hc, cx - w / 2 + 70), cx + w / 2 - 70)
        def shape():
            ctx.new_path(); ctx.save(); ctx.translate(cx, (y0 + y1) / 2); ctx.scale(w / 2 + 18, h / 2 + 8)
            ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore()
            ctx.move_to(bx - 26, y1 - 6); ctx.curve_to(bx - 10, y1 + 20, tip[0] - 6, tip[1] - 30, tip[0], tip[1])
            ctx.curve_to(tip[0] + 2, tip[1] - 40, bx + 20, y1 + 10, bx + 24, y1 - 6); ctx.close_path()
        ctx.save(); ctx.translate(8, 9); shape(); ctx.set_source_rgba(0, 0, 0, 0.4); ctx.fill(); ctx.restore()
        shape(); ctx.set_line_width(11); ctx.set_source_rgb(0.07, 0.05, 0.05); ctx.stroke_preserve()
        ctx.set_source_rgb(1, 1, 1); ctx.fill()
        nm = {'ANDING': 'ANDING', 'LOLO_LIMS': 'LOLO LIMS', 'MANONG_ROGER': 'MANONG ROGER', 'ESTUDIANTE': 'ESTUDYANTE'}
        _cwords(ctx, tn, rows, 0, y0 + 23 + lh * 0.72, size, lh, center=cx)
    ctx.restore()


def render_one(ctx, tn, place=True, bubble=True):
    to, chat = old_time(tn)
    set_speaker(tn); set_expr(tn); set_mouth(tn); set_look(tn)
    sl = slide_at(to)
    sid = RD.SC.SLIDES.index(sl)
    cows.PLACE.update(PLACES.get(sid, {'s': None, 'dx': 0.0}) if place else {'s': None, 'dx': 0.0})
    cows.FEAT_INFO.clear(); cows.FEAT_HEAD.clear()
    ctx.save(); ctx.set_operator(cairo.OPERATOR_SOURCE); RD.rect(ctx, 0, 0, RD.W, RD.H, '#000000'); ctx.restore()
    RD.frame(ctx, sl, max(0.0, to - sl['start']), subs=False)
    if chat:
        chat_panel(ctx, *chat)
    speaking = not (TAIL and tn >= TAIL[0])
    k, ln = cur_line(tn)
    if TAIL and not speaking and plan.get('mascot'):
        mh = draw_mascot(ctx, tn)
        if bubble and k is not None and mh:
            draw_bubble(ctx, tn, k, 'above', hb=mh)
        overlays(ctx, tn)
        return RD.SC.SLIDES.index(sl)
    if COMIC:
        if bubble and speaking:
            comic_bubble(ctx, tn)
        overlays(ctx, tn)
        return sid
    side = LINE_SIDE.get(k, 'sub') if k is not None else 'sub'
    if bubble and BUBBLE and speaking and k is not None and side != 'sub' and cows.FEAT_HEAD:
        draw_bubble(ctx, tn, k, side)
    elif bubble:
        E.subtitles(ctx, SUBS, LINES, tn)
    overlays(ctx, tn)
    return sid


def prepass():
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, RD.W, RD.H); ctx = cairo.Context(surf)
    per = {}
    for f in range(0, N, 8):
        sid = render_one(ctx, f / FPS, place=False, bubble=False)
        for inf in cows.FEAT_INFO:
            if not inf['upper']:
                per.setdefault(sid, []).append(inf)
    scales = [FEAT_SCALE_ - i * 0.1 for i in range(int((FEAT_SCALE_ - 1.0) / 0.1) + 1)] + [1.0]
    for sid, infos in per.items():
        best = None
        for sc in scales:
            for dx in (0, -60, 60, -120, 120, -180, 180, -240, 240):
                tot = 0.0; bad = False
                for inf in infos:
                    x, y, h = inf['x'] + dx, inf['y'], inf['h'] * sc
                    bb = _mbox(inf['m'], x - 0.3 * h, y - h, x + 0.3 * h, y)
                    if bb[0] < 110 or bb[2] > 970:
                        bad = True; break
                    tot += sum(_ov(bb, fb) for fb in inf['pre'])
                if bad:
                    continue
                key = (tot > 0, tot, -sc, abs(dx))
                if best is None or key < best[0]:
                    best = (key, sc, dx)
            if best and not best[0][0]:
                break
        if best:
            PLACES[sid] = {'s': best[1], 'dx': best[2]}
    # bubble side per subtitle line (checked against every other face on screen)
    for k, ln in enumerate(LINES):
        if TAIL and ln['s'] >= TAIL[0]:
            continue
        SIDES = ('above', 'right', 'left', 'right_mid', 'left_mid', 'right_low', 'left_low')
        score = {sd: [0, 0.0, 0.0] for sd in SIDES}
        n = 0
        t_ = ln['s'] + 0.05
        while t_ < ln['e']:
            render_one(ctx, t_, bubble=False)
            t_ += 0.25
            if not cows.FEAT_HEAD:
                continue
            n += 1
            hb = cows.FEAT_HEAD[0]
            others = [b for b in E.FACE_BOXES if b != hb and b[2] - b[0] > 40]
            surf.flush()
            img = np.frombuffer(surf.get_data(), np.uint8).reshape(RD.H, RD.W, 4)[:, :, :3].astype(np.float32).mean(axis=2)
            for sd in score:
                box, ok, _, _ = bubble_geom(ctx, k, hb, sd)
                score[sd][0] += (not ok)
                score[sd][1] += sum(_ov(box, ob, 14) for ob in others)
                if ok:   # busy = cards / text / detail under the bubble (edge density)
                    a_ = img[int(box[1]):int(box[3]), int(box[0]):int(box[2])]
                    bf = float(np.mean(a_ > 150)) if a_.size else 0
                    score[sd][2] += (float(np.mean(np.abs(np.diff(a_, axis=1)) > 40)) + bf) if a_.size else 0
                    score[sd][1] += 1e5 * (bf > 0.06)      # a light card/label under it counts as blocked
        if n == 0:
            LINE_SIDE[k] = 'sub'; continue
        pref = {sd: i * 0.004 for i, sd in enumerate(SIDES)}     # slight preference order on ties
        LINE_SIDE[k] = min(SIDES, key=lambda sd: (score[sd][0] > 0, score[sd][1] > 0, score[sd][2] / n + pref[sd]))
        if score[LINE_SIDE[k]][0] > 0 or score[LINE_SIDE[k]][1] > 0:
            LINE_SIDE[k] = 'sub'
            # a bottom subtitle is still better than covering a face; if only a card is in the way, keep the least-busy bubble
            nofaces = [sd for sd in SIDES if score[sd][0] == 0 and score[sd][1] % 1e5 == 0]
            if nofaces:
                LINE_SIDE[k] = min(nofaces, key=lambda sd: (score[sd][1], score[sd][2]))
    print('placement', PLACES, flush=True)
    print('bubbles', LINE_SIDE, flush=True)


def work(j):
    f0, f1 = j
    out = f"{OUTD}/short/part_{f0:06d}.mp4"
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, RD.W, RD.H); ctx = cairo.Context(surf)
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{RD.W}x{RD.H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', out],
                         stdin=subprocess.PIPE)
    for f in range(f0, f1):
        tn = f / FPS
        render_one(ctx, tn)
        surf.flush(); p.stdin.write(bytes(surf.get_data()))
    p.stdin.close(); p.wait()
    return out


if __name__ == '__main__':
    FEAT_SCALE_ = cows.FEAT_SCALE
    if (FEAT_SCALE_ != 1.0 or BUBBLE) and not COMIC:
        prepass()
    if os.environ.get('STILLS'):
        for tn in map(float, os.environ['STILLS'].split(',')):
            surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, RD.W, RD.H); ctx = cairo.Context(surf)
            render_one(ctx, tn)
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
    if hasattr(RD.SC, 'sfx_cues') and os.environ.get('SKIT_SPEC'):     # skit sound effects (weather, set, rides, props)
        cues = RD.SC.sfx_cues()
        json.dump(cues, open(f"{OUTD}/short/sfx_cues.json", 'w'))
        nm = f"{OUTD}/short/narration_music.wav"
        subprocess.run(['python3', f'{R}/engine/sfx.py', f"{OUTD}/short", nm, 'sfx_cues.json', '_with_sfx.wav'], check=True, stdout=subprocess.DEVNULL)
        shutil.move(f"{OUTD}/short/_with_sfx.wav", nm)
        print('SFX', len(cues), 'cues')
    th = glob.glob(f"{R}/{plan['src']}/{plan['prefix']}_thumbnail_vertical_1080x1920.jpg")
    if th: shutil.copy(th[0], f"{OUTD}/short/")
    subprocess.run(['bash', f'{R}/build_final.sh', f"{plan['out']}/short", plan['prefix'], f'{TOTAL:.3f}'], check=True, cwd=R,
                   env={**os.environ, 'AUDIO': 'narration_music.wav'})
    shutil.move(f"{OUTD}/short/{plan['prefix']}_FINAL.mp4", f"{OUTD}/{plan['prefix']}_COWVOICE.mp4")
    print('OK', f"{OUTD}/{plan['prefix']}_COWVOICE.mp4")

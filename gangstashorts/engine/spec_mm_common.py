# WHO KILLED MR. PLATINUM? - murder mystery skit, shared cast + sets (exec'd by spec_mm1/2/3.py)
# Fictional crooked record boss "dies" at his own mansion party; Detective Ice-T questions the guests.
# Twist (part 3): Platinum faked it (ketchup + glitter shoes) to dodge paying royalties. No real artist is the culprit.
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_compton_common.py')).read())
exec(open(os.path.join(_HERE, 'iconic.py')).read())
use_iconic('ICET', 'SNOOP', 'METH', 'GHOST', 'EM', 'CARDI', 'ROSS', 'FLAV', 'FIFTY', 'BUSTA', 'MISSY', 'ODB')

# fictional victim: white hair, white suit, gold tie, glitter-silver shoes
PLATINUM_P = Person('#eab896', 'short', '#e9ecef', facial='mustache', beard_color='#e9ecef', heritage='white', age=1)
PLATINUM_O = O_(shirt='#ffffff', jacket='#f8f9fa', pants='#f1f3f5', shoes='#c0c0c0', tie='#ffd166', chain='gold',
                tag='MR. PLATINUM', sleeves='long')
CAST['PLATINUM'] = (PLATINUM_P, PLATINUM_O)
PLATINUM = PLATINUM_P
ORDER.append('PLATINUM')
KETCHUP = '#b3120f'


WALL = 1150                     # floor line of the back wall / far edge of the set


def _floor_rows(z0=10.0, z1=2.2, step=1.0):
    ys = []; z = z0
    while z > z1:
        ys.append(HORIZON + 2500 / z); z -= step
    return ys + [H + 40]


def _checker_floor(ctx, c1, c2, tile=1.0):
    ys = _floor_rows(step=tile)
    for r in range(len(ys) - 1):
        y0, y1 = ys[r], ys[r + 1]
        for c in range(-14, 14):
            X0, X1 = c * tile, (c + 1) * tile
            poly(ctx, [(floor_x(X0, y0), y0), (floor_x(X1, y0), y0), (floor_x(X1, y1), y1), (floor_x(X0, y1), y1)],
                 c1 if (r + c) % 2 == 0 else c2)


def _plank_floor(ctx, c1, c2):
    rect(ctx, 0, WALL, W, H - WALL, c1)
    for X in range(-16, 17):
        line(ctx, floor_x(X * 0.6, WALL), WALL, floor_x(X * 0.6, H + 40), H + 40, 2, c2, 0.5)
    for y in _floor_rows(step=0.8):
        line(ctx, 0, y, W, y, 1, c2, 0.25)


def _night_window(ctx, t, x, y, w, h, frame='#d4b483', curtains='#7b1e3a'):
    """Real-size window: rainy night sky, lightning, rain streaks on the glass."""
    f = _flash_amt(NOW['tg'])
    vgrad(ctx, x, y, w, h, [(0, '#0b132b'), (1, '#1c2541')])
    if f > 0:
        rect(ctx, x, y, w, h, '#dbe7ff', 0.75 * f)
        if f > 0.9:
            ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
            pts = [(x + w * 0.6, y)]; rr = random.Random(int(NOW['tg'] // 7))
            for k in range(5):
                pts.append((pts[-1][0] + rr.uniform(-w * 0.25, w * 0.25), y + h * (k + 1) / 5))
            for (ax, ay), (bx, by) in zip(pts, pts[1:]):
                line(ctx, ax, ay, bx, by, 2.5, '#ffffff')
            ctx.restore()
    rain_fx(ctx, t, NOW['tg'], x, y, x + w, y + h, n=max(8, int(w * h / 900)), a=0.55, slant=0.1)
    ctx.set_line_width(max(3, w * 0.05)); col(ctx, frame); ctx.rectangle(x, y, w, h); ctx.stroke()
    line(ctx, x + w / 2, y, x + w / 2, y + h, max(2, w * 0.03), frame); line(ctx, x, y + h * 0.45, x + w, y + h * 0.45, max(2, w * 0.03), frame)
    if curtains:
        for sx in (x - w * 0.22, x + w - w * 0.08):
            poly(ctx, [(sx, y - h * 0.06), (sx + w * 0.3, y - h * 0.06), (sx + w * 0.2, y + h * 1.04), (sx - w * 0.02, y + h * 1.04)], curtains)


def mansion(ctx, t):
    """Hollywood Hills mansion, stormy night. Real scale: 5.5 m ceiling, 3.2 m windows, 2.6 m double door."""
    m = ppm(WALL)
    ceil = WALL - 5.5 * m
    vgrad(ctx, 0, 0, W, ceil, [(0, '#1e1023'), (1, '#2e1a33')])
    for X in range(-8, 9, 2):
        line(ctx, floor_x(X, WALL), ceil, 540 + (floor_x(X, WALL) - 540) * 2.6, 0, 2, '#4a2d4f', 0.6)
    vgrad(ctx, 0, ceil, W, WALL - ceil, [(0, '#4a2a4f'), (1, '#5e3a5e')])
    rect(ctx, 0, ceil, W, 0.25 * m, '#d4b483')
    rect(ctx, 0, WALL - 0.18 * m, W, 0.18 * m, '#3a2340')
    for X in (-6.0, 6.0):
        cx = floor_x(X, WALL)
        rect(ctx, cx - 0.3 * m, ceil, 0.6 * m, WALL - ceil, '#e9d8a6')
        rect(ctx, cx - 0.42 * m, ceil, 0.84 * m, 0.3 * m, '#d4b483'); rect(ctx, cx - 0.42 * m, WALL - 0.3 * m, 0.84 * m, 0.3 * m, '#d4b483')
    for X in (-3.0, 3.0):
        _night_window(ctx, t, floor_x(X, WALL) - 0.75 * m, WALL - 3.6 * m, 1.5 * m, 3.2 * m)
    dx = 540; dw, dh = 1.8 * m, 2.6 * m
    rect(ctx, dx - dw / 2 - 0.15 * m, WALL - dh - 0.15 * m, dw + 0.3 * m, dh + 0.15 * m, '#d4b483')
    rect(ctx, dx - dw / 2, WALL - dh, dw, dh, '#5c2e0e'); line(ctx, dx, WALL - dh, dx, WALL, 2, '#2b1406')
    for sx in (-1, 1):
        fill_ellipse(ctx, dx + sx * 0.12 * m, WALL - 1.1 * m, 0.05 * m + 1, 0.05 * m + 1, '#ffd166')
    plaque_award(ctx, floor_x(-4.6, WALL), WALL - 2.0 * m, 0.9 * m, 'PLATINUM', 'platinum', t)
    plaque_award(ctx, floor_x(4.6, WALL), WALL - 2.0 * m, 0.9 * m, 'GOLD', 'gold', t)
    fill_rrect(ctx, 540 - 1.9 * m, WALL - 3.35 * m, 3.8 * m, 0.4 * m, 4, '#111')
    text(ctx, 'PLATINUM RECORDS - 25 YEARS', 540, WALL - 3.15 * m, max(12, int(0.24 * m)), '#ffd166')
    cy = ceil + 1.3 * m
    line(ctx, 540, ceil, 540, cy - 0.3 * m, 2, '#d4b483')
    for k in range(9):
        a = k / 8; x = 540 - 0.7 * m + 1.4 * m * a; y = cy + 0.15 * m * math.sin(math.pi * a)
        line(ctx, 540, cy - 0.3 * m, x, y, 1.5, '#d4b483', 0.8)
        g = 0.6 + 0.4 * math.sin(t * 3 + k)
        fill_ellipse(ctx, x, y + 0.12 * m, 0.12 * m, 0.16 * m, '#fff3b0', 0.35 * g); fill_ellipse(ctx, x, y + 0.1 * m, 0.04 * m, 0.08 * m, '#fffbe6')
    _checker_floor(ctx, '#f1f3f5', '#adb5bd')
    tx = floor_x(-4.8, 1260); ty = 1260; k = ppm(ty)
    fill_ellipse(ctx, tx, ty - 0.8 * k, 0.45 * k, 0.1 * k, '#d4b483'); rect(ctx, tx - 0.05 * k, ty - 0.8 * k, 0.1 * k, 0.8 * k, '#8d6e3f')
    for j in range(3):
        rect(ctx, tx - 0.2 * k + j * 0.17 * k, ty - 1.1 * k, 0.06 * k, 0.28 * k, '#2d6a4f')


def study(ctx, t):
    """Mansion study, storm outside: 4 m ceiling, 2.4 m bookshelves, a corkboard of suspects, a rainy window."""
    m = ppm(WALL); ceil = WALL - 4.0 * m
    vgrad(ctx, 0, 0, W, ceil, [(0, '#1a0f08'), (1, '#24150c')])
    vgrad(ctx, 0, ceil, W, WALL - ceil, [(0, '#3b2414'), (1, '#4a2e1c')])
    rect(ctx, 0, ceil, W, 0.2 * m, '#6f4518')
    for X in (-3.4, 3.4):
        x0 = floor_x(X, WALL) - 1.0 * m; y0 = WALL - 2.4 * m
        rect(ctx, x0, y0, 2.0 * m, 2.4 * m, '#5c3a21')
        rnd = random.Random(int(X * 10))
        for sh in range(5):
            yb = y0 + (sh + 1) * 0.46 * m
            rect(ctx, x0, yb, 2.0 * m, 0.05 * m, '#3e2614')
            x = x0 + 0.05 * m
            while x < x0 + 1.9 * m:
                bw = rnd.uniform(0.05, 0.09) * m; bh = rnd.uniform(0.25, 0.38) * m
                rect(ctx, x, yb - bh, bw, bh, rnd.choice(('#9b2226', '#005f73', '#ee9b00', '#3a5a40', '#6d597a')))
                x += bw + 1
    _night_window(ctx, t, floor_x(-6.2, WALL) - 0.6 * m, WALL - 2.5 * m, 1.2 * m, 1.6 * m, frame='#6f4518', curtains='#3a5a40')
    bx, by, bw, bh = 540 - 0.9 * m, WALL - 2.3 * m, 1.8 * m, 1.2 * m
    rect(ctx, bx - 4, by - 4, bw + 8, bh + 8, '#c9a227'); rect(ctx, bx, by, bw, bh, '#b08968')
    text(ctx, 'SUSPECTS', 540, by + 0.14 * m, max(11, int(0.17 * m)), '#111')
    pins = [(bx + bw * fx, by + bh * fy) for fx, fy in ((0.2, 0.45), (0.5, 0.4), (0.8, 0.45), (0.3, 0.8), (0.7, 0.8))]
    for (x, y) in pins:
        rect(ctx, x - 0.12 * m, y - 0.1 * m, 0.24 * m, 0.26 * m, '#f8f9fa'); rect(ctx, x - 0.1 * m, y - 0.08 * m, 0.2 * m, 0.16 * m, '#adb5bd')
    for a_, b_ in ((0, 1), (1, 2), (0, 3), (2, 4), (3, 4), (1, 4)):
        line(ctx, pins[a_][0], pins[a_][1] - 0.1 * m, pins[b_][0], pins[b_][1] - 0.1 * m, 1.5, '#d00000', 0.9)
    _plank_floor(ctx, '#3b2a20', '#1f140d')
    dy = 1290; k = ppm(dy)
    rect(ctx, 540 - 0.8 * k, dy - 0.75 * k, 1.6 * k, 0.1 * k, '#6f4518'); rect(ctx, 540 - 0.75 * k, dy - 0.65 * k, 1.5 * k, 0.65 * k, '#4a2e1c')
    rect(ctx, 540 + 0.45 * k, dy - 1.15 * k, 0.03 * k + 1, 0.4 * k, '#222')
    poly(ctx, [(540 + 0.3 * k, dy - 1.15 * k), (540 + 0.65 * k, dy - 1.15 * k), (540 + 0.55 * k, dy - 1.3 * k), (540 + 0.4 * k, dy - 1.3 * k)], '#2d6a4f')
    g = 0.85 + 0.15 * math.sin(t * 2)
    fill_ellipse(ctx, 540 + 0.47 * k, dy - 0.8 * k, 1.1 * k, 0.4 * k, '#ffe8a3', 0.18 * g)


def pool(ctx, t):
    """Back yard pool in a thunderstorm: 9 m palms, a 6 x 3.4 m pool house, a 2.1 m door, rain-pocked water."""
    f = _flash_amt(NOW['tg'])
    vgrad(ctx, 0, 0, W, 1000, [(0, '#05070f'), (0.8, '#141a2e'), (1, '#262b45')])
    if f > 0:
        rect(ctx, 0, 0, W, 1000, '#c9d6ff', 0.55 * f)
        rr = random.Random(int(NOW['tg'] // 7)); x = rr.uniform(200, 880); y = 0
        while y < 820:
            nx = x + rr.uniform(-60, 60); ny = y + rr.uniform(60, 120)
            if f > 0.9:
                line(ctx, x, y, nx, ny, 3, '#ffffff')
            x, y = nx, ny
    rnd = random.Random(4)
    for k in range(40):
        fill_ellipse(ctx, rnd.uniform(0, W), rnd.uniform(930, 990), 2, 2, rnd.choice(('#ffd166', '#f8f9fa')), 0.7)
    poly(ctx, [(0, 960), (260, 900), (520, 945), (800, 890), (1080, 940), (1080, 1000), (0, 1000)], '#0f1424')
    rect(ctx, 0, 1000, W, H - 1000, '#5c6470')
    hy = 1090; hm = ppm(hy)
    rect(ctx, 0, hy - 1.6 * hm, W, 1.6 * hm, '#1b3a2a')
    for X in (-6.5, -3.2):
        _palm(ctx, floor_x(X, 1110), 1110, 9 * ppm(1110), t)
    m = ppm(WALL); px0 = floor_x(1.0, WALL); pw, ph = 6 * m, 3.4 * m
    rect(ctx, px0, WALL - ph, pw, ph, '#e9d8a6')
    poly(ctx, [(px0 - 0.3 * m, WALL - ph), (px0 + pw / 2, WALL - ph - 1.6 * m), (px0 + pw + 0.3 * m, WALL - ph)], '#9c6644')
    fill_rrect(ctx, px0 + 0.8 * m, WALL - 2.3 * m, 1.4 * m, 1.0 * m, 3, '#ffd166', 0.95)
    rect(ctx, px0 + 3.7 * m, WALL - 2.1 * m, 1.0 * m, 2.1 * m, '#6f4518'); fill_ellipse(ctx, px0 + 4.55 * m, WALL - 1.0 * m, 3, 3, '#ffd166')
    text(ctx, 'POOL HOUSE', px0 + pw / 2, WALL - ph + 0.35 * m, max(12, int(0.3 * m)), '#6f4518')
    rect(ctx, 0, WALL, W, H - WALL, '#9aa3ad')
    for y in _floor_rows(step=1.0):
        line(ctx, 0, y, W, y, 1.5, '#6c757d', 0.6)
    for X in range(-14, 15):
        line(ctx, floor_x(X, WALL), WALL, floor_x(X, H + 40), H + 40, 1.5, '#6c757d', 0.5)
    y0, y1 = 1215, 1360
    poly(ctx, [(floor_x(-6, y0), y0), (floor_x(1.5, y0), y0), (floor_x(1.5, y1), y1), (floor_x(-6, y1), y1)], '#0077b6')
    poly(ctx, [(floor_x(-5.8, y0 + 6), y0 + 6), (floor_x(1.3, y0 + 6), y0 + 6), (floor_x(1.3, y1 - 4), y1 - 4), (floor_x(-5.8, y1 - 4), y1 - 4)], '#00a6d6')
    rnd = random.Random(2)
    for k in range(18):
        ph_ = (t * 1.6 + rnd.random()) % 1; yy = rnd.uniform(y0 + 10, y1 - 8); xx = rnd.uniform(floor_x(-5.6, yy), floor_x(1.1, yy))
        ctx.save(); ctx.translate(xx, yy); ctx.scale(1, 0.3); ctx.arc(0, 0, 3 + 18 * ph_, 0, 2 * PI); ctx.restore()
        ctx.set_line_width(1.5); col(ctx, '#caf0f8', 0.7 * (1 - ph_)); ctx.stroke()
    puddle_fx(ctx, t, NOW['tg'], 1400, 1800)


BG.update(mansion=mansion, study=study, pool=pool)


def glitter_steps(ctx, t, pts):
    """Sparkly silver footprints along pts [(x, y), ...]."""
    for k, (x, y) in enumerate(pts):
        sc = ppm(y) / ppm(Y_FRONT)
        ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc); ctx.rotate(-0.3 if k % 2 else 0.3)
        fill_ellipse(ctx, 0, 0, 13, 24, '#ced4da', 0.95); fill_ellipse(ctx, 0, -32, 10, 12, '#ced4da', 0.95)
        s = 0.5 + 0.5 * math.sin(t * 6 + k * 1.7)
        star(ctx, 6, -8, 7 * s + 3, 2.5, 4, 0.0, '#ffffff')
        ctx.restore()


def ketchup_bottle(ctx, x, y, label=False, rot=1.35):
    sc = 0.25 * ppm(y) / 100.0
    ctx.save(); ctx.translate(x, y); ctx.scale(sc, sc); ctx.rotate(rot)
    fill_rrect(ctx, -18, -70, 36, 70, 10, KETCHUP); rect(ctx, -8, -92, 16, 24, KETCHUP); rect(ctx, -9, -100, 18, 10, '#f8f9fa')
    if label:
        rect(ctx, -18, -52, 36, 24, '#f8f9fa'); text(ctx, 'K', 0, -40, 18, KETCHUP)
    ctx.restore()
    fill_ellipse(ctx, x + 70 * sc, y + 6 * sc, 40 * sc, 10 * sc, KETCHUP, 0.9)


def platinum_down(ctx, t, x=740, y=1722, h=None):
    h = h or persp_h(y)
    """Mr. Platinum 'dead' on the floor - red pool (it's ketchup), no wound shown; tipped bottle nearby."""
    _laid(ctx, PLATINUM_P, PLATINUM_O, x, y, h, t, ex='pain', spot='chest')
    ketchup_bottle(ctx, x + 60, y - 6)


def chalk_outline(ctx, x=740, y=1722, h=None):
    h = h or persp_h(y)
    ctx.save(); ctx.set_line_width(7); col(ctx, '#ffffff')
    ctx.move_to(x, y - 30); ctx.line_to(x - h * 0.45, y - 40); ctx.line_to(x - h * 0.75, y - 75)
    ctx.arc(x - h * 0.86, y - 30, 48, -PI / 2, PI * 1.5); ctx.move_to(x - h * 0.75, y + 10)
    ctx.line_to(x - h * 0.45, y + 30); ctx.line_to(x, y + 25); ctx.stroke(); ctx.restore()
    fill_ellipse(ctx, x - h * 0.45, y + 8, h * 0.12, h * 0.03, KETCHUP, 0.7)


def auto_social(groups, mood=None):
    mood = mood or {}
    who = [l['who'] for l in LINES]
    lis, adr = {}, {}
    for G in groups:
        ls = G['lines']
        for i in ls:
            s = who[i]
            prev = [who[j] for j in ls if j < i and who[j] != s]
            nxt = [who[j] for j in ls if j > i and who[j] != s]
            tgt = prev[-1] if prev else (nxt[0] if nxt else None)
            others = [c for c in G['cast'] if c != s]
            adr[i] = tgt if tgt in G['cast'] else (others[0] if others else None)
            m = mood.get(i, G.get('ex', 'serious'))
            lis[i] = {c: (m.get(c, 'serious') if isinstance(m, dict) else m) for c in G['cast'] if c != s}
    return lis, adr


def flash_end(ctx, t, tg, li, pos):
    t0 = LINES[-1]['start'] + 1.6
    if tg > t0:
        rect(ctx, 0, 0, W, H, '#ffffff', 0.85 * max(0.0, 1 - (tg - t0) * 2.5))


def with_odb(d, x, y=1450):
    """ODB is a regular: he is on screen in every scene (non-speaking where the voices are already recorded)."""
    d = dict(d); d['cast'] = list(d['cast']) + ['ODB']; d['lay'] = list(d['lay']) + [(x, y, persp_h(y))]
    return d

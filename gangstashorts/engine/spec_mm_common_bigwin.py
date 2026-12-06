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


def mansion(ctx, t):
    """Hollywood Hills mansion party at night: chandelier, big window with city lights, marble floor."""
    vgrad(ctx, 0, 0, W, 1330, [(0, '#3c1f3f'), (1, '#5e3a5e')])
    for x in (60, 1000):                                              # columns
        rect(ctx, x, 120, 40, 1210, '#e9d8a6'); rect(ctx, x - 12, 120, 64, 28, '#d4b483'); rect(ctx, x - 12, 1300, 64, 30, '#d4b483')
    fill_rrect(ctx, 210, 230, 660, 700, 20, '#0b132b')                  # window: night city
    rnd = random.Random(7)
    for k in range(70):
        fill_ellipse(ctx, rnd.uniform(220, 860), rnd.uniform(560, 900), 3, 3, rnd.choice(('#ffd166', '#f8f9fa', '#f72585')), 0.85)
    for k in range(25):
        fill_ellipse(ctx, rnd.uniform(220, 860), rnd.uniform(240, 520), 1.5, 1.5, '#ffffff', 0.6)
    _window_storm(ctx, t, 210, 230, 660, 700)                         # weather: rain + lightning in the big window
    rect(ctx, 535, 230, 10, 700, '#d4b483'); rect(ctx, 210, 575, 660, 10, '#d4b483')
    ctx.set_line_width(10); col(ctx, '#d4b483'); rrect(ctx, 210, 230, 660, 700, 20); ctx.stroke()
    line(ctx, 540, 0, 540, 80, 4, '#d4b483')                            # chandelier
    for k in range(9):
        a = k / 8
        x = 400 + 280 * a; y = 120 + 30 * math.sin(math.pi * a)
        line(ctx, 540, 80, x, y, 2, '#d4b483', 0.8)
        g = 0.6 + 0.4 * math.sin(t * 3 + k)
        fill_ellipse(ctx, x, y + 18, 16, 22, '#fff3b0', 0.35 * g); fill_ellipse(ctx, x, y + 14, 6, 12, '#fffbe6')
    fill_rrect(ctx, 300, 960, 480, 70, 12, '#111')                     # party banner
    text(ctx, 'PLATINUM RECORDS  - 25 YEARS -', 540, 995, 30, '#ffd166')
    for r in range(8):                                                 # marble checker floor in perspective
        y0 = 1330 + r * 75; y1 = y0 + 75
        for c in range(-6, 16):
            def px(cx, yy):
                return 540 + (cx * 120 - 540) * (0.6 + 0.4 * (yy - 1330) / 590)
            colr = '#f1f3f5' if (r + c) % 2 == 0 else '#adb5bd'
            poly(ctx, [(px(c, y0), y0), (px(c + 1, y0), y0), (px(c + 1, y1), y1), (px(c, y1), y1)], colr)
    rect(ctx, 0, 1330, W, 8, '#d4b483')


def study(ctx, t):
    """Interrogation in the mansion study: bookshelves, desk lamp, SUSPECTS corkboard with red string."""
    vgrad(ctx, 0, 0, W, 1330, [(0, '#2b1a10'), (1, '#4a2e1c')])
    for sx in (40, 760):                                               # bookshelves
        rect(ctx, sx, 160, 280, 1170, '#5c3a21')
        rnd = random.Random(sx)
        for sh in range(6):
            y = 200 + sh * 185
            rect(ctx, sx, y + 150, 280, 14, '#3e2614')
            x = sx + 14
            while x < sx + 260:
                w = rnd.uniform(16, 30); hh = rnd.uniform(100, 145)
                rect(ctx, x, y + 150 - hh, w, hh, rnd.choice(('#9b2226', '#005f73', '#ee9b00', '#3a5a40', '#6d597a')))
                x += w + 3
    fill_rrect(ctx, 360, 260, 360, 300, 10, '#c9a227')                  # corkboard
    rect(ctx, 372, 272, 336, 276, '#b08968')
    text(ctx, 'SUSPECTS', 540, 300, 30, '#111')
    pins = [(420, 380), (540, 360), (660, 380), (450, 490), (630, 490)]
    for k, (x, y) in enumerate(pins):
        rect(ctx, x - 34, y - 30, 68, 70, '#f8f9fa'); rect(ctx, x - 28, y - 24, 56, 46, '#adb5bd')
        fill_ellipse(ctx, x, y - 30, 6, 6, '#d00000')
    for a, b in ((0, 1), (1, 2), (0, 3), (2, 4), (3, 4), (1, 4)):
        line(ctx, pins[a][0], pins[a][1] - 30, pins[b][0], pins[b][1] - 30, 3, '#d00000', 0.9)
    text(ctx, '?', 540, 470, 64, '#d00000')
    g = 0.85 + 0.15 * math.sin(t * 2)                                    # desk + lamp glow
    fill_ellipse(ctx, 540, 1200, 420, 200, '#ffe8a3', 0.12 * g)
    rect(ctx, 0, 1330, W, H - 1330, '#3b2a20')
    for k in range(10):
        line(ctx, 0, 1330 + k * 62, W, 1330 + k * 62, 2, '#000', 0.25)


def pool(ctx, t):
    """Night pool behind the mansion: palms, lit pool house on the right."""
    vgrad(ctx, 0, 0, W, 1250, [(0, '#03045e'), (0.7, '#0f2a5c'), (1, '#3a2a5c')])
    rnd = random.Random(2)
    for k in range(60):
        fill_ellipse(ctx, rnd.uniform(0, W), rnd.uniform(0, 700), 1.6, 1.6, '#ffffff', 0.6)
    for k, (cx, cy, r) in enumerate(((180, 230, 150), (420, 160, 190), (760, 210, 170), (980, 140, 150))):   # storm clouds
        fill_ellipse(ctx, cx + 20 * math.sin(t * 0.2 + k), cy, r, r * 0.45, '#1b1f3b', 0.95)
    f = _flash_amt(NOW['tg'])
    if f > 0:
        rect(ctx, 0, 0, W, 1250, '#c9d6ff', 0.45 * f)
        if f > 0.9:
            rr = random.Random(int(NOW['tg'] // 7)); x, y = rr.uniform(450, 900), 200
            while y < 700:
                nx, ny = x + rr.uniform(-50, 50), y + rr.uniform(50, 100); line(ctx, x, y, nx, ny, 4, '#ffffff'); x, y = nx, ny
    _palm(ctx, 90, 1250, 620, t); _palm(ctx, 330, 1250, 480, t, 1.3)
    rect(ctx, 640, 760, 400, 490, '#e9d8a6')                            # pool house
    poly(ctx, [(610, 770), (840, 610), (1070, 770)], '#9c6644')
    fill_rrect(ctx, 690, 860, 120, 110, 6, '#ffd166', 0.95)
    rect(ctx, 870, 940, 110, 310, '#6f4518'); fill_ellipse(ctx, 960, 1100, 7, 7, '#ffd166')
    text(ctx, 'POOL HOUSE', 840, 820, 26, '#6f4518')
    rect(ctx, 0, 1250, W, H - 1250, '#ced4da')                          # deck
    for k in range(8):
        line(ctx, 0, 1250 + k * 85, W, 1250 + k * 85, 2, '#868e96', 0.6)
    poly(ctx, [(60, 1300), (560, 1300), (600, 1420), (20, 1420)], '#00b4d8')   # pool
    for k in range(6):
        y = 1320 + k * 17
        line(ctx, 60 + 8 * math.sin(t * 2 + k), y, 540 + 8 * math.sin(t * 2 + k), y, 2, '#caf0f8', 0.5)


def _window_storm(ctx, t, x, y, w, h):
    f = _flash_amt(NOW['tg'])
    ctx.save(); rrect(ctx, x, y, w, h, 20); ctx.clip()
    if f > 0:
        rect(ctx, x, y, w, h, '#dbe7ff', 0.7 * f)
        if f > 0.9:
            rr = random.Random(int(NOW['tg'] // 7)); px, py = x + rr.uniform(0.3, 0.8) * w, y
            while py < y + h * 0.7:
                nx, ny = px + rr.uniform(-40, 40), py + rr.uniform(40, 80); line(ctx, px, py, nx, ny, 4, '#ffffff'); px, py = nx, ny
    rain_fx(ctx, t, NOW['tg'], x, y, x + w, y + h, n=120, a=0.6, slant=0.12)
    ctx.restore()


BG.update(mansion=mansion, study=study, pool=pool)


def glitter_steps(ctx, t, pts):
    """Sparkly silver footprints along pts [(x, y), ...]."""
    for k, (x, y) in enumerate(pts):
        ctx.save(); ctx.translate(x, y); ctx.rotate(-0.3 if k % 2 else 0.3)
        fill_ellipse(ctx, 0, 0, 13, 24, '#ced4da', 0.95); fill_ellipse(ctx, 0, -32, 10, 12, '#ced4da', 0.95)
        s = 0.5 + 0.5 * math.sin(t * 6 + k * 1.7)
        star(ctx, 6, -8, 7 * s + 3, 2.5, 4, 0.0, '#ffffff')
        ctx.restore()


def ketchup_bottle(ctx, x, y, label=False, rot=1.35):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    fill_rrect(ctx, -18, -70, 36, 70, 10, KETCHUP); rect(ctx, -8, -92, 16, 24, KETCHUP); rect(ctx, -9, -100, 18, 10, '#f8f9fa')
    if label:
        rect(ctx, -18, -52, 36, 24, '#f8f9fa'); text(ctx, 'K', 0, -40, 18, KETCHUP)
    ctx.restore()
    fill_ellipse(ctx, x + 70, y + 6, 40, 10, KETCHUP, 0.9)


def platinum_down(ctx, t, x=700, y=1722, h=300):
    """Mr. Platinum 'dead' on the floor - red pool (it's ketchup), no wound shown; tipped bottle nearby."""
    _laid(ctx, PLATINUM_P, PLATINUM_O, x, y, h, t, ex='pain', spot='chest')
    ketchup_bottle(ctx, x + 70, y - 10)


def chalk_outline(ctx, x=700, y=1722, h=300):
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

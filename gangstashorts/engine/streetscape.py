"""Street backgrounds in the user's reference style (2026-12-03): flat cartoon illustration, clean dark outlines,
muted real-world colours, detailed brick/brownstone facades with cornices, fire escapes, AC units, storefronts with
readable signs, awnings, gates, sidewalk props and parked cars.

RULE: buildings never overlap the street. Facades stand on their own lots with the baseline at the BACK of the
sidewalk (BY); the sidewalk runs BY..CURB; the road is in front of the curb.
Wide-aware: everything fills engine.VIEW (scene-space x range); vertical default (0, 1080).
Scenes: block_row(), corner_store(), projects(), houses_row().
"""
import math, random
import engine as E
from engine import fill_rrect, fill_ellipse, poly, line, col, text, radial_glow

INK = '#2a2226'
LW = 3.0
BY, CURB, ROAD = 1180, 1690, 1706
FH, SH = 120, 230

STORES = [('BEER & SODA', '#f4d35e', '#b5121b'), ('CHECKS CASHED', '#f4d35e', '#1b1b1b'), ('GROCERY', '#ffd23f', '#9b2226'),
          ('PIZZA', '#fefae0', '#9b2226'), ('RECORDS', '#1d3557', '#ffd166'), ('LAUNDROMAT', '#8ecae6', '#023047'),
          ('LIQUORS', '#fefae0', '#1b1b1b'), ('BARBER', '#fefae0', '#b5121b'), ('DISCOUNT CENTER', '#f4d35e', '#1b1b1b'),
          ('CANDY · CIGARS', '#e9c46a', '#264653'), ('SANDWICH · COFFEE', '#ffd23f', '#9b2226'), ('SHOES', '#264653', '#f1faee')]
WALLS = ['#9b4a3c', '#8a5a44', '#b08b62', '#8d8a83', '#a0522d', '#7f5539', '#c2a07a', '#6f4e37']


def view():
    return getattr(E, 'VIEW', (0.0, 1080.0))


def box(ctx, x, y, w, h, c, lw=LW, a=1.0):
    ctx.new_path(); ctx.rectangle(x, y, w, h); col(ctx, c, a); ctx.fill_preserve()
    ctx.set_line_width(lw); col(ctx, INK); ctx.stroke()


def opoly(ctx, pts, c, lw=LW):
    ctx.new_path(); poly(ctx, pts, None); col(ctx, c); ctx.fill_preserve(); ctx.set_line_width(lw); col(ctx, INK); ctx.stroke()


def shade(c, k):
    r, g, b = E.hx(c)
    f = lambda v: max(0, min(255, int(v * 255 * k)))
    return '#%02x%02x%02x' % (f(r), f(g), f(b))


# ------------------------------------------------------------------ sky / distance
def sky(ctx, kind='day', y1=BY):
    x0, x1 = view()
    stops = {'day': [(0, '#8fb5d6'), (1, '#c9dbe6')], 'overcast': [(0, '#9aa6ae'), (1, '#c4c8c4')],
             'sunset': [(0, '#5b6c8f'), (0.55, '#e9a26b'), (1, '#f2c48d')], 'night': [(0, '#0f1626'), (1, '#27324a')],
             'dusk': [(0, '#3d4a6b'), (1, '#b98b73')]}[kind]
    E.vgrad(ctx, x0 - 10, 0, x1 - x0 + 20, y1, stops)
    if kind == 'night':
        rnd = random.Random(5)
        for _ in range(int((x1 - x0) / 25)):
            fill_ellipse(ctx, rnd.uniform(x0, x1), rnd.uniform(40, 600), 1.6, 1.6, '#ffffff', 0.6)


def skyline(ctx, kind='day', seed=3, y=BY - 60):
    x0, x1 = view()
    rnd = random.Random(seed)
    c = {'night': '#1c2436', 'sunset': '#9a7f86', 'dusk': '#6b6577'}.get(kind, '#a7aeb3')
    x = x0 - 40
    while x < x1 + 40:
        w = rnd.uniform(90, 200); h = rnd.uniform(380, 720)
        E.rect(ctx, x, y - h, w, h + 60, c)
        if kind == 'night':
            for k in range(int(h / 40)):
                for j in range(int(w / 30)):
                    if rnd.random() < 0.25:
                        E.rect(ctx, x + 8 + j * 30, y - h + 14 + k * 40, 10, 14, '#ffd166', 0.6)
        x += w + rnd.uniform(-10, 20)


# ------------------------------------------------------------------ building parts
def window(ctx, x, y, w, h, night, lit, ac=False):
    box(ctx, x - 5, y - 5, w + 10, h + 10, '#e9e2d0', 2.5)                       # frame
    if night:
        g = '#ffd166' if lit else '#2b3550'
        box(ctx, x, y, w, h, g, 2)
    else:
        E.vgrad(ctx, x, y, w, h, [(0, '#a9bfd0'), (1, '#6d8299')])
        ctx.rectangle(x, y, w, h); ctx.set_line_width(2); col(ctx, INK); ctx.stroke()
        poly(ctx, [(x + 4, y + h * 0.7), (x + w * 0.6, y + 4), (x + w * 0.75, y + 4), (x + 4, y + h * 0.88)], '#ffffff', 0.18)
    line(ctx, x, y + h * 0.5, x + w, y + h * 0.5, 2.5, INK)                        # sash
    box(ctx, x - 8, y + h + 4, w + 16, 7, '#d6cfc0', 2)                            # sill
    box(ctx, x - 6, y - 14, w + 12, 9, '#cbbfa8', 2)                               # lintel
    if ac:
        box(ctx, x + 6, y + h * 0.52, w - 12, h * 0.3, '#c9cdd1', 2)
        for k in range(4):
            line(ctx, x + 10, y + h * 0.56 + k * 5, x + w - 10, y + h * 0.56 + k * 5, 1.2, INK, 0.6)


def fire_escape(ctx, x, w, ytop, floors):
    for f in range(floors):
        yb = BY - SH - f * FH - 6
        box(ctx, x, yb - 6, w, 8, '#2f2f33', 2)                                     # platform
        line(ctx, x, yb - 34, x + w, yb - 34, 3, '#2f2f33')                         # rail
        for k in range(int(w / 14) + 1):
            line(ctx, x + k * 14, yb - 34, x + k * 14, yb - 6, 1.6, '#2f2f33')
        if f < floors - 1:                                                           # zig-zag ladder to next floor
            a, b = (x + 8, x + w - 8) if f % 2 == 0 else (x + w - 8, x + 8)
            line(ctx, a, yb - 8, b, yb - FH - 8, 5, '#2f2f33')
            for k in range(1, 7):
                px = a + (b - a) * k / 7; py = yb - 8 - FH * k / 7
                line(ctx, px - 7, py, px + 7, py, 2, '#2f2f33')


def water_tower(ctx, x, y, s=1.0):
    for dx in (-24, 24):
        line(ctx, x + dx * s, y, x + dx * 0.8 * s, y - 40 * s, 4, '#3a2f2a')
    box(ctx, x - 34 * s, y - 110 * s, 68 * s, 72 * s, '#8b6b4a', 2.5)
    for k in range(4):
        line(ctx, x - 34 * s, y - 100 * s + k * 18 * s, x + 34 * s, y - 100 * s + k * 18 * s, 1.5, INK, 0.5)
    opoly(ctx, [(x - 40 * s, y - 110 * s), (x, y - 140 * s), (x + 40 * s, y - 110 * s)], '#5c4a3a', 2.5)


def awning(ctx, x, y, w, c1, c2):
    n = max(4, int(w / 34))
    for k in range(n):
        poly(ctx, [(x + k * w / n, y), (x + (k + 1) * w / n, y), (x + (k + 1) * w / n - 6, y + 44), (x + k * w / n - 6, y + 44)],
             c1 if k % 2 == 0 else c2)
    ctx.new_path(); ctx.move_to(x - 6, y + 44)
    for k in range(n):
        ctx.arc_negative(x + (k + 0.5) * w / n - 6, y + 44, w / n / 2, math.pi, 0)
    col(ctx, c1); ctx.fill()
    ctx.rectangle(x - 6, y, w + 6, 44); ctx.set_line_width(2.5); col(ctx, INK); ctx.stroke()


def store_window(ctx, x, y, w, h, rnd, night):
    box(ctx, x, y, w, h, '#ffe9a8' if night else '#3b4652', 3)
    for r in range(3):
        sy = y + 22 + r * (h - 30) / 3
        line(ctx, x + 4, sy + 30, x + w - 4, sy + 30, 2, '#6b5b4b')
        k = x + 8
        while k < x + w - 20:
            iw = rnd.uniform(10, 22); ih = rnd.uniform(14, 28)
            box(ctx, k, sy + 30 - ih, iw, ih, rnd.choice(['#e63946', '#f4a261', '#2a9d8f', '#e9c46a', '#f1faee', '#457b9d']), 1.2)
            k += iw + 4
    poly(ctx, [(x + 6, y + h - 6), (x + w * 0.4, y + 6), (x + w * 0.55, y + 6), (x + 14, y + h - 6)], '#ffffff', 0.12)


def storefront(ctx, x, w, store, rnd, night, gate=False, awn=None):
    name, bg, fg = store
    y0 = BY - SH
    box(ctx, x + 4, y0, w - 8, 64, bg)                                               # sign board
    ctx.save(); ctx.rectangle(x + 8, y0, w - 16, 64); ctx.clip()
    text(ctx, name, x + w / 2, y0 + 32, E.fit_size(ctx, name, w - 40, 40), fg)
    ctx.restore()
    if awn:
        awning(ctx, x + 14, y0 + 64, w - 28, awn[0], awn[1])
    yb = y0 + 64 + (46 if awn else 8)
    box(ctx, x + 4, yb, w - 8, BY - yb, '#3a2f2a', 3)                                 # shop frame
    dw = 58
    door_left = rnd.random() < 0.5
    dx = x + 14 if door_left else x + w - 14 - dw
    if gate:
        box(ctx, x + 10, yb + 6, w - 20, BY - yb - 6, '#8d9196', 2.5)
        for k in range(int((BY - yb) / 9)):
            line(ctx, x + 12, yb + 10 + k * 9, x + w - 12, yb + 10 + k * 9, 1.4, INK, 0.45)
        return
    sx0 = x + 14 + (dw + 10 if door_left else 0)
    store_window(ctx, sx0, yb + 10, w - 28 - dw - 10, BY - yb - 30, rnd, night)
    box(ctx, dx, yb + 10, dw, BY - yb - 10, '#4a3b30', 3)
    box(ctx, dx + 8, yb + 20, dw - 16, (BY - yb) * 0.45, '#ffe9a8' if night else '#5c6b78', 2)
    fill_ellipse(ctx, dx + dw - 12, yb + (BY - yb) * 0.62, 4, 4, '#e9c46a')
    if rnd.random() < 0.5:                                                          # OPEN / ATM card
        tag = rnd.choice(['OPEN', 'ATM', 'LOTTO'])
        box(ctx, sx0 + 10, yb + 18, 64, 26, '#f1faee' if tag != 'OPEN' else '#111', 2)
        text(ctx, tag, sx0 + 42, yb + 31, 16, '#e63946' if tag != 'OPEN' else '#ff4d6d')


def facade(ctx, x, w, floors, wall, store, rnd, night=False, fe=False, tower=False, burning=False, t=0.0, awn=None, gate=False):
    top = BY - SH - floors * FH
    box(ctx, x, top, w, BY - top, wall, 3)
    for k in range(int((BY - top) / 16)):                                            # brick coursing (structure)
        line(ctx, x + 3, top + 8 + k * 16, x + w - 3, top + 8 + k * 16, 1, '#000000', 0.06)
    box(ctx, x - 8, top - 22, w + 16, 24, shade(wall, 0.72), 3)                       # cornice
    for k in range(int(w / 22)):
        E.rect(ctx, x + 6 + k * 22, top + 4, 10, 8, shade(wall, 0.6))
    cols = max(2, int((w - 30) / 98))
    cw = (w - 30) / cols
    fe_cols = {cols // 2} if fe else set()
    for f in range(floors):
        yw = top + 34 + f * FH
        for c_ in range(cols):
            wx = x + 15 + c_ * cw + (cw - 56) / 2
            window(ctx, wx, yw, 56, 76, night, rnd.random() < 0.55, ac=(not night and rnd.random() < 0.12))
            if burning and f >= floors - 2 and c_ % 2 == 0:
                radial_glow(ctx, wx + 28, yw + 38, 60, '#ff7b00', 0.55 + 0.2 * math.sin(t * 8 + c_))
                E.rect(ctx, wx, yw, 56, 76, '#ff9e00', 0.55)
    for c_ in fe_cols:
        fx = x + 15 + c_ * cw + (cw - 96) / 2
        fire_escape(ctx, fx, 96, top, floors)
    storefront(ctx, x, w, store, rnd, night, gate=gate, awn=awn)
    if tower:
        water_tower(ctx, x + w * 0.7, top - 22, 0.9)
    if burning:
        flames(ctx, x + w * 0.15, top - 20, w * 0.7, t)
    return top


def flames(ctx, x, y, w, t, s=1.0):
    for k in range(6):
        ph = (t * 0.3 + k * 0.17) % 1.0
        fill_ellipse(ctx, x + w / 2 + 40 * math.sin(t * 0.7 + k) * s, y - 80 * s - ph * 320 * s, (50 + ph * 90) * s, (36 + ph * 60) * s,
                     '#3d3a3a', 0.75 * (1 - ph))
    n = max(3, int(w / 30))
    for layer, (c, k_) in enumerate((('#e85d04', 1.0), ('#f48c06', 0.75), ('#ffd166', 0.45))):
        for f in range(n):
            fx = x + (f + 0.5) * w / n
            fh = (90 + 50 * abs(math.sin(t * 6 + f * 1.7 + layer))) * k_ * s
            fw = w / n * 0.8 * (1.15 - layer * 0.2)
            ctx.new_path(); ctx.move_to(fx - fw, y)
            ctx.curve_to(fx - fw, y - fh * 0.5, fx - fw * 0.2, y - fh * 0.7, fx + 6 * math.sin(t * 9 + f), y - fh)
            ctx.curve_to(fx + fw * 0.2, y - fh * 0.7, fx + fw, y - fh * 0.5, fx + fw, y)
            ctx.close_path(); col(ctx, c, 0.95); ctx.fill_preserve()
            if layer == 0:
                ctx.set_line_width(2); col(ctx, INK, 0.6); ctx.stroke()
            ctx.new_path()


# ------------------------------------------------------------------ sidewalk + street props
def sidewalk(ctx, night=False, snow=False, by=BY):
    x0, x1 = view()
    BY_ = by
    c = '#e8e8e8' if snow else ('#5b5a58' if night else '#bdb8ae')
    E.vgrad(ctx, x0 - 10, BY_, x1 - x0 + 20, CURB - BY_, [(0, shade(c, 0.92)), (1, c)])
    for k in range(int((x1 - x0) / 160) + 2):                                     # expansion joints
        xx = x0 - 80 + k * 160
        line(ctx, xx, BY_, xx - 40, CURB, 2, INK, 0.25)
    line(ctx, x0, BY_, x1, BY_, LW, INK)
    E.rect(ctx, x0 - 10, CURB, x1 - x0 + 20, ROAD - CURB, '#8f8a80')
    line(ctx, x0, CURB, x1, CURB, LW, INK)
    E.rect(ctx, x0 - 10, ROAD, x1 - x0 + 20, 1920 - ROAD + 40, '#3b3d42' if night else '#55524d')
    line(ctx, x0, ROAD, x1, ROAD, LW, INK)
    for k in range(int((x1 - x0) / 220) + 2):
        E.rect(ctx, x0 + k * 220, 1880, 110, 10, '#e9c46a', 0.85)


def hydrant(ctx, x, s=1.0):
    y = CURB - 30
    opoly(ctx, [(x - 16 * s, y), (x - 14 * s, y - 70 * s), (x + 14 * s, y - 70 * s), (x + 16 * s, y)], '#e9b949')
    fill_ellipse(ctx, x, y - 72 * s, 16 * s, 12 * s, '#e9b949'); box(ctx, x - 24 * s, y - 50 * s, 48 * s, 12 * s, '#d4a017', 2)
    box(ctx, x - 20 * s, y - 4, 40 * s, 8, '#b08b20', 2)


def trash_can(ctx, x):
    y = CURB - 24
    opoly(ctx, [(x - 30, y), (x - 34, y - 96), (x + 34, y - 96), (x + 30, y)], '#4b5563')
    for k in range(5):
        line(ctx, x - 24 + k * 12, y - 90, x - 22 + k * 11, y - 6, 1.5, INK, 0.5)
    fill_ellipse(ctx, x, y - 100, 38, 10, '#2f3640')


def lamp(ctx, x, on=False):
    y = CURB - 16
    line(ctx, x, y, x, y - 620, 12, INK); line(ctx, x, y, x, y - 620, 7, '#3d4148')
    ctx.new_path(); ctx.move_to(x, y - 620); ctx.curve_to(x, y - 680, x + 90, y - 680, x + 110, y - 640)
    ctx.set_line_width(9); col(ctx, '#3d4148'); ctx.stroke()
    opoly(ctx, [(x + 88, y - 642), (x + 132, y - 642), (x + 122, y - 626), (x + 98, y - 626)], '#3d4148', 2.5)
    if on:
        radial_glow(ctx, x + 110, y - 620, 160, '#ffe8a3', 0.5)


def street_sign(ctx, x, names=('E 163 ST', 'TRINITY AVE')):
    y = CURB - 16
    line(ctx, x, y, x, y - 470, 10, INK); line(ctx, x, y, x, y - 470, 6, '#5b6168')
    for k, nm in enumerate(names[:2]):
        yy = y - 450 + k * 52
        box(ctx, x - 6 - (k * 150), yy, 190, 42, '#1f6f43', 2.5)
        text(ctx, nm, x - 6 - (k * 150) + 95, yy + 21, E.fit_size(ctx, nm, 170, 26), '#ffffff')


def oneway(ctx, x):
    y = CURB - 16
    line(ctx, x, y, x, y - 430, 10, INK); line(ctx, x, y, x, y - 430, 6, '#5b6168')
    box(ctx, x - 90, y - 430, 180, 52, '#111111', 2.5)
    box(ctx, x - 80, y - 420, 160, 32, '#ffffff', 1.5)
    text(ctx, 'ONE WAY', x - 10, y - 404, 22, '#111111')
    poly(ctx, [(x + 44, y - 414), (x + 66, y - 404), (x + 44, y - 394)], '#111111')


def car(ctx, x, color='#6c757d', taxi=False, flip=False, era='70s', y=1835, s=1.0):
    """Side-view car (front faces right unless flip). Local length 392 = 4.5 m; y = tyre base line."""
    ctx.save(); ctx.translate(x, y - 34 * s); ctx.scale(s, s)
    if flip:
        ctx.scale(-1, 1)
    c = '#f2b705' if taxi else color
    fill_ellipse(ctx, 0, 34, 200, 14, '#000000', 0.25)
    opoly(ctx, [(-190, 20), (-196, -20), (-170, -40), (-100, -46), (-60, -92), (60, -92), (110, -48), (180, -40), (196, -10), (192, 20)], c)
    opoly(ctx, [(-50, -84), (-6, -84), (-6, -48), (-88, -48)], '#8fa7b8', 2.5)
    opoly(ctx, [(6, -84), (54, -84), (96, -48), (6, -48)], '#8fa7b8', 2.5)
    line(ctx, -186, -4, 190, -4, 2, INK, 0.5)
    box(ctx, -196, 4, 30, 12, '#adb5bd', 2); box(ctx, 168, 4, 30, 12, '#adb5bd', 2)
    fill_ellipse(ctx, 186, -24, 9, 7, '#fff3b0')
    if taxi:
        box(ctx, -20, -112, 44, 20, '#fff3b0', 2); text(ctx, 'TAXI', 2, -102, 14, '#111')
        box(ctx, -70, -32, 140, 22, '#111111', 1.5); text(ctx, 'NYC CAB', 0, -21, 14, '#f2b705')
    for wx in (-120, 120):
        fill_ellipse(ctx, wx, 20, 34, 34, '#1b1b1b'); fill_ellipse(ctx, wx, 20, 16, 16, '#c0c4c8')
        ctx.new_path(); ctx.arc(wx, 20, 34, 0, 2 * math.pi); ctx.set_line_width(LW); col(ctx, INK); ctx.stroke()
    ctx.restore()


def scaled(ctx, x, k, fn, *a, **kw):
    """Draw a sidewalk prop scaled by k around its base point (x, CURB)."""
    ctx.save(); ctx.translate(x, CURB); ctx.scale(k, k); ctx.translate(-x, -CURB); fn(ctx, x, *a, **kw); ctx.restore()


# ---- real-world scale (2026-12-03): an adult drawn h=520 at ground y=1640 is 1.75 m tall.
# Perspective: pixels-per-metre fall off linearly toward the horizon (y=980).
HZ, GY, PPM0 = 980, 1640, 520 / 1.75


def ppm(y):
    """pixels per metre for something standing on the ground at screen y."""
    return PPM0 * (y - HZ) / (GY - HZ)


def m2px(m, y=GY):
    return m * ppm(y)


# buildings stand ACROSS the street: base y=1120; one facade floor (FH local units) = 3 m there
BYN = 1120
K = 3.0 * ppm(BYN) / FH
FAR_CURB, NEAR_CURB, NEAR_WALK = 1168, 1540, 1556
PROP_Y = 1600                       # base line for props on the near sidewalk (same depth as the characters)
CAR_Y = FAR_CURB + 22               # tyres of cars parked at the far curb


def prop(ctx, x, m, local_h, fn, *a, y=PROP_Y, **kw):
    """Draw a sidewalk prop (designed with its base at CURB) at true size m metres, standing at screen y."""
    k = m2px(m, y) / local_h
    ctx.save(); ctx.translate(x, y); ctx.scale(k, k); ctx.translate(-x, CURB); fn(ctx, x, *a, **kw); ctx.restore()


def street_front(ctx, night=False, snow=False, top=BYN):
    """Far sidewalk -> road with lane marks -> near curb -> near sidewalk (where people stand)."""
    x0, x1 = view()
    walk = '#e8e8e8' if snow else ('#5b5a58' if night else '#bdb8ae')
    road = '#3b3d42' if night else '#55524d'
    E.rect(ctx, x0 - 10, top, x1 - x0 + 20, FAR_CURB - top, shade(walk, 0.95))
    line(ctx, x0, top, x1, top, LW, INK)
    E.rect(ctx, x0 - 10, FAR_CURB - 6, x1 - x0 + 20, 6, '#8f8a80'); line(ctx, x0, FAR_CURB, x1, FAR_CURB, LW, INK)
    E.vgrad(ctx, x0 - 10, FAR_CURB, x1 - x0 + 20, NEAR_CURB - FAR_CURB, [(0, shade(road, 1.08)), (1, road)])
    ym = (FAR_CURB + NEAR_CURB) / 2 - 20                          # centre line (dashes widen toward camera)
    dl = m2px(3.0, ym); gap = m2px(4.5, ym)
    xx = x0 - (x0 % (dl + gap))
    while xx < x1:
        E.rect(ctx, xx, ym - 4, dl, 9, '#e9c46a', 0.9); xx += dl + gap
    E.rect(ctx, x0 - 10, NEAR_CURB, x1 - x0 + 20, NEAR_WALK - NEAR_CURB, '#8f8a80')
    line(ctx, x0, NEAR_CURB, x1, NEAR_CURB, LW, INK)
    E.vgrad(ctx, x0 - 10, NEAR_WALK, x1 - x0 + 20, 1960 - NEAR_WALK, [(0, shade(walk, 0.95)), (1, walk)])
    line(ctx, x0, NEAR_WALK, x1, NEAR_WALK, LW, INK)
    step = m2px(1.6, 1700)
    k = 0
    while x0 - 200 + k * step < x1 + 200:
        xx = x0 - 200 + k * step
        line(ctx, xx + 30, NEAR_WALK, xx - 40, 1960, 2, INK, 0.22); k += 1


def parked_cars(ctx, seed, avoid=None):
    x0, x1 = view()
    cr = random.Random(seed + 3)
    sc = m2px(4.5, CAR_Y) / 392
    cx = x0 + cr.uniform(80, 260)
    while cx < x1 + 300:
        car(ctx, cx, cr.choice(['#6c757d', '#7f4f24', '#3a5a40', '#1d3557', '#9a031e', '#c9a227']), taxi=cr.random() < 0.3,
            flip=cr.random() < 0.5, y=CAR_Y, s=sc)
        cx += m2px(4.5, CAR_Y) + m2px(cr.uniform(1.2, 4.0), CAR_Y)


def near_props(ctx, night=False, signs=('E 163 ST', 'TRINITY AVE'), left=True):
    """True-size props on the near sidewalk, kept away from the centre stage (x 230-850)."""
    x0, x1 = view()
    prop(ctx, 95, 0.8, 76, hydrant)
    prop(ctx, 1010, 1.0, 104, trash_can)
    prop(ctx, 1060, 3.2, 470, street_sign, signs)
    k = 1
    while x0 < -900 * k + 400 or x1 > 1080 + 900 * k - 400:
        if x0 < -900 * k + 400:
            [lambda: prop(ctx, -900 * k + 300, 4.6, 640, lamp, on=night), lambda: prop(ctx, -900 * k + 300, 0.8, 76, hydrant),
             lambda: prop(ctx, -900 * k + 300, 1.0, 104, trash_can)][k % 3]()
        if x1 > 1080 + 900 * k - 400:
            [lambda: prop(ctx, 1080 + 900 * k - 300, 2.8, 430, oneway), lambda: prop(ctx, 1080 + 900 * k - 300, 4.6, 640, lamp, on=night),
             lambda: prop(ctx, 1080 + 900 * k - 300, 1.0, 104, trash_can)][k % 3]()
        k += 1


# ------------------------------------------------------------------ scenes
def block_row(ctx, t, sky_kind='day', night=False, burning=(), signs=('E 163 ST', 'TRINITY AVE'), seed=1, stores=None,
              cars=True, snow=False):
    """burning: x positions (frame coords, 0-1080 = vertical frame) whose building is on fire.
    Eye-level block: a row of walk-ups with storefronts behind a wide sidewalk; road + parked cars in front."""
    x0, x1 = view()
    sky(ctx, 'night' if night else sky_kind)
    skyline(ctx, 'night' if night else sky_kind, seed=seed + 7)
    rnd = random.Random(seed)
    ctx.save(); ctx.translate(0, BYN - BY * K); ctx.scale(K, K)
    lx0, lx1 = x0 / K, x1 / K
    x = lx0 - rnd.uniform(40, 160)
    i = 0
    tops = []
    while x < lx1 + 40:
        w = rnd.uniform(300, 430)
        floors = rnd.choice([3, 4, 4, 5, 6])
        store = (stores[i % len(stores)] if stores else STORES[(seed * 5 + i * 7) % len(STORES)])
        awn = rnd.choice([None, ('#b5121b', '#f1faee'), ('#1d3557', '#f1faee'), ('#2d6a4f', '#fefae0'), None])
        tops.append(facade(ctx, x, w, floors, WALLS[(seed + i * 3) % len(WALLS)], store, rnd, night=night,
                           fe=rnd.random() < 0.6, tower=rnd.random() < 0.35, burning=any(x <= bx / K < x + w for bx in burning), t=t, awn=awn,
                           gate=night and rnd.random() < 0.5))
        x += w + rnd.choice([0, 0, 6])
        i += 1
    ctx.restore()
    street_front(ctx, night, snow)
    if cars:
        parked_cars(ctx, seed)
    near_props(ctx, night, signs)


def corner_store(ctx, t, sky_kind='day', night=False, store=('GROCERY', '#ffd23f', '#9b2226'),
                 side_store=('SANDWICH · COFFEE', '#ffd23f', '#9b2226'), seed=4, cx=640):
    """Corner building seen at an angle: two faces meet at the corner (cx); the sidewalk wraps the base;
    road in front. ONE WAY sign, bike, cone, trash can."""
    import cairo
    x0, x1 = view()
    sky(ctx, 'night' if night else sky_kind)
    skyline(ctx, 'night' if night else sky_kind, seed=seed)
    rnd = random.Random(seed)
    cy, sl, kx = 1112, 0.06, 0.86
    # ground: everything below the two base lines of the building
    L = (x1 - x0) * 2
    poly(ctx, [(cx, cy), (cx - L, cy - L * sl), (cx - L, 1940), (cx + L, 1940), (cx + L, cy - L * sl)], '#c4bfb5')
    faces = ((-1, [store, STORES[0], STORES[6]], '#a0522d'), (1, [side_store, STORES[1], STORES[7]], '#8a5a44'))
    for sgn, stores, wall in faces:
        ctx.save()
        ctx.translate(cx, cy); ctx.transform(cairo.Matrix(kx * K, (sl if sgn < 0 else -sl) * K, 0, K, 0, 0)); ctx.translate(0, -BY)
        x = 0.0
        for j, st in enumerate(stores):
            w = 520 if j == 0 else rnd.uniform(380, 460)
            fl = 4 if j == 0 else rnd.choice([3, 5])
            facade(ctx, -x - w if sgn < 0 else x, w, fl, wall if j == 0 else WALLS[(seed + j * 3 + (sgn > 0)) % len(WALLS)], st, rnd,
                   night=night, fe=(sgn > 0 and j == 0) or j == 2, tower=(sgn < 0 and j == 0), t=t,
                   awn=(None if j == 0 else ('#b5121b', '#f1faee')))
            x += w
        ctx.restore()
    top = cy - K * (SH + 4 * FH + 22)
    line(ctx, cx, top, cx, cy, 4, INK)                                  # the corner edge
    street_front(ctx, night, top=cy + 6)
    parked_cars(ctx, seed + 1)
    prop(ctx, 120, 2.8, 430, oneway)
    prop(ctx, 1000, 1.0, 104, trash_can)
    prop(ctx, 930, 0.8, 76, hydrant)
    x_ = -600
    while x_ > x0 - 200:
        prop(ctx, x_, 4.6, 640, lamp, on=night); x_ -= 1300
    x_ = 1700
    while x_ < x1 + 200:
        prop(ctx, x_, 4.6, 640, lamp, on=night); x_ += 1300


def projects(ctx, t, sky_kind='overcast', night=False, seed=2):
    """Public-housing towers (like the Forest Houses) behind a lawn and chain-link fence."""
    x0, x1 = view()
    sky(ctx, 'night' if night else sky_kind)
    rnd = random.Random(seed)
    x = x0 - 200
    while x < x1 + 200:
        w = rnd.uniform(520, 640); top = rnd.uniform(140, 300)
        box(ctx, x, top, w, BY - top, '#9b5a45', 3)
        for k in range(int((BY - top) / 14)):
            line(ctx, x + 3, top + 7 + k * 14, x + w - 3, top + 7 + k * 14, 1, '#000000', 0.06)
        for r in range(int((BY - top - 60) / 70)):
            for c_ in range(int((w - 40) / 64)):
                lit = rnd.random() < (0.5 if night else 0.0)
                wx = x + 26 + c_ * 64; wy = top + 30 + r * 70
                box(ctx, wx, wy, 40, 44, '#ffd166' if lit else ('#2b3550' if night else '#7d93a6'), 2)
                line(ctx, wx, wy + 22, wx + 40, wy + 22, 1.5, INK)
        box(ctx, x - 6, top - 14, w + 12, 16, '#6e3f31', 3)
        x += w + rnd.uniform(140, 260)
    E.vgrad(ctx, x0 - 10, BY, x1 - x0 + 20, CURB - BY, [(0, '#5f7d4a'), (1, '#7b9a5c')])     # lawn
    for k in range(int((x1 - x0) / 300) + 2):                                              # trees + bushes
        tx = x0 + 100 + k * 300
        if 220 < tx < 860:
            continue
        line(ctx, tx, BY + 60, tx, BY - 120, 12, '#5c4033')
        for dx, dy, r in ((-40, -150, 70), (40, -160, 70), (0, -210, 80)):
            fill_ellipse(ctx, tx + dx, BY + dy, r, r * 0.85, '#4f7a3a')
            ctx.new_path(); ctx.arc(tx + dx, BY + dy, r, 0, 2 * math.pi); ctx.set_line_width(2); col(ctx, INK, 0.7); ctx.stroke()
    yf = CURB - 20                                                                          # chain-link fence
    line(ctx, x0, yf - 150, x1, yf - 150, 4, '#5b6168')
    for k in range(int((x1 - x0) / 120) + 2):
        line(ctx, x0 + k * 120, yf, x0 + k * 120, yf - 156, 5, '#5b6168')
    ctx.save(); ctx.rectangle(x0, yf - 150, x1 - x0, 150); ctx.clip()
    for k in range(int((x1 - x0) / 18) + 20):
        line(ctx, x0 - 200 + k * 18, yf, x0 - 200 + k * 18 + 150, yf - 150, 1, '#6c757d', 0.6)
        line(ctx, x0 - 200 + k * 18 + 150, yf, x0 - 200 + k * 18, yf - 150, 1, '#6c757d', 0.6)
    ctx.restore()
    E.rect(ctx, x0 - 10, CURB, x1 - x0 + 20, 1920 - CURB + 20, '#55524d')
    E.rect(ctx, x0 - 10, CURB, x1 - x0 + 20, 16, '#8f8a80')
    line(ctx, x0, CURB, x1, CURB, LW, INK)
    box(ctx, -20, BY + 40, 220, 60, '#f1faee', 2.5)
    text(ctx, 'FOREST HOUSES', 90, BY + 70, 22, '#1f6f43')


def houses_row(ctx, t, sky_kind='day', burning=(0,), seed=6):
    """Frame houses with porches, lawns and a driveway (used for house-fire style scenes)."""
    x0, x1 = view()
    sky(ctx, sky_kind, y1=BYN)
    E.rect(ctx, x0 - 10, BYN - 260, x1 - x0 + 20, 260, '#7fa35c')
    for k in range(int((x1 - x0) / 70) + 2):
        fill_ellipse(ctx, x0 + k * 70, BYN - 250, 52, 40, '#5e8a45')
    rnd = random.Random(seed)
    ctx.save(); ctx.translate(0, BYN - BY * K); ctx.scale(K, K)
    x = x0 / K - 120; i = 0
    while x < x1 / K + 100:
        w = rnd.uniform(380, 460); wall = rnd.choice(['#f1ede4', '#e8c4c4', '#d8d2c4', '#c9d6df'])
        top = BY - 470
        box(ctx, x, top, w, 470, wall, 3)
        for k in range(int(470 / 18)):
            line(ctx, x + 3, top + 9 + k * 18, x + w - 3, top + 9 + k * 18, 1.2, INK, 0.12)
        opoly(ctx, [(x - 24, top), (x + w / 2, top - 190), (x + w + 24, top)], '#7a2e22')
        for c_ in range(3):
            window(ctx, x + 40 + c_ * (w - 80) / 3 + 20, top + 60, 60, 90, False, False)
        box(ctx, x + w / 2 - 34, BY - 170, 68, 170, '#7a1f1f', 3)
        for k in range(4):
            box(ctx, x + w / 2 - 70, BY - 8 + k * 14 - 50, 140, 14, '#a1665e', 2)
        if i in burning:
            flames(ctx, x + w * 0.1, top - 120, w * 0.8, t, 1.2)
        x += w + 60; i += 1
    ctx.restore()
    E.rect(ctx, x0 - 10, BYN, x1 - x0 + 20, CURB - BYN, '#6f9a4d')
    line(ctx, x0, BYN, x1, BYN, LW, INK)
    sidewalk_y = CURB - 90
    E.rect(ctx, x0 - 10, sidewalk_y, x1 - x0 + 20, 90, '#c4bfb5'); line(ctx, x0, sidewalk_y, x1, sidewalk_y, LW, INK)
    E.rect(ctx, x0 - 10, CURB, x1 - x0 + 20, 1920 - CURB + 20, '#55524d'); line(ctx, x0, CURB, x1, CURB, LW, INK)

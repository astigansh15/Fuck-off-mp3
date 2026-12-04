"""Side dressing for horizontal (16:9) renders: fills the area left and right of the 1080-wide vertical stage
with furniture/props that fit the scenario, at real-world scale (an adult = 1.75 m at y=1640).
Draws only outside x in [-10, 1090] (scene coords), so the centre stage and characters are never touched.
Call dress(ctx, t, kind) right after the scene's background (before characters/crowds)."""
import math, random
import engine as E
from engine import fill_ellipse, fill_rrect, col, line, text

INK = '#2a2226'
HZ, GY, PPM0 = 980, 1640, 520 / 1.75


def ppm(y):
    return PPM0 * (y - HZ) / (GY - HZ)


def _view():
    return getattr(E, 'VIEW', (0, 1080))


def box(ctx, x, y, w, h, c, lw=3, a=1.0, r=0):
    if r:
        fill_rrect(ctx, x, y, w, h, r, c, a); E.rrect(ctx, x, y, w, h, r)
    else:
        E.rect(ctx, x, y, w, h, c, a); ctx.rectangle(x, y, w, h)
    ctx.set_line_width(lw); col(ctx, INK, min(1, a + 0.2)); ctx.stroke()


def slots(lo, hi, rng, items):
    """Yield (x, item) across [lo, hi] using item widths (px) so the side is filled edge to edge."""
    x = lo + rng.uniform(10, 40)
    out = []
    while x < hi - 60:
        it = rng.choice(items)
        w = it[1]
        if x + w > hi + 40:
            break
        out.append((x, it[0], w))
        x += w + rng.uniform(15, 50)
    return out


def sides(view):
    x0, x1 = view
    res = []
    if x0 < -40:
        res.append((x0 - 10, -30, -1))
    if x1 > 1120:
        res.append((1110, x1 + 10, 1))
    return res


# ------------------------------------------------------------- furniture / props (base at y, true size)
def couch(ctx, x, y, w, c='#7b2d26'):
    m = ppm(y); h = 0.85 * m
    box(ctx, x, y - h, w, h * 0.55, E.shade(c, 0.85), r=18)             # back
    box(ctx, x - 18, y - h * 0.62, w + 36, h * 0.45, c, r=16)           # seat
    box(ctx, x - 30, y - h * 0.8, 50, h * 0.72, E.shade(c, 0.75), r=16); box(ctx, x + w - 20, y - h * 0.8, 50, h * 0.72, E.shade(c, 0.75), r=16)
    for k in range(3):
        box(ctx, x + 20 + k * (w - 40) / 3, y - h * 0.9, (w - 40) / 3 - 10, h * 0.35, E.shade(c, 1.1), lw=2, r=12)
    E.rect(ctx, x, y - 10, 14, 10, INK); E.rect(ctx, x + w - 14, y - 10, 14, 10, INK)


def rack(ctx, x, y, t, w):
    m = ppm(y); h = 1.8 * m
    box(ctx, x, y - h, w, h, '#1b1b1f', r=6)
    n = 9
    for k in range(n):
        yy = y - h + 18 + k * (h - 30) / n
        box(ctx, x + 12, yy, w - 24, (h - 30) / n - 8, '#2c2c34', lw=2)
        for j in range(5):
            on = (int(t * 6 + k * 3 + j) % 5) < 3
            fill_ellipse(ctx, x + 30 + j * 16, yy + 12, 4, 4, ['#3ae374', '#ff9f1a', '#18dcff'][(k + j) % 3] if on else '#333', 1)
        fill_ellipse(ctx, x + w - 40, yy + 14, 9, 9, '#bbb')


def monitor_speaker(ctx, x, y, t):
    m = ppm(y); sh = 1.0 * m; bw, bh = 0.32 * m, 0.48 * m
    line(ctx, x, y, x, y - sh, 10, INK); line(ctx, x - 50, y, x + 50, y, 10, INK)
    box(ctx, x - bw / 2, y - sh - bh, bw, bh, '#202024', r=8)
    pulse = 1 + 0.04 * abs(math.sin(t * 8))
    fill_ellipse(ctx, x, y - sh - bh * 0.32, bw * 0.3 * pulse, bw * 0.3 * pulse, '#444'); fill_ellipse(ctx, x, y - sh - bh * 0.32, bw * 0.12, bw * 0.12, '#888')
    fill_ellipse(ctx, x, y - sh - bh * 0.78, bw * 0.12, bw * 0.12, '#666')


def keyboard(ctx, x, y, w):
    m = ppm(y)
    line(ctx, x + 20, y, x + w - 20, y - 0.8 * m, 9, INK); line(ctx, x + w - 20, y, x + 20, y - 0.8 * m, 9, INK)
    box(ctx, x, y - 0.9 * m, w, 0.12 * m, '#1b1b1f', r=6)
    kw = w / 22
    for k in range(22):
        E.rect(ctx, x + 6 + k * kw, y - 0.9 * m + 0.05 * m, kw - 2, 0.06 * m, '#f1f1f1')


def plant(ctx, x, y, w):
    m = ppm(y); ph = 0.45 * m
    E.poly(ctx, [(x + w * 0.2, y), (x + w * 0.15, y - ph), (x + w * 0.85, y - ph), (x + w * 0.8, y)], '#b5651d')
    ctx.rectangle(x + w * 0.15, y - ph, w * 0.7, ph); ctx.set_line_width(3); col(ctx, INK); ctx.stroke()
    rng = random.Random(int(x))
    for k in range(9):
        a = -math.pi / 2 + (k - 4) * 0.28
        L = (0.7 + rng.random() * 0.5) * m
        ex, ey = x + w / 2 + math.cos(a) * L * 0.55, y - ph + math.sin(a) * L
        ctx.move_to(x + w / 2, y - ph); ctx.curve_to(x + w / 2, y - ph - L * 0.3, ex, ey + L * 0.3, ex, ey)
        ctx.set_line_width(16); col(ctx, INK); ctx.stroke_preserve(); ctx.set_line_width(11); col(ctx, ['#2d6a4f', '#40916c', '#52b788'][k % 3]); ctx.stroke()


def cabinet(ctx, x, y, w):
    m = ppm(y); h = 1.32 * m
    box(ctx, x, y - h, w, h, '#8d99ae', r=4)
    for k in range(4):
        yy = y - h + 10 + k * (h - 20) / 4
        box(ctx, x + 10, yy, w - 20, (h - 20) / 4 - 10, '#a7b1c2', lw=2)
        E.rect(ctx, x + w / 2 - 22, yy + 18, 44, 8, '#5c677d')


def bookshelf(ctx, x, y, w, kind='binders'):
    m = ppm(y); h = 2.0 * m
    box(ctx, x, y - h, w, h, '#6d4c41', r=4)
    rng = random.Random(int(x) + 7)
    rows = 5
    for r in range(rows):
        yy = y - h + 14 + r * (h - 24) / rows
        sh = (h - 24) / rows - 14
        E.rect(ctx, x + 10, yy + sh, w - 20, 12, '#4e342e')
        xx = x + 14
        while xx < x + w - 30:
            bw = rng.uniform(16, 34) if kind == 'books' else rng.uniform(26, 40)
            c = rng.choice(['#1d3557', '#9b2226', '#e9c46a', '#2a9d8f', '#f1faee', '#6c757d', '#264653'])
            box(ctx, xx, yy + sh * (0.12 if kind == 'binders' else rng.uniform(0.05, 0.3)), bw, sh * (0.88 if kind == 'binders' else 0.8), c, lw=1.5)
            xx += bw + 3


def window(ctx, x, y, w, h, night=False, blinds=True):
    box(ctx, x - 12, y - 12, w + 24, h + 24, '#e9ecef', r=4)
    E.vgrad(ctx, x, y, w, h, [(0, '#0b132b' if night else '#8ecae6'), (1, '#1c2541' if night else '#caf0f8')])
    rng = random.Random(int(x))
    for k in range(7):                                  # skyline through the window
        bw = w / 7; bh = rng.uniform(0.25, 0.7) * h
        E.rect(ctx, x + k * bw, y + h - bh, bw - 4, bh, '#495057' if not night else '#22223b')
        for j in range(int(bh / 26)):
            if rng.random() < 0.5:
                E.rect(ctx, x + k * bw + 8, y + h - bh + 10 + j * 26, 8, 10, '#ffd166' if night else '#dee2e6', 0.8)
    if blinds:
        for k in range(int(h / 22)):
            E.rect(ctx, x, y + k * 22, w, 8, '#f8f9fa', 0.55)
    line(ctx, x + w / 2, y, x + w / 2, y + h, 6, '#e9ecef')


def desk(ctx, x, y, w, t):
    m = ppm(y); h = 0.76 * m
    box(ctx, x, y - h, w, 26, '#8b5e3c', r=4)
    box(ctx, x + 14, y - h + 26, w * 0.32, h - 26, '#6d4c41')
    line(ctx, x + w - 24, y - h + 26, x + w - 24, y, 10, INK)
    # CRT computer
    cw = 0.45 * m
    box(ctx, x + w * 0.45, y - h - cw * 0.85, cw, cw * 0.8, '#d8d2c4', r=10)
    E.rect(ctx, x + w * 0.45 + 16, y - h - cw * 0.85 + 14, cw - 32, cw * 0.8 - 40, '#1b4332')
    for k in range(4):
        E.rect(ctx, x + w * 0.45 + 26, y - h - cw * 0.85 + 26 + k * 16, (cw - 60) * (0.5 + 0.5 * ((k * 7 + int(t * 2)) % 3) / 2), 6, '#74c69d')
    # lamp + papers
    line(ctx, x + 40, y - h, x + 70, y - h - 0.4 * m, 8, INK)
    E.poly(ctx, [(x + 45, y - h - 0.4 * m), (x + 105, y - h - 0.45 * m), (x + 95, y - h - 0.3 * m)], '#2d6a4f')
    for k in range(3):
        E.rect(ctx, x + w * 0.15 + k * 8, y - h - 10 - k * 6, 90, 8, '#fdfaf2')


def water_cooler(ctx, x, y):
    m = ppm(y)
    box(ctx, x, y - 1.0 * m, 0.32 * m, 1.0 * m, '#e9ecef', r=6)
    fill_ellipse(ctx, x + 0.16 * m, y - 1.2 * m, 0.14 * m, 0.22 * m, '#9bd1f0', 0.85)
    E.ellipse(ctx, x + 0.16 * m, y - 1.2 * m, 0.14 * m, 0.22 * m); ctx.set_line_width(3); col(ctx, INK); ctx.stroke()
    fill_ellipse(ctx, x + 0.1 * m, y - 0.7 * m, 6, 6, '#e63946'); fill_ellipse(ctx, x + 0.22 * m, y - 0.7 * m, 6, 6, '#3a86ff')


def clock(ctx, x, y, t, r=55):
    fill_ellipse(ctx, x, y, r, r, '#fdfaf2'); E.ellipse(ctx, x, y, r, r); ctx.set_line_width(6); col(ctx, INK); ctx.stroke()
    a = t * 0.5
    line(ctx, x, y, x + math.cos(a - 1.57) * r * 0.75, y + math.sin(a - 1.57) * r * 0.75, 4, INK)
    line(ctx, x, y, x + math.cos(a / 12 - 0.5) * r * 0.5, y + math.sin(a / 12 - 0.5) * r * 0.5, 6, INK)


def frame_pic(ctx, x, y, w, h, kind='plaque', seed=0):
    box(ctx, x, y, w, h, '#111' if kind == 'plaque' else '#8b5e3c', r=4)
    if kind == 'plaque':
        fill_ellipse(ctx, x + w / 2, y + h * 0.42, w * 0.32, w * 0.32, '#d9d9d9')
        fill_ellipse(ctx, x + w / 2, y + h * 0.42, w * 0.08, w * 0.08, '#e63946')
        E.rect(ctx, x + w * 0.2, y + h * 0.8, w * 0.6, h * 0.08, '#ffc72c')
    elif kind == 'gold':
        fill_ellipse(ctx, x + w / 2, y + h * 0.42, w * 0.32, w * 0.32, '#ffc72c')
        fill_ellipse(ctx, x + w / 2, y + h * 0.42, w * 0.08, w * 0.08, '#111')
        E.rect(ctx, x + w * 0.2, y + h * 0.8, w * 0.6, h * 0.08, '#fdfaf2')
    else:      # photo / poster
        rng = random.Random(seed)
        E.rect(ctx, x + 10, y + 10, w - 20, h - 20, rng.choice(['#e9c46a', '#a8dadc', '#f4a261', '#cdb4db', '#e63946', '#3a86ff']))
        fill_ellipse(ctx, x + w / 2, y + h * 0.42, w * 0.18, w * 0.2, '#c68642')
        E.rect(ctx, x + w * 0.25, y + h * 0.6, w * 0.5, h * 0.3, rng.choice(['#1d3557', '#111', '#9b2226']))


def foam_wall(ctx, x0, x1, y0, y1, c='#3a3a46'):
    s = 70
    yy = y0
    r = 0
    while yy < y1 - 10:
        xx = x0 + (s / 2 if r % 2 else 0)
        while xx < x1:
            box(ctx, xx, yy, s - 6, s - 6, E.shade(c, 1.0 + 0.12 * ((int(xx / s) + r) % 2)), lw=1.5)
            xx += s
        yy += s; r += 1


def speaker_stack(ctx, x, y, t, cols=2):
    m = ppm(y); cw = 0.62 * m
    for c_ in range(cols):
        for r in range(3):
            bx, by = x + c_ * cw, y - (r + 1) * cw
            box(ctx, bx, by, cw - 6, cw - 6, '#151517', r=6)
            p = 1 + 0.05 * abs(math.sin(t * 8 + r))
            fill_ellipse(ctx, bx + cw / 2 - 3, by + cw / 2 - 3, cw * 0.32 * p, cw * 0.32 * p, '#2b2b2f')
            fill_ellipse(ctx, bx + cw / 2 - 3, by + cw / 2 - 3, cw * 0.12, cw * 0.12, '#555')


def light_tower(ctx, x, y, t, h=1500, colors=('#f72585', '#4cc9f0', '#ffbe0b')):
    for k in (-30, 30):
        line(ctx, x + k, y, x + k, y - h, 8, '#3d3d46')
    for j in range(int(h / 80)):
        line(ctx, x - 30, y - j * 80, x + 30, y - (j + 1) * 80, 3, '#3d3d46')
    for j in range(4):
        cy = y - h + 40 + j * 70
        c = colors[(j + int(t * 2)) % len(colors)]
        E.radial_glow(ctx, x, cy, 120, c, 0.35)
        fill_ellipse(ctx, x, cy, 24, 24, c); E.ellipse(ctx, x, cy, 24, 24); ctx.set_line_width(4); col(ctx, INK); ctx.stroke()


def bar_counter(ctx, x0, x1, y, t):
    m = ppm(y); h = 1.1 * m
    box(ctx, x0, y - h * 1.9, x1 - x0, h * 0.85, '#2b1d14')               # back shelf
    rng = random.Random(int(x0))
    xx = x0 + 20
    while xx < x1 - 30:
        bh = rng.uniform(0.22, 0.32) * m
        c = rng.choice(['#2d6a4f', '#9b2226', '#e9c46a', '#a8dadc', '#6a040f'])
        box(ctx, xx, y - h * 1.12 - bh - h * 0.05 - h * 0.62, 22, bh, c, lw=1.5, a=0.9)
        xx += rng.uniform(30, 44)
    E.rect(ctx, x0, y - h * 1.08 - h * 0.62 + h * 0.62, x1 - x0, 0, '#000')
    box(ctx, x0 - 10, y - h, x1 - x0 + 20, 28, '#8b5e3c')
    box(ctx, x0, y - h + 28, x1 - x0, h - 28, '#4a2c2a')
    for k in range(int((x1 - x0) / 120)):
        E.rect(ctx, x0 + 40 + k * 120, y - h + 40, 6, h - 60, '#ffbe0b', 0.5 + 0.3 * math.sin(t * 3 + k))


def bench_people(ctx, x0, x1, y, t, seed):
    """Courtroom gallery bench with seated people seen from the front (simple, small heads)."""
    m = ppm(y)
    box(ctx, x0, y - 0.95 * m, x1 - x0, 0.5 * m, '#6f4518')
    rng = random.Random(seed)
    xx = x0 + 60
    while xx < x1 - 40:
        hr = 0.11 * m
        sk = rng.choice(['#f1c27d', '#e0ac69', '#c68642', '#8d5524', '#6b4226'])
        sh = rng.choice(['#1d3557', '#6c757d', '#9b2226', '#2a9d8f', '#e9ecef'])
        box(ctx, xx - hr * 1.2, y - 0.95 * m - hr * 2.6, hr * 2.4, hr * 2.8, sh, r=hr * 0.8)
        fill_ellipse(ctx, xx, y - 0.95 * m - hr * 3.4, hr, hr * 1.1, sk); E.ellipse(ctx, xx, y - 0.95 * m - hr * 3.4, hr, hr * 1.1)
        ctx.set_line_width(2.5); col(ctx, INK); ctx.stroke()
        E.ellipse(ctx, xx, y - 0.95 * m - hr * 4.0, hr * 1.02, hr * 0.6); col(ctx, rng.choice(['#1a1110', '#3b2a1d', '#0d0d0d', '#7a5230'])); ctx.fill()
        xx += hr * 3.0
    box(ctx, x0, y - 0.48 * m, x1 - x0, 0.48 * m, '#7f5539')


def cell_bars(ctx, x0, x1, t):
    E.rect(ctx, x0, 250, x1 - x0, 1420, '#2b2f33', 0.6)
    xx = x0 + 20
    while xx < x1:
        E.rect(ctx, xx, 250, 16, 1420, '#adb5bd', 0.9); xx += 105
    E.rect(ctx, x0, 250, x1 - x0, 24, '#6c757d'); E.rect(ctx, x0, 1150, x1 - x0, 24, '#6c757d')


def candles(ctx, x0, x1, y, t):
    rng = random.Random(int(x0))
    xx = x0 + 30
    while xx < x1 - 20:
        h = rng.uniform(60, 160)
        box(ctx, xx, y - h, 34, h, '#fdfaf2', lw=2)
        fl = 1 + 0.15 * math.sin(t * 9 + xx)
        E.radial_glow(ctx, xx + 17, y - h - 22, 70, '#ffd166', 0.35)
        fill_ellipse(ctx, xx + 17, y - h - 18 * fl, 9, 18 * fl, '#ffb703')
        if rng.random() < 0.35:
            for k in range(5):
                fill_ellipse(ctx, xx + 40 + k * 14, y - 20 - (k % 2) * 16, 14, 14, rng.choice(['#e63946', '#ffffff', '#ffafcc', '#ffd166']))
        xx += rng.uniform(50, 90)


def trophy(ctx, x, y, s=1.0):
    E.poly(ctx, [(x - 40 * s, y), (x + 40 * s, y), (x + 28 * s, y - 30 * s), (x - 28 * s, y - 30 * s)], '#6d4c41')
    E.rect(ctx, x - 8 * s, y - 80 * s, 16 * s, 50 * s, '#ffc72c')
    E.poly(ctx, [(x - 50 * s, y - 160 * s), (x + 50 * s, y - 160 * s), (x + 30 * s, y - 80 * s), (x - 30 * s, y - 80 * s)], '#ffc72c')
    ctx.move_to(x - 50 * s, y - 160 * s); ctx.line_to(x + 50 * s, y - 160 * s); ctx.line_to(x + 30 * s, y - 80 * s); ctx.line_to(x - 30 * s, y - 80 * s); ctx.close_path()
    ctx.set_line_width(3); col(ctx, INK); ctx.stroke()


# ------------------------------------------------------------- scenario layouts
def dress(ctx, t, kind, night=False, floor=1150, seed=0):
    sd = sides(_view())
    if not sd:
        return
    for (a, b, sg) in sd:
        rng = random.Random(seed * 31 + (1 if sg > 0 else 2) + hash(kind) % 97)
        ctx.save(); ctx.rectangle(a, 0, b - a, 1960); ctx.clip()
        near = 1610
        if kind == 'studio':
            foam_wall(ctx, a, b, 300, floor - 20)
            for (x, it, w) in slots(a, b, rng, [('rack', 300), ('couch', 640), ('spk', 200), ('keys', 460), ('plant', 160)]):
                {'rack': lambda: rack(ctx, x, near, t, w), 'couch': lambda: couch(ctx, x + 40, near, w - 80, rng.choice(['#7b2d26', '#3d405b', '#5f0f40'])),
                 'spk': lambda: monitor_speaker(ctx, x + w / 2, near, t), 'keys': lambda: keyboard(ctx, x, near, w), 'plant': lambda: plant(ctx, x, near, w)}[it]()
            for k in range(3):
                frame_pic(ctx, a + 80 + k * (b - a - 160) / 3 + rng.uniform(0, 60), 380, 150, 190, 'plaque' if k % 2 else 'gold')
            box(ctx, (a + b) / 2 - 170, 250, 340, 80, '#111', r=12)
            text(ctx, 'RECORDING', (a + b) / 2, 290, 44, '#ff3b3b' if int(t * 2) % 2 else '#8b1a1a')
        elif kind == 'office':
            E.rect(ctx, a, 0, b - a, floor, '#3d405b', 0.35)
            window(ctx, a + 120, 330, min(520, (b - a) * 0.35), 520, night)
            clock(ctx, b - 220 if sg > 0 else a + (b - a) * 0.6, 420, t)
            frame_pic(ctx, a + (b - a) * 0.62, 560, 180, 140, 'photo', seed=3)
            for (x, it, w) in slots(a, b, rng, [('cab', 230), ('shelf', 420), ('desk', 640), ('cooler', 120), ('plant', 160)]):
                {'cab': lambda: cabinet(ctx, x, near, w), 'shelf': lambda: bookshelf(ctx, x, near, w, 'binders'),
                 'desk': lambda: desk(ctx, x, near, w, t), 'cooler': lambda: water_cooler(ctx, x, near), 'plant': lambda: plant(ctx, x, near, w)}[it]()
        elif kind == 'records':
            for (x, it, w) in slots(a, b, rng, [('shelf', 440), ('shelf', 440), ('crate', 320)]):
                if it == 'shelf':
                    bookshelf(ctx, x, near, w, 'books')
                else:
                    m = ppm(near)
                    box(ctx, x, near - 0.8 * m, w, 0.8 * m, '#8b5e3c', r=6)
                    for j in range(8):
                        box(ctx, x + 14 + j * (w - 28) / 8, near - 0.8 * m - 70 + (j % 2) * 10, (w - 28) / 8 - 4, 110, rng.choice(['#e63946', '#ffbe0b', '#2a9d8f', '#f1faee', '#8338ec']), lw=1.5)
            for k in range(3):
                frame_pic(ctx, a + 60 + k * (b - a - 120) / 3, 300, 200, 260, 'photo', seed=k + int(a))
        elif kind == 'club':
            bar_counter(ctx, a + 60, b - 60, 1420, t)
            for k in range(2):
                light_tower(ctx, a + 120 + k * (b - a - 240), 1300, t, h=1000)
            import crowds as CR
            ctx.save(); CR.crowd(ctx, t, seed + 40 + (sg > 0), y_back=1600, y_front=1880, rows=3, size=1.5, dim_back=0.6); ctx.restore()
        elif kind == 'stage':
            for k in range(2):
                light_tower(ctx, a + 140 + k * (b - a - 280), 1450, t, h=1250)
            speaker_stack(ctx, (a + b) / 2 - ppm(1450) * 0.62, 1450, t)
        elif kind == 'apartment':
            window(ctx, a + 140, 360, min(420, (b - a) * 0.3), 420, night, blinds=False)
            for k in range(3):
                frame_pic(ctx, a + (b - a) * 0.5 + k * 170, 420, 140, 170, 'photo', seed=k + 11)
            m = ppm(near)
            couch(ctx, a + 120, near, min(700, (b - a) * 0.45), '#9c6644')
            tvx = a + (b - a) * 0.68
            box(ctx, tvx, near - 0.55 * m, 0.9 * m, 0.55 * m, '#6d4c41', r=8)                      # TV cabinet
            box(ctx, tvx + 0.1 * m, near - 1.05 * m, 0.7 * m, 0.5 * m, '#3d2b1f', r=14)
            E.rect(ctx, tvx + 0.16 * m, near - 1.0 * m, 0.48 * m, 0.38 * m, '#5f7f8f')
            line(ctx, tvx + 0.3 * m, near - 1.05 * m, tvx + 0.15 * m, near - 1.35 * m, 4, INK); line(ctx, tvx + 0.5 * m, near - 1.05 * m, tvx + 0.65 * m, near - 1.35 * m, 4, INK)
            for k in range(6):
                E.rect(ctx, b - 260 + k * 30 if sg > 0 else a + 40 + k * 30, near - 0.7 * m, 20, 0.6 * m, '#c9ada7')   # radiator
            plant(ctx, b - 420 if sg > 0 else a + (b - a) * 0.5, near, 150)
        elif kind == 'court':
            for k in range(int((b - a) / 160) + 1):
                box(ctx, a + k * 160, 300, 150, floor - 320, '#7f5539', lw=2)
            bench_people(ctx, a + 40, b - 40, near - 120, t, seed + int(a))
            bench_people(ctx, a + 20, b - 20, near + 60, t, seed + 5 + int(a))
        elif kind == 'prison':
            cell_bars(ctx, a, b, t)
            m = ppm(near)
            for k in range(2):
                bx = a + 120 + k * (b - a) * 0.5
                box(ctx, bx, near - 1.6 * m, 1.9 * m * 0.55, 0.12 * m, '#6c757d'); box(ctx, bx, near - 0.6 * m, 1.9 * m * 0.55, 0.12 * m, '#6c757d')
                line(ctx, bx + 6, near - 1.7 * m, bx + 6, near, 8, INK); line(ctx, bx + 1.9 * m * 0.55 - 6, near - 1.7 * m, bx + 1.9 * m * 0.55 - 6, near, 8, INK)
                box(ctx, bx + 10, near - 1.72 * m, 1.9 * m * 0.5, 0.14 * m, '#e9ecef', lw=2)
        elif kind == 'awards':
            for r in range(3):
                for k in range(int((b - a - 80) / 230)):
                    frame_pic(ctx, a + 60 + k * 230, 300 + r * 270, 170, 220, 'gold' if (k + r) % 3 else 'plaque')
            box(ctx, a + 40, floor - 30, b - a - 80, 40, '#4e342e')
            for k in range(int((b - a - 80) / 260)):
                trophy(ctx, a + 160 + k * 260, floor - 30, 1.0)
        elif kind == 'memorial':
            candles(ctx, a, b, 1320, t)
            candles(ctx, a + 40, b, 1480, t + 1.3)
        elif kind == 'living':
            bookshelf(ctx, a + 80, near, 420, 'books')
            couch(ctx, a + 600, near, 520, '#3d405b')
            plant(ctx, b - 260, near, 170)
            window(ctx, (a + b) / 2, 340, 380, 420, night, blinds=False)
        ctx.restore()

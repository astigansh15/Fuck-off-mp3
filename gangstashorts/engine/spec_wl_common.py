# ANDINGTV - ANG WHITE LADY NG BALETE DRIVE (exec'd by spec_wl1/2/3.py)
# Ghost-hoax mystery. Fictional Madam Estrella fakes a White Lady (Divisoria gown, wheeled dolly, fog machine)
# to scare Kim into selling Lola's house cheap. Celebrities are helpers only, never culprits.
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_mm_common.py')).read())
exec(open(os.path.join(_HERE, 'pinoy_cast.py')).read())
_WL = ('COCO', 'VICE', 'KIM', 'MIKEE', 'JEO', 'BBM', 'SARA', 'ANDING', 'SHI', 'ESTRELLA', 'WHITELADY', 'TONYO')
use_iconic(*_WL)
exec(open(os.path.join(_HERE, 'pets.py')).read())
for _n in _WL:
    CAST[_n] = ICONIC[_n]


# ---------------- props ----------------
def fog_band(ctx, t, y0=1050, y1=1700, a=0.18, n=10):
    for k in range(n):
        x = (k * 173 + t * (18 + 4 * (k % 3))) % (W + 600) - 300
        y = y0 + (y1 - y0) * ((k * 0.37) % 1)
        fill_ellipse(ctx, x, y, 260 + 40 * (k % 4), 60 + 10 * (k % 3), '#e9f1f7', a)


def ghost(ctx, x, y, s, t, glow=1.0, wheels=False):
    """The 'White Lady': long black hair over the face, white gown, floating with a glow. Drawn as a hoax figure."""
    bob = 10 * s * math.sin(t * 2.2)
    y = y + bob
    for r, a in ((150, 0.10), (110, 0.16), (75, 0.22)):
        fill_ellipse(ctx, x, y - 120 * s, r * s, r * 1.6 * s, '#dff6ff', a * glow)
    pts = [(x - 32 * s, y - 170 * s), (x + 32 * s, y - 170 * s), (x + 62 * s, y)]
    for k in range(6, -1, -1):
        pts.append((x - 62 * s + k * 124 * s / 6, y + (14 * s if k % 2 else 0) + 6 * s * math.sin(t * 5 + k)))
    poly(ctx, pts, '#f8f9fa', 0.92)
    line(ctx, x - 28 * s, y - 150 * s, x - 70 * s, y - 70 * s + 8 * s * math.sin(t * 3), 12 * s, '#f1f3f5', 0.9)
    line(ctx, x + 28 * s, y - 150 * s, x + 70 * s, y - 70 * s + 8 * s * math.sin(t * 3 + 1), 12 * s, '#f1f3f5', 0.9)
    fill_ellipse(ctx, x, y - 200 * s, 30 * s, 36 * s, '#efe9e4')
    poly(ctx, [(x - 36 * s, y - 225 * s), (x + 36 * s, y - 225 * s), (x + 40 * s, y - 110 * s), (x - 40 * s, y - 110 * s)], '#050505')
    fill_ellipse(ctx, x, y - 228 * s, 37 * s, 22 * s, '#050505')
    fill_ellipse(ctx, x - 9 * s, y - 196 * s, 3 * s, 3 * s, '#e63946', 0.8)
    fill_ellipse(ctx, x + 9 * s, y - 196 * s, 3 * s, 3 * s, '#e63946', 0.8)
    if wheels:   # the secret: a little dolly with wheels under the gown
        rect(ctx, x - 50 * s, y + 14 * s, 100 * s, 10 * s, '#495057')
        for dx in (-36, 36):
            fill_ellipse(ctx, x + dx * s, y + 30 * s, 10 * s, 10 * s, '#212529')


def balete_tree(ctx, x, base, h, t):
    """Giant balete (strangler fig): broad crown, tangled trunk, curtains of hanging aerial roots."""
    rnd = random.Random(3)
    for k in range(9):
        dx = (k - 4) * h * 0.035
        line(ctx, x + dx, base, x + dx * 0.4 + 5 * math.sin(k), base - h * 0.62, h * 0.03, '#3d2f24' if k % 2 else '#4a3a2c')
    for k in range(5):
        fill_ellipse(ctx, x + (k - 2) * h * 0.2, base - h * (0.72 + 0.06 * (k % 2)), h * 0.26, h * 0.16, '#16241a' if k % 2 else '#1b2e20')
    fill_ellipse(ctx, x, base - h * 0.86, h * 0.3, h * 0.15, '#1b2e20')
    for k in range(34):
        rx = x + rnd.uniform(-0.5, 0.5) * h
        top = base - h * rnd.uniform(0.6, 0.72); L = h * rnd.uniform(0.25, 0.6)
        sw = 6 * math.sin(t * 0.8 + k)
        line(ctx, rx, top, rx + sw, top + L, 2.2, '#5a4636', 0.85)


def mansion(ctx, cx, base, m, lit=False, t=0):
    """Old Spanish-era bahay-na-bato facade: stone ground floor, wooden upper floor with capiz windows."""
    w = 7.5 * m
    rect(ctx, cx - w / 2, base - 2.6 * m, w, 2.6 * m, '#5f5a52')
    for k in range(9):
        rect(ctx, cx - w / 2, base - 2.6 * m + k * 0.29 * m, w, 2, '#4a463f')
    rect(ctx, cx - w / 2 - 0.3 * m, base - 5.4 * m, w + 0.6 * m, 2.8 * m, '#4b3426')
    poly(ctx, [(cx - w / 2 - 0.8 * m, base - 5.4 * m), (cx + w / 2 + 0.8 * m, base - 5.4 * m), (cx + w / 2 - 0.4 * m, base - 7.0 * m), (cx - w / 2 + 0.4 * m, base - 7.0 * m)], '#2b2a2e')
    for i in range(5):
        x0 = cx - w / 2 + 0.25 * m + i * (w / 5)
        rect(ctx, x0, base - 5.0 * m, w / 5 - 0.5 * m, 2.0 * m, '#2a1d14')
        flick = 0.5 + 0.5 * math.sin(t * 7 + i * 3) if lit and i == 2 else 0
        for a in range(3):
            for b in range(5):
                rect(ctx, x0 + 3 + a * (w / 5 - 0.5 * m) / 3, base - 5.0 * m + 3 + b * 0.4 * m, (w / 5 - 0.5 * m) / 3 - 6, 0.4 * m - 6,
                     '#fff3b0' if flick else '#d8cfae', 0.55 * flick + 0.18)
    rect(ctx, cx - 0.7 * m, base - 2.2 * m, 1.4 * m, 2.2 * m, '#2a1d14')
    ctx.save(); ctx.arc(cx, base - 2.2 * m, 0.7 * m, PI, 2 * PI); col(ctx, '#2a1d14'); ctx.fill(); ctx.restore()


def gate(ctx, x0, x1, base, m):
    for k in range(int((x1 - x0) / (0.18 * m)) + 1):
        x = x0 + k * 0.18 * m
        line(ctx, x, base, x, base - 1.9 * m, 4, '#1a1a1a')
        poly(ctx, [(x - 6, base - 1.9 * m), (x + 6, base - 1.9 * m), (x, base - 2.05 * m)], '#1a1a1a')
    line(ctx, x0, base - 1.6 * m, x1, base - 1.6 * m, 5, '#1a1a1a'); line(ctx, x0, base - 0.3 * m, x1, base - 0.3 * m, 5, '#1a1a1a')


def street_sign(ctx, x, y, s, label='BALETE DRIVE'):
    line(ctx, x, y, x, y - 230 * s, 6 * s, '#adb5bd')
    fill_rrect(ctx, x - 120 * s, y - 250 * s, 240 * s, 46 * s, 6 * s, '#1b4332')
    ctx.set_line_width(3); col(ctx, '#ffffff'); ctx.rectangle(x - 114 * s, y - 244 * s, 228 * s, 34 * s); ctx.stroke()
    text(ctx, label, x, y - 227 * s, max(12, int(24 * s)), '#ffffff')


def wheel_marks(ctx, x, y, L=300, a=0.9):
    for dy in (-14, 14):
        for k in range(14):
            line(ctx, x - L / 2 + k * L / 14, y + dy, x - L / 2 + k * L / 14 + L / 22, y + dy, 5, '#3d2b1f', a)


def cloth_tag(ctx, x, y, s=1.0, t=0):
    sw = 6 * s * math.sin(t * 2)
    poly(ctx, [(x - 70 * s, y - 50 * s), (x + 60 * s, y - 60 * s), (x + 80 * s + sw, y + 40 * s), (x + 10 * s, y + 20 * s), (x - 60 * s + sw, y + 55 * s)], '#f8f9fa')
    line(ctx, x + 50 * s, y - 40 * s, x + 110 * s, y + 10 * s, 2 * s, '#495057')
    poly(ctx, [(x + 100 * s, y), (x + 200 * s, y - 10 * s), (x + 210 * s, y + 60 * s), (x + 110 * s, y + 70 * s)], '#ffd60a')
    fill_ellipse(ctx, x + 112 * s, y + 10 * s, 5 * s, 5 * s, '#495057')
    text(ctx, '₱499', x + 156 * s, y + 24 * s, max(10, int(26 * s)), '#c1121f')
    text(ctx, 'DIVISORIA', x + 156 * s, y + 50 * s, max(8, int(14 * s)), '#111111')


def red_car(ctx, x, y, s=1.0, t=0, fog=True):
    fill_rrect(ctx, x - 190 * s, y - 95 * s, 380 * s, 70 * s, 18 * s, '#c1121f')
    poly(ctx, [(x - 110 * s, y - 95 * s), (x - 60 * s, y - 155 * s), (x + 80 * s, y - 155 * s), (x + 130 * s, y - 95 * s)], '#a4161a')
    poly(ctx, [(x - 92 * s, y - 98 * s), (x - 52 * s, y - 145 * s), (x + 5 * s, y - 145 * s), (x + 5 * s, y - 98 * s)], '#adb5bd')
    poly(ctx, [(x + 15 * s, y - 98 * s), (x + 15 * s, y - 145 * s), (x + 74 * s, y - 145 * s), (x + 112 * s, y - 98 * s)], '#adb5bd')
    for dx in (-115, 115):
        fill_ellipse(ctx, x + dx * s, y - 25 * s, 34 * s, 34 * s, '#111111'); fill_ellipse(ctx, x + dx * s, y - 25 * s, 14 * s, 14 * s, '#adb5bd')
    fill_ellipse(ctx, x + 182 * s, y - 70 * s, 10 * s, 8 * s, '#fff3b0')
    if fog:   # open trunk with a fog machine
        poly(ctx, [(x - 190 * s, y - 95 * s), (x - 150 * s, y - 175 * s), (x - 110 * s, y - 175 * s), (x - 140 * s, y - 95 * s)], '#a4161a')
        fill_rrect(ctx, x - 185 * s, y - 135 * s, 60 * s, 40 * s, 6 * s, '#343a40')
        text(ctx, 'FOG', x - 155 * s, y - 112 * s, max(8, int(14 * s)), '#ffd60a')
        for j in range(4):
            ph = (t * 0.4 + j / 4) % 1
            fill_ellipse(ctx, x - 160 * s - 60 * s * ph, y - 140 * s - 60 * s * ph, (20 + 40 * ph) * s, (12 + 24 * ph) * s, '#f1f3f5', 0.55 * (1 - ph))


def lantern(ctx, x, y, s, t):
    line(ctx, x, y - 30 * s, x, y - 50 * s, 3, '#343a40')
    g = 0.75 + 0.25 * math.sin(t * 9)
    fill_ellipse(ctx, x, y, 60 * s, 60 * s, '#ffd166', 0.15 * g)
    fill_rrect(ctx, x - 16 * s, y - 30 * s, 32 * s, 50 * s, 5 * s, '#ffd166', 0.9 * g)
    ctx.set_line_width(3); col(ctx, '#343a40'); ctx.rectangle(x - 16 * s, y - 30 * s, 32 * s, 50 * s); ctx.stroke()


def phone_rec(ctx, x, y, s, t, label='LIVE'):
    fill_rrect(ctx, x - 40 * s, y - 70 * s, 80 * s, 140 * s, 12 * s, '#111111')
    fill_rrect(ctx, x - 34 * s, y - 60 * s, 68 * s, 118 * s, 8 * s, '#1d3557')
    if int(t * 2) % 2 == 0:
        fill_ellipse(ctx, x - 20 * s, y - 48 * s, 5 * s, 5 * s, '#e63946')
    text(ctx, label, x + 6 * s, y - 44 * s, max(8, int(12 * s)), '#ffffff')


# ---------------- sets ----------------
def balete(ctx, t):
    """Balete Drive, New Manila QC at midnight: full moon, giant balete tree, old bahay-na-bato, iron gate, fog."""
    vgrad(ctx, 0, 0, W, 1000, [(0, '#05070f'), (0.7, '#0d1b2a'), (1, '#1b263b')])
    rnd = random.Random(11)
    for k in range(70):
        fill_ellipse(ctx, rnd.uniform(0, W), rnd.uniform(0, 700), 1.5, 1.5, '#ffffff', 0.5 + 0.3 * math.sin(t * 2 + k))
    fill_ellipse(ctx, 860, 230, 150, 150, '#fefae0', 0.08); fill_ellipse(ctx, 860, 230, 92, 92, '#fefae0')
    fill_ellipse(ctx, 830, 210, 18, 14, '#e9e2c8'); fill_ellipse(ctx, 880, 260, 12, 10, '#e9e2c8')
    for k in range(3):
        x = (k * 380 + t * 10) % (W + 400) - 200
        fill_ellipse(ctx, x, 200 + k * 90, 180, 26, '#1b263b', 0.8)
    m = ppm(WALL)
    rect(ctx, 0, 1000, W, WALL - 1000, '#141b26')
    mansion(ctx, 700, WALL, m, lit=True, t=t)
    balete_tree(ctx, 250, WALL + 10, 15.5 * m, t)
    gate(ctx, 430, 1080, WALL, m)
    _checker_floor(ctx, '#2d3142', '#262a38')
    # cracked asphalt look: darken the floor
    vgrad(ctx, 0, WALL, W, H - WALL, [(0, '#0b0f17'), (1, '#1a2130')])
    for k in range(9):
        y = WALL + 40 + k * 90; line(ctx, 520, y, 560, y, 6, '#d4a017', 0.5)
    street_sign(ctx, floor_x(3.4, 1250), 1260, ppm(1250) / 110)
    fog_band(ctx, t, 1020, 1350, 0.14, 8)


def sala(ctx, t):
    """Inside Lola's old Balete Drive mansion by day: narra floor, grand staircase, capiz windows, Lola's portrait, cobwebs."""
    m = ppm(WALL); ceil = WALL - 9.5 * m
    vgrad(ctx, 0, 0, W, ceil, [(0, '#2b1a0e'), (1, '#3b2414')])
    for X in range(-8, 9, 2):
        line(ctx, floor_x(X, WALL), ceil, 540 + (floor_x(X, WALL) - 540) * 2.6, 0, 4, '#1f130a', 0.8)
    vgrad(ctx, 0, ceil, W, WALL - ceil, [(0, '#d9c9a3'), (1, '#c8b68c')])
    rect(ctx, 0, ceil, W, 0.25 * m, '#5c3a1e'); rect(ctx, 0, WALL - 1.0 * m, W, 1.0 * m, '#5c3a1e')
    for X in (-5.2, 5.2):    # sliding capiz windows with daylight
        x0 = floor_x(X, WALL) - 1.0 * m; y0 = WALL - 7.2 * m; w, h = 2.0 * m, 5.6 * m
        rect(ctx, x0, y0, w, h, '#fff8e1')
        for i in range(4):
            for j in range(9):
                rect(ctx, x0 + 3 + i * w / 4, y0 + 3 + j * h / 9, w / 4 - 6, h / 9 - 6, '#fffdf5', 0.9)
        ctx.set_line_width(6); col(ctx, '#5c3a1e'); ctx.rectangle(x0, y0, w, h); ctx.stroke()
        poly(ctx, [(x0, y0 + h), (x0 + w, y0 + h), (x0 + w + 2.0 * m * (1 if X > 0 else -1) * 0.2, H), (x0 - 0.6 * m, H)], '#fff3b0', 0.06)
    # grand staircase (right of center)
    sx = floor_x(1.2, WALL)
    for k in range(10):
        rect(ctx, sx + k * 0.32 * m, WALL - (k + 1) * 0.5 * m, 2.6 * m - k * 0.12 * m, 0.5 * m, '#6f4518' if k % 2 else '#7f5539')
    line(ctx, sx, WALL - 1.0 * m, sx + 3.2 * m, WALL - 6.0 * m, 6, '#3b2414')
    for k in range(10):
        line(ctx, sx + k * 0.32 * m, WALL - (k + 1) * 0.5 * m, sx + k * 0.32 * m, WALL - (k + 1) * 0.5 * m - 1.0 * m, 3, '#3b2414')
    # Lola's portrait (left of center)
    px, py = floor_x(-1.8, WALL), WALL - 6.6 * m
    fill_rrect(ctx, px - 1.0 * m, py, 2.0 * m, 2.6 * m, 6, '#c9a227')
    rect(ctx, px - 0.85 * m, py + 0.15 * m, 1.7 * m, 2.3 * m, '#3d405b')
    fill_ellipse(ctx, px, py + 1.0 * m, 0.38 * m, 0.46 * m, '#d4a373')
    fill_ellipse(ctx, px, py + 0.65 * m, 0.44 * m, 0.28 * m, '#adb5bd')
    fill_ellipse(ctx, px - 0.13 * m, py + 1.0 * m, 0.05 * m, 0.05 * m, '#222'); fill_ellipse(ctx, px + 0.13 * m, py + 1.0 * m, 0.05 * m, 0.05 * m, '#222')
    poly(ctx, [(px - 0.7 * m, py + 2.45 * m), (px + 0.7 * m, py + 2.45 * m), (px + 0.4 * m, py + 1.45 * m), (px - 0.4 * m, py + 1.45 * m)], '#7b2cbf')
    text(ctx, 'LOLA', px, py + 2.85 * m, max(12, int(0.3 * m)), '#3b2414')
    # cobwebs in the corners
    for cx0, sgn in ((0, 1), (W, -1)):
        for r in (60, 110, 160):
            ctx.set_line_width(1.5); col(ctx, '#f8f9fa', 0.5)
            ctx.arc(cx0, ceil, r, 0 if sgn > 0 else PI / 2, PI / 2 if sgn > 0 else PI); ctx.stroke()
        for a in range(5):
            ang = a * PI / 8
            line(ctx, cx0, ceil, cx0 + sgn * 170 * math.cos(ang), ceil + 170 * math.sin(ang), 1.5, '#f8f9fa', 0.5)
    # antique grandfather clock (left)
    gx = floor_x(-6.6, 1190); k = ppm(1190)
    fill_rrect(ctx, gx - 0.35 * k, 1190 - 2.2 * k, 0.7 * k, 2.2 * k, 6, '#4a2c16')
    fill_ellipse(ctx, gx, 1190 - 1.8 * k, 0.25 * k, 0.25 * k, '#fefae0')
    a = PI / 2 + 0.3 * math.sin(t * 3)
    line(ctx, gx, 1190 - 1.2 * k, gx + 0.18 * k * math.cos(a), 1190 - 1.2 * k + 0.5 * k * math.sin(a), 3, '#c9a227')
    _plank_floor(ctx, '#7f5539', '#5c3a1e')


BG.update(balete=balete, sala=sala)
try:
    SET_WEATHER.update(balete='clear', sala='clear')
except NameError:
    pass

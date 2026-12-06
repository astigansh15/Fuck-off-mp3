# ANDINGTV - MURDER MYSTERY 2: MEDIA NOCHE SA MOA (exec'd by spec_seq1/2/3.py)
# Fictional Mr. Platinum fakes his death with a WAX FIGURE at the MOA New Year party, then flees to Tagaytay with the vault.
# Cast: Pinoy celebrities + PBBM, VP Sara, Manny (helpers, never culprits) + ANDING & SHI cameo. No rappers (rule 2026-12-05).
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_mm_common.py')).read())
exec(open(os.path.join(_HERE, 'pinoy_cast.py')).read())
use_iconic('COCO', 'VICE', 'KIM', 'MIKEE', 'JEO', 'BBM', 'SARA', 'PACMAN', 'ANDING', 'SHI')
for _n in ('COCO', 'VICE', 'KIM', 'MIKEE', 'JEO', 'BBM', 'SARA', 'PACMAN', 'ANDING', 'SHI'):
    CAST[_n] = ICONIC[_n]


# ---------------- props ----------------
def fireworks(ctx, t, tg, y0=120, y1=760):
    """New Year fireworks bursting across the sky."""
    cols = ('#ffd60a', '#ff006e', '#3a86ff', '#80ffdb', '#fb5607', '#ffffff')
    for k in range(7):
        per = 2.1 + 0.37 * k
        cyc = int((tg + k * 0.9) // per); ph = ((tg + k * 0.9) % per) / per
        rr = random.Random(cyc * 13 + k)
        cx, cy = rr.uniform(120, 960), rr.uniform(y0, y1 - 200)
        c = rr.choice(cols)
        if ph < 0.18:      # rising trail
            yy = 1000 - (1000 - cy) * ph / 0.18
            line(ctx, cx, yy, cx, yy + 50, 3, '#fff3b0', 0.8)
            continue
        p = (ph - 0.18) / 0.82; R = 40 + 170 * (1 - (1 - p) ** 2); a = max(0.0, 1 - p)
        for j in range(18):
            ang = j * 2 * PI / 18 + k
            x2, y2 = cx + R * math.cos(ang), cy + R * math.sin(ang) + 40 * p * p
            line(ctx, cx + R * 0.7 * math.cos(ang), cy + R * 0.7 * math.sin(ang) + 30 * p * p, x2, y2, 3, c, a)
            fill_ellipse(ctx, x2, y2, 4, 4, '#ffffff', a)


def wax_down(ctx, t, x=740, y=1722):
    """Mr. Platinum 'dead' on the ground - stiff, no blood, no wound (it is a WAX FIGURE, revealed in part 3)."""
    h = persp_h(y)
    fill_ellipse(ctx, x - h * 0.45, y + 8, h * 0.55, h * 0.05, '#000000', 0.25)
    ctx.save(); ctx.translate(x, y); ctx.rotate(-PI / 2 + 0.05)
    draw_person(ctx, PLATINUM_P, PLATINUM_O, 0, 0, h, 'front', 0.0, 'stand', 'shock', phase=0.0)
    ctx.restore()


def vault(ctx, x, y, s=1.0):
    fill_rrect(ctx, x - 70 * s, y - 140 * s, 140 * s, 140 * s, 8 * s, '#6c757d'); fill_rrect(ctx, x - 60 * s, y - 130 * s, 120 * s, 120 * s, 6 * s, '#adb5bd')
    fill_ellipse(ctx, x, y - 70 * s, 26 * s, 26 * s, '#495057'); fill_ellipse(ctx, x, y - 70 * s, 14 * s, 14 * s, '#ced4da')
    rect(ctx, x + 34 * s, y - 95 * s, 10 * s, 50 * s, '#343a40')
    text(ctx, 'VAULT', x, y - 118 * s, max(10, int(16 * s)), '#212529')


def helicopter(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rect(ctx, 40, -14, 150, 12, '#1d3557'); poly(ctx, [(180, -40), (200, -40), (196, 0), (182, 0)], '#1d3557')
    fill_ellipse(ctx, 0, 0, 70, 44, '#1d3557'); fill_ellipse(ctx, -24, -8, 34, 24, '#a8dadc', 0.95)
    line(ctx, -50, 50, 60, 50, 6, '#212529'); line(ctx, -30, 40, -30, 50, 5, '#212529'); line(ctx, 30, 40, 30, 50, 5, '#212529')
    rect(ctx, -4, -56, 8, 14, '#212529')
    w = 150 * abs(math.cos(t * 28)) + 20
    line(ctx, -w, -58, w, -58, 6, '#343a40', 0.8)
    ctx.restore()


def van(ctx, x, y, s=1.0):
    fill_rrect(ctx, x - 160 * s, y - 150 * s, 320 * s, 130 * s, 18 * s, '#f8f9fa')
    for k in range(3):
        fill_rrect(ctx, x - 140 * s + k * 90 * s, y - 135 * s, 70 * s, 45 * s, 6 * s, '#457b9d')
    rect(ctx, x - 160 * s, y - 70 * s, 320 * s, 8 * s, '#adb5bd')
    for dx in (-100, 100):
        fill_ellipse(ctx, x + dx * s, y - 20 * s, 30 * s, 30 * s, '#212529'); fill_ellipse(ctx, x + dx * s, y - 20 * s, 12 * s, 12 * s, '#adb5bd')


def bulalo_table(ctx, x, y, t):
    k = ppm(y)
    rect(ctx, x - 0.8 * k, y - 0.75 * k, 1.6 * k, 0.08 * k, '#8d5524'); rect(ctx, x - 0.7 * k, y - 0.67 * k, 0.08 * k, 0.67 * k, '#6f4518'); rect(ctx, x + 0.62 * k, y - 0.67 * k, 0.08 * k, 0.67 * k, '#6f4518')
    fill_ellipse(ctx, x, y - 0.82 * k, 0.32 * k, 0.1 * k, '#e9ecef'); fill_ellipse(ctx, x, y - 0.84 * k, 0.27 * k, 0.07 * k, '#c08552')
    fill_ellipse(ctx, x + 0.05 * k, y - 0.9 * k, 0.07 * k, 0.05 * k, '#f8f9fa')   # the bone
    for j in range(3):
        ph = (t * 0.6 + j / 3) % 1
        line(ctx, x - 0.1 * k + j * 0.1 * k, y - 0.95 * k - ph * 0.4 * k, x - 0.06 * k + j * 0.1 * k, y - 1.05 * k - ph * 0.4 * k, 3, '#ffffff', 0.6 * (1 - ph))
    text(ctx, 'BULALO', x, y - 0.5 * k, max(10, int(0.13 * k)), '#fefae0')


def ph_flag(ctx, x, y, s=1.0):
    line(ctx, x, y, x, y - 180 * s, 4, '#d4b483')
    x0, y0, w, h = x, y - 180 * s, 110 * s, 60 * s
    rect(ctx, x0, y0, w, h / 2, '#0038a8'); rect(ctx, x0, y0 + h / 2, w, h / 2, '#ce1126')
    poly(ctx, [(x0, y0), (x0 + h * 0.85, y0 + h / 2), (x0, y0 + h)], '#ffffff')
    fill_ellipse(ctx, x0 + h * 0.3, y0 + h / 2, 7 * s, 7 * s, '#fcd116')


# ---------------- sets (famous places) ----------------
def moa(ctx, t):
    """MOA Seaside by Manila Bay on New Year's Eve: ferris wheel, globe, bay, city lights, promenade."""
    vgrad(ctx, 0, 0, W, 1000, [(0, '#0b0f2b'), (0.7, '#1f1b4d'), (1, '#3c2a5e')])
    rnd = random.Random(7)
    for k in range(60):
        fill_ellipse(ctx, rnd.uniform(0, W), rnd.uniform(0, 650), 1.6, 1.6, '#ffffff', 0.6)
    for k in range(14):         # city skyline at the far shore
        bx = 560 + k * 40; bh = rnd.uniform(60, 180)
        rect(ctx, bx, 975 - bh, 34, bh, '#151332')
        for wy in range(int(975 - bh + 8), 970, 16):
            if rnd.random() < 0.5:
                rect(ctx, bx + 6 + (wy % 3) * 8, wy, 5, 6, '#ffd166', 0.7)
    vgrad(ctx, 0, 975, W, WALL - 975, [(0, '#16224a'), (1, '#0d1633')])
    for k in range(26):
        y = rnd.uniform(985, WALL - 10); x = (rnd.uniform(0, W) + 30 * math.sin(t + k)) % W
        line(ctx, x - 18, y, x + 18, y, 2, rnd.choice(('#ffd166', '#ff70a6', '#70d6ff')), 0.45)
    # ferris wheel (left)
    cx, cy, R = 230, 760, 210
    line(ctx, cx, cy, cx - 90, 975, 8, '#adb5bd'); line(ctx, cx, cy, cx + 90, 975, 8, '#adb5bd')
    ctx.set_line_width(5); col(ctx, '#e9ecef'); ctx.arc(cx, cy, R, 0, 2 * PI); ctx.stroke()
    for k in range(16):
        a = k * 2 * PI / 16 + t * 0.15
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        line(ctx, cx, cy, x, y, 2, '#ced4da', 0.7)
        fill_rrect(ctx, x - 13, y - 4, 26, 22, 5, ('#ff006e', '#3a86ff', '#ffbe0b', '#8338ec')[k % 4])
        fill_ellipse(ctx, x, y, 4, 4, '#ffffff', 0.5 + 0.5 * math.sin(t * 4 + k))
    fill_ellipse(ctx, cx, cy, 16, 16, '#f8f9fa')
    # globe landmark (right)
    gx, gy, gr = 830, 900, 90
    rect(ctx, gx - 50, gy + gr - 10, 100, 70, '#495057')
    fill_ellipse(ctx, gx, gy, gr, gr, '#adb5bd'); fill_ellipse(ctx, gx - 20, gy - 20, gr * 0.6, gr * 0.6, '#ced4da', 0.5)
    for k in range(-2, 3):
        ctx.save(); ctx.translate(gx, gy); ctx.scale(abs(k) / 3 + 0.05, 1); ctx.arc(0, 0, gr, 0, 2 * PI); ctx.restore()
        ctx.set_line_width(2); col(ctx, '#6c757d'); ctx.stroke()
        line(ctx, gx - gr * math.sqrt(1 - (k / 3) ** 2), gy + gr * k / 3, gx + gr * math.sqrt(1 - (k / 3) ** 2), gy + gr * k / 3, 2, '#6c757d')
    text(ctx, 'MOA SEASIDE', gx, gy + gr + 25, 22, '#ffffff')
    # promenade + bay railing
    _checker_floor(ctx, '#8d99ae', '#6c7a91')
    line(ctx, 0, WALL - 40, W, WALL - 40, 6, '#dee2e6')
    for X in range(-12, 13):
        line(ctx, floor_x(X * 0.8, WALL), WALL - 40, floor_x(X * 0.8, WALL), WALL, 4, '#dee2e6')
    # banner between two lamp posts
    m = ppm(WALL)
    for X in (-3.2, 3.2):
        lx = floor_x(X, WALL); rect(ctx, lx - 4, WALL - 4.2 * m, 8, 4.2 * m, '#343a40')
        fill_ellipse(ctx, lx, WALL - 4.3 * m, 0.25 * m, 0.25 * m, '#fff3b0', 0.9)
    fill_rrect(ctx, floor_x(-3.0, WALL), WALL - 3.9 * m, 6.0 * m, 0.7 * m, 6, '#c1121f')
    text(ctx, 'MANIGONG BAGONG TAON 2027!', 540, WALL - 3.55 * m, max(14, int(0.34 * m)), '#ffd60a')
    # media noche table with the 12 round fruits
    ty = 1250; tx = floor_x(-4.4, ty); k = ppm(ty)
    rect(ctx, tx - 0.9 * k, ty - 0.78 * k, 1.8 * k, 0.1 * k, '#f1faee'); rect(ctx, tx - 0.85 * k, ty - 0.68 * k, 1.7 * k, 0.68 * k, '#c1121f', 0.9)
    fr = ('#f77f00', '#d62828', '#fcbf49', '#2a9d8f', '#9d4edd', '#80b918')
    for j in range(12):
        fill_ellipse(ctx, tx - 0.7 * k + (j % 6) * 0.28 * k, ty - 0.86 * k - (j // 6) * 0.1 * k, 0.1 * k, 0.09 * k, fr[j % 6])


def palace(ctx, t):
    """Malacanang Palace grand hall: capiz windows, chandeliers, red carpet, Philippine flags, polished wood."""
    m = ppm(WALL); ceil = WALL - 10.5 * m
    vgrad(ctx, 0, 0, W, ceil, [(0, '#3b2414'), (1, '#4a2e1c')])
    for X in range(-8, 9, 2):
        line(ctx, floor_x(X, WALL), ceil, 540 + (floor_x(X, WALL) - 540) * 2.6, 0, 3, '#2b1a0e', 0.7)
    vgrad(ctx, 0, ceil, W, WALL - ceil, [(0, '#f3e9d2'), (1, '#e9dcc0')])
    rect(ctx, 0, ceil, W, 0.3 * m, '#c9a227'); rect(ctx, 0, WALL - 0.9 * m, W, 0.9 * m, '#6f4518')
    for X in (-5.0, -2.4, 2.4, 5.0):            # arched capiz windows (night outside)
        x0 = floor_x(X, WALL) - 0.8 * m; y0 = WALL - 7.6 * m; w, h = 1.6 * m, 6.4 * m
        rect(ctx, x0, y0, w, h, '#1b263b')
        ctx.save(); ctx.arc(x0 + w / 2, y0, w / 2, PI, 2 * PI); col(ctx, '#1b263b'); ctx.fill(); ctx.restore()
        for i in range(4):
            for j in range(12):
                rect(ctx, x0 + 3 + i * w / 4, y0 + 3 + j * h / 12, w / 4 - 6, h / 12 - 6, '#fefae0', 0.28)
        ctx.set_line_width(5); col(ctx, '#6f4518'); ctx.rectangle(x0, y0, w, h); ctx.stroke()
    fill_rrect(ctx, 540 - 2.6 * m, ceil + 0.6 * m, 5.2 * m, 0.9 * m, 8, '#6f4518')
    text(ctx, 'MALACAÑANG', 540, ceil + 1.05 * m, max(18, int(0.6 * m)), '#ffd166')
    for X in (-3.6, 0.0, 3.6):                 # chandeliers
        cx = floor_x(X, WALL); cy = ceil + 2.6 * m
        line(ctx, cx, ceil, cx, cy - 0.2 * m, 2, '#c9a227')
        for k in range(7):
            a = k / 6; x = cx - 0.5 * m + m * a; y = cy + 0.1 * m * math.sin(math.pi * a)
            g = 0.6 + 0.4 * math.sin(t * 3 + k + X)
            fill_ellipse(ctx, x, y, 0.1 * m, 0.13 * m, '#fff3b0', 0.4 * g); fill_ellipse(ctx, x, y, 0.035 * m, 0.06 * m, '#fffbe6')
    _plank_floor(ctx, '#8b5a2b', '#5c3a1e')
    poly(ctx, [(floor_x(-1.0, WALL), WALL), (floor_x(1.0, WALL), WALL), (floor_x(1.0, H + 40), H + 40), (floor_x(-1.0, H + 40), H + 40)], '#9b2226')
    for X in (-6.3, 6.3):
        ph_flag(ctx, floor_x(X, 1200), 1200, ppm(1200) / 110)


def tagaytay(ctx, t):
    """Tagaytay ridge viewing deck, morning: Taal Lake and Taal Volcano island, pine trees, wooden railing."""
    vgrad(ctx, 0, 0, W, 900, [(0, '#5aa9e6'), (1, '#cde7f7')])
    for k, (cx, cy) in enumerate(((220, 230), (640, 160), (900, 320))):
        x = (cx + t * 6 + k * 50) % (W + 300) - 150
        for dx, r in ((-50, 45), (0, 62), (55, 48)):
            fill_ellipse(ctx, x + dx, cy, r, r * 0.6, '#ffffff', 0.9)
    poly(ctx, [(0, 860), (180, 780), (380, 840), (620, 770), (860, 830), (1080, 790), (1080, 900), (0, 900)], '#6c8ebf')
    vgrad(ctx, 0, 880, W, WALL - 880, [(0, '#3d7ea6'), (1, '#2a6f97')])
    for k in range(18):
        y = 900 + k * 13; x = (k * 97 + t * 20) % W
        line(ctx, x - 25, y, x + 25, y, 2, '#e0fbfc', 0.4)
    poly(ctx, [(420, 1010), (500, 930), (560, 925), (650, 1010)], '#6b705c')        # Taal Volcano island
    fill_ellipse(ctx, 530, 932, 34, 8, '#3f4238')
    for j in range(3):
        ph = (t * 0.25 + j / 3) % 1
        fill_ellipse(ctx, 530 + 20 * ph, 910 - 90 * ph, 18 + 30 * ph, 12 + 18 * ph, '#f8f9fa', 0.5 * (1 - ph))
    text(ctx, 'TAAL', 535, 1035, 20, '#ffffff')
    for X in (-6.4, -5.2, 5.4, 6.6):           # pine trees
        bx = floor_x(X, WALL); hh = 5.5 * ppm(WALL)
        rect(ctx, bx - 8, WALL - hh * 0.25, 16, hh * 0.25, '#5c3d2e')
        for j in range(4):
            yy = WALL - hh * 0.2 - j * hh * 0.2
            poly(ctx, [(bx - hh * (0.28 - j * 0.05), yy), (bx + hh * (0.28 - j * 0.05), yy), (bx, yy - hh * 0.32)], '#2d6a4f')
    _plank_floor(ctx, '#a47148', '#7f5539')
    line(ctx, 0, WALL - 0.9 * ppm(WALL), W, WALL - 0.9 * ppm(WALL), 7, '#7f5539')
    for X in range(-12, 13):
        x = floor_x(X * 0.9, WALL); line(ctx, x, WALL - 0.9 * ppm(WALL), x, WALL, 5, '#7f5539')
    m = ppm(WALL)
    fill_rrect(ctx, floor_x(2.0, WALL), WALL - 3.0 * m, 3.4 * m, 0.6 * m, 6, '#2d6a4f')
    text(ctx, 'TAGAYTAY • TAAL VIEW', floor_x(3.7, WALL), WALL - 2.7 * m, max(12, int(0.26 * m)), '#fefae0')


BG.update(moa=moa, palace=palace, tagaytay=tagaytay)
try:
    SET_WEATHER.update(moa='clear', palace='clear', tagaytay='clear')
except NameError:
    pass


def _body(ctx, t, tg, li, pos):
    wax_down(ctx, t)


def _lights(ctx, t, tg):
    police_lights(ctx, t, a=0.14)


def wax_pos_listen(groups, mood):
    return auto_social(groups, mood)

# ANDINGTV ENVIRONMENT ENGINE — gangstashorts streetscape look + Ms. Jackson / André 3000 environment motion.
# exec'd by ANDINGTV specs (runs in the scenes_wuskit namespace: draw_person, ppm, text, SS, E ... are globals).
# Look: flat cartoon, clean ink outlines, real-scale facades with cornices, signs, awnings, sidewalk props.
# Motion: drifting clouds, flapping birds, sun/moon glow, twinkling stars, swaying lanterns/trees/laundry,
#         jeepneys/tricycles/kalesa passing, pedestrians walking, steam, boiling pots, flickering windows, wet reflections.
# People in the background act correctly: hands on what they hold (two-bone IK via E.REACH), spoon to the mouth,
# chewing while the spoon is in, bowl held level at the chest, vendor ladles from the pot into a bowl.
import math, random, cairo
import streetscape as SS

AV_INK = SS.INK
AV_PROP = 1.7      # chibi hands are oversized: food props scale up with them
AV_UMB = ('#d62828', '#2a9d3f', '#ffd60a', '#1d4ed8')     # red, green, yellow, blue umbrella panels
_AV_CACHE = {}


def av_h(y):
    """On-screen height (px) of a 1.75 m adult standing at floor y, same scale as the cast."""
    return 1.75 * ppm(y)


def av_cached(ctx, key, draw, scale=2):
    """Static layer drawn once per render process, then painted (keeps long renders fast)."""
    surf = _AV_CACHE.get(key)
    if surf is None:
        surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, int(W * scale), int(H * scale))
        c2 = cairo.Context(surf); c2.scale(scale, scale); draw(c2)
        _AV_CACHE[key] = surf
    ctx.save(); ctx.scale(1.0 / scale, 1.0 / scale); ctx.set_source_surface(surf, 0, 0); ctx.paint(); ctx.restore()


def av_stroke(ctx, w=2.5, c=None, a=1.0):
    ctx.set_line_width(w); col(ctx, c or AV_INK, a); ctx.stroke()


def av_oell(ctx, x, y, rx, ry, c, lw=2.5, a=1.0):
    fill_ellipse(ctx, x, y, rx, ry, c, a)
    ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.scale(max(rx, 0.01), max(ry, 0.01)); ctx.arc(0, 0, 1, 0, 2 * PI); ctx.restore()
    av_stroke(ctx, lw)


# ------------------------------------------------------------------ sky with life
def av_moon(ctx, x, y, t):
    for r, a in ((160, 0.05), (115, 0.08), (85, 0.12)):
        fill_ellipse(ctx, x, y, r, r, '#fff3b0', a)
    fill_ellipse(ctx, x, y, 60, 60, '#fefae0')
    for dx, dy, rr in ((-18, -10, 11), (14, 16, 8), (20, -22, 6)):
        fill_ellipse(ctx, x + dx, y + dy, rr, rr, '#e9e3c9')


def av_cloud(ctx, x, y, s, c, a):
    for dx, dy, rx, ry in ((-70, 8, 80, 34), (0, -14, 90, 46), (75, 6, 78, 32), (25, 18, 110, 26)):
        fill_ellipse(ctx, x + dx * s, y + dy * s, rx * s, ry * s, c, a)


def av_birds(ctx, t, n=3, y0=330, speed=70, seed=1):
    for k in range(n):
        bx = ((t * speed + k * 230 + seed * 90) % (W + 240)) - 120
        by = y0 + k * 34 + 12 * math.sin(t * 2.6 + k + seed)
        f = 7 * abs(math.sin(t * 8 + k * 1.7))
        line(ctx, bx - 15, by - f, bx, by, 3, '#212529'); line(ctx, bx, by, bx + 15, by - f, 3, '#212529')


def av_sky(ctx, t, kind='day', sun=None, moon=(860, 220), clouds=4, birds=3):
    SS.sky(ctx, kind, y1=1200)
    if kind == 'night':
        rnd = random.Random(17)
        for k in range(55):
            fill_ellipse(ctx, rnd.uniform(0, W), rnd.uniform(30, 560), 1.8, 1.8, '#ffffff', 0.3 + 0.3 * math.sin(t * 2.2 + k))
        av_moon(ctx, moon[0], moon[1], t)
        cc, ca = '#3a506b', 0.55
    else:
        sx, sy = sun or ((880, 190) if kind == 'day' else (190, 470))
        gc = '#fff3b0' if kind == 'day' else '#ffb26b'
        radial_glow(ctx, sx, sy, 320, gc, 0.45)
        fill_ellipse(ctx, sx, sy, 62, 62, '#ffd60a' if kind == 'day' else '#ff8c42')
        cc, ca = ('#ffffff', 0.92) if kind == 'day' else ('#ffd6a5', 0.85)
    for k in range(clouds):
        cx = ((k * 330 + t * (12 + 4 * (k % 3))) % (W + 500)) - 250
        av_cloud(ctx, cx, 150 + (k % 3) * 85, 0.8 + 0.25 * (k % 2), cc, ca)
    if kind != 'night' and birds:
        av_birds(ctx, t, birds, 300)


# ------------------------------------------------------------------ Filipino facade row (static, cached)
def av_row(ctx, stores, walls, night=False, seed=1, floors=(2, 3, 3, 2, 3), grilles=True, meta=None):
    """A row of 2-4 storey Filipino shophouses across the street (gangstashorts facade style, no fire escapes).
    Window-grille ironwork, potted plants, aircon boxes. meta collects window rects (screen) for live overlays."""
    x0, x1 = SS.view(); rnd = random.Random(seed)
    K, BY, FH, SH = SS.K, SS.BY, SS.FH, SS.SH
    oy = SS.BYN - BY * K
    ctx.save(); ctx.translate(0, oy); ctx.scale(K, K)
    x = x0 / K - rnd.uniform(40, 160); i = 0
    while x < x1 / K + 40:
        w = rnd.uniform(300, 420); fl = rnd.choice(floors)
        store = stores[i % len(stores)]
        awn = rnd.choice([('#b5121b', '#f1faee'), ('#1d3557', '#f1faee'), ('#2d6a4f', '#fefae0'), None, ('#e9c46a', '#9b2226')])
        top = SS.facade(ctx, x, w, fl, walls[(seed + i * 3) % len(walls)], store, rnd, night=night, fe=False, tower=False,
                        awn=awn, gate=night and rnd.random() < 0.3)
        cols = max(2, int((w - 30) / 98)); cw = (w - 30) / cols
        r2 = random.Random(seed * 100 + i)
        for f in range(fl):
            yw = top + 34 + f * FH
            for c_ in range(cols):
                wx = x + 15 + c_ * cw + (cw - 56) / 2
                if grilles and r2.random() < 0.7:                           # wrought-iron window grille
                    for k in range(1, 5):
                        line(ctx, wx + k * 11.2, yw, wx + k * 11.2, yw + 76, 1.6, '#2b2d42', 0.85)
                    ctx.new_path(); ctx.arc(wx + 28, yw + 22, 14, PI, 2 * PI); av_stroke(ctx, 1.6, '#2b2d42', 0.85)
                if r2.random() < 0.22:                                      # potted plant on the sill
                    fill_rrect(ctx, wx + 8, yw + 66, 16, 14, 3, '#bc6c25')
                    for k in range(3):
                        fill_ellipse(ctx, wx + 10 + k * 6, yw + 60 - k % 2 * 4, 7, 9, '#2d6a4f')
                if not night and r2.random() < 0.15:                       # aircon box under the window
                    SS.box(ctx, wx + 6, yw + 86, 44, 22, '#d9dcdf', 2)
                if meta is not None:
                    meta.append((wx * K, oy + yw * K, 56 * K, 76 * K, r2.random()))
        x += w + rnd.choice([0, 0, 6]); i += 1
    ctx.restore()


def av_window_life(ctx, t, meta, night=False):
    """Live windows: TV flicker at night, a curtain that drifts in the day."""
    for k, (x, y, w, h, r) in enumerate(meta):
        if night and r < 0.22:
            fl = 0.25 + 0.2 * math.sin(t * 13 + k * 3.1) + 0.12 * math.sin(t * 29 + k)
            rect(ctx, x + 3, y + 3, w - 6, h - 6, '#7fb8ff', max(0, fl))
        elif not night and r > 0.86:
            sw = 4 * math.sin(t * 1.4 + k)
            poly(ctx, [(x + 3, y + 3), (x + w * 0.45 + sw, y + 3), (x + w * 0.3 + sw, y + h - 4), (x + 3, y + h - 4)], '#f1faee', 0.75)


# ------------------------------------------------------------------ wires, lanterns, bunting, laundry
def av_sag_pt(xa, ya, xb, yb, s, u):
    return xa + (xb - xa) * u, ya + (yb - ya) * u + 4 * s * u * (1 - u)


def av_sag(ctx, xa, ya, xb, yb, s, w, c, a=1.0):
    ctx.new_path(); ctx.move_to(xa, ya)
    for k in range(1, 21):
        ctx.line_to(*av_sag_pt(xa, ya, xb, yb, s, k / 20))
    ctx.set_line_width(w); col(ctx, c, a); ctx.stroke()


def av_power_lines(ctx, t, poles=(70, 1010), night=False):
    """Manila wooden power poles on the far sidewalk with sagging tangled cables; birds perched on the top wire."""
    base = 1166; top = 380
    for px in poles:
        line(ctx, px, base, px, top, 12, AV_INK); line(ctx, px, base, px, top, 8, '#6b4f3a')
        for k, yy in enumerate((top + 20, top + 60)):
            line(ctx, px - 60, yy, px + 60, yy, 6, '#5c4033')
        SS.box(ctx, px - 22, top + 110, 44, 56, '#8d99ae', 2)                  # transformer can
    wc = '#1b1b1b'
    for j, (dy, s) in enumerate(((20, 40), (34, 55), (60, 70), (64, 95), (90, 60))):
        av_sag(ctx, -60, top + dy + 20, poles[0], top + dy, s * 0.6, 2.2, wc)
        av_sag(ctx, poles[0], top + dy, poles[1], top + dy + (j % 2) * 8, s, 2.2, wc)
        av_sag(ctx, poles[1], top + dy + (j % 2) * 8, W + 60, top + dy + 30, s * 0.6, 2.2, wc)
    if not night:
        for k in range(4):                                                   # perched birds, an occasional hop
            u = 0.25 + k * 0.15
            bx, by = av_sag_pt(poles[0], top + 20, poles[1], top + 20, 40, u)
            hop = max(0, math.sin(t * 1.3 + k * 2.1)) ** 12 * 14
            fill_ellipse(ctx, bx, by - 9 - hop, 9, 7, '#343a40'); fill_ellipse(ctx, bx + 7, by - 15 - hop, 5, 5, '#343a40')
            poly(ctx, [(bx + 11, by - 15 - hop), (bx + 17, by - 14 - hop), (bx + 11, by - 13 - hop)], '#f4a261')


def av_lantern_string(ctx, t, xa, ya, xb, yb, s=60, n=6, r=24, night=False):
    """Red Chinese lanterns on a sagging string, each swaying on its own."""
    av_sag(ctx, xa, ya, xb, yb, s, 2, '#3d2b1f')
    for k in range(1, n + 1):
        u = k / (n + 1); px, py = av_sag_pt(xa, ya, xb, yb, s, u)
        sw = 0.14 * math.sin(t * 1.6 + k * 1.1)
        ctx.save(); ctx.translate(px, py); ctx.rotate(sw)
        line(ctx, 0, 0, 0, 14, 2, '#3d2b1f')
        if night:
            radial_glow(ctx, 0, 14 + r, r * 2.6, '#ff5a36', 0.35)
        av_oell(ctx, 0, 14 + r, r * 0.95, r, '#d00000', 2)
        for dx in (-0.5, 0, 0.5):
            ctx.new_path(); ctx.save(); ctx.translate(0, 14 + r); ctx.scale(abs(dx) * r * 0.95 + 0.01, r); ctx.arc(0, 0, 1, -PI / 2, PI / 2); ctx.restore()
            av_stroke(ctx, 1.2, '#7f0000', 0.7)
        fill_rrect(ctx, -r * 0.45, 12, r * 0.9, 5, 2, '#ffd166'); fill_rrect(ctx, -r * 0.45, 12 + 2 * r - 3, r * 0.9, 5, 2, '#ffd166')
        for tx in range(-2, 3):
            line(ctx, tx * 3, 14 + 2 * r + 2, tx * 3 + 2 * math.sin(t * 3 + k), 14 + 2 * r + 20, 1.5, '#ffd166')
        ctx.restore()


def av_banderitas(ctx, t, xa, ya, xb, yb, s=45, n=16, pal=('#e63946', '#ffd60a', '#1d4ed8', '#2a9d3f', '#ffffff')):
    av_sag(ctx, xa, ya, xb, yb, s, 1.8, '#3d2b1f')
    for k in range(n):
        u0, u1 = k / n, (k + 0.8) / n
        p0, p1 = av_sag_pt(xa, ya, xb, yb, s, u0), av_sag_pt(xa, ya, xb, yb, s, u1)
        tip = ((p0[0] + p1[0]) / 2 + 6 * math.sin(t * 5 + k), (p0[1] + p1[1]) / 2 + 34)
        poly(ctx, [p0, p1, tip], pal[k % len(pal)], 0.95)


def av_laundry(ctx, t, xa, ya, xb, yb, seed=2):
    av_sag(ctx, xa, ya, xb, yb, 14, 1.5, '#e9ecef')
    rnd = random.Random(seed)
    k = 0.08
    while k < 0.92:
        px, py = av_sag_pt(xa, ya, xb, yb, 14, k); sw = 3 * math.sin(t * 2.2 + k * 9)
        c = rnd.choice(['#e63946', '#f1faee', '#457b9d', '#ffd166', '#2a9d8f', '#f4a261'])
        if rnd.random() < 0.5:                                               # t-shirt
            poly(ctx, [(px - 12, py), (px + 12, py), (px + 16 + sw, py + 8), (px + 10 + sw, py + 10), (px + 10 + sw, py + 30),
                       (px - 10 + sw, py + 30), (px - 10 + sw, py + 10), (px - 16 + sw, py + 8)], c)
        else:                                                                # towel
            rect(ctx, px - 10 + sw * 0.5, py, 20, 34, c)
        line(ctx, px - 6, py - 3, px - 6, py + 3, 2, '#adb5bd'); line(ctx, px + 6, py - 3, px + 6, py + 3, 2, '#adb5bd')
        k += rnd.uniform(0.09, 0.15)


def av_tree(ctx, t, x, ybase, s=1.0, c1='#3a7d44', c2='#2d6a4f'):
    """Acacia/narra tree with the canopy swaying in the breeze."""
    line(ctx, x, ybase, x, ybase - 330 * s, 26 * s, AV_INK); line(ctx, x, ybase, x, ybase - 330 * s, 20 * s, '#6b4f3a')
    for k, (dx, dy, rx, ry, c) in enumerate(((-110, -380, 150, 95, c2), (100, -390, 150, 95, c2), (0, -470, 175, 110, c1),
                                             (-60, -330, 120, 70, c1), (80, -320, 115, 68, c1))):
        sw = 7 * s * math.sin(t * 1.1 + k * 0.8) * (1 + (-dy) / 500)
        av_oell(ctx, x + (dx + sw) * s, ybase + dy * s, rx * s, ry * s, c, 2)


# ------------------------------------------------------------------ street layout (far walk -> road -> curb -> plaza)
AV_FAR, AV_ROAD0, AV_ROAD1, AV_PLAZA = SS.BYN, 1168, 1318, 1334


def av_street(ctx, night=False, plaza='#c9c1b1', bricks=False):
    walk = '#5b5a58' if night else '#bdb8ae'; road = '#3b3d42' if night else '#55524d'
    rect(ctx, -10, AV_FAR, W + 20, AV_ROAD0 - AV_FAR, SS.shade(walk, 0.95)); line(ctx, 0, AV_FAR, W, AV_FAR, 3, AV_INK)
    rect(ctx, -10, AV_ROAD0 - 6, W + 20, 6, '#8f8a80'); line(ctx, 0, AV_ROAD0, W, AV_ROAD0, 3, AV_INK)
    vgrad(ctx, -10, AV_ROAD0, W + 20, AV_ROAD1 - AV_ROAD0, [(0, SS.shade(road, 1.08)), (1, road)])
    for k in range(7):
        rect(ctx, k * 190 - 40, (AV_ROAD0 + AV_ROAD1) / 2 - 4, 110, 8, '#e9c46a', 0.9)
    rect(ctx, -10, AV_ROAD1, W + 20, AV_PLAZA - AV_ROAD1, '#8f8a80'); line(ctx, 0, AV_ROAD1, W, AV_ROAD1, 3, AV_INK)
    pc = SS.shade(plaza, 0.55) if night else plaza
    vgrad(ctx, -10, AV_PLAZA, W + 20, H - AV_PLAZA + 10, [(0, SS.shade(pc, 0.92)), (1, pc)])
    line(ctx, 0, AV_PLAZA, W, AV_PLAZA, 3, AV_INK)
    y = AV_PLAZA; k = 0
    while y < H:                                                             # tile rows widen toward the camera
        y += 16 + k * 9; k += 1
        line(ctx, 0, y, W, y, 1.5, AV_INK, 0.18)
    for j in range(-8, 9):                                                   # joints converge to the vanishing point
        line(ctx, 540 + j * 60, AV_PLAZA, 540 + j * 260, H, 1.5, AV_INK, 0.18)
    if bricks:
        rnd = random.Random(3)
        for k in range(40):
            rect(ctx, rnd.uniform(0, W), rnd.uniform(AV_PLAZA + 20, H), 40, 14, '#9b4a3c', 0.12)


def av_wet(ctx, t, lights):
    """Wet road + plaza: shimmering vertical reflections under each light (x, colour)."""
    for k, (x, c) in enumerate(lights):
        for j in range(6):
            a = 0.10 + 0.06 * math.sin(t * 4 + k + j * 1.3)
            rect(ctx, x - 14 + 5 * math.sin(t * 3 + j + k), AV_ROAD0 + 10 + j * 26, 28 - j * 2, 18, c, a)
    for k in range(8):                                                       # rain rings in the puddles
        ph = (t * 1.2 + k * 0.37) % 1
        x = 80 + (k * 131) % 920; y = AV_PLAZA + 30 + (k * 67) % 160
        ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.3); ctx.arc(0, 0, 6 + 34 * ph, 0, 2 * PI); ctx.restore()
        av_stroke(ctx, 2, '#e0f0ff', 0.5 * (1 - ph))


def av_lamp(ctx, t, x, night=True):
    """Street lamp on the plaza edge; at night a warm cone and glow that flickers very slightly."""
    y0, y1 = 660, AV_PLAZA + 4
    line(ctx, x, y1, x, y0, 14, AV_INK); line(ctx, x, y1, x, y0, 9, '#3d4148')
    fill_rrect(ctx, x - 34, y0 - 20, 68, 24, 8, '#495057')
    if night:
        f = 0.95 + 0.05 * math.sin(t * 17) * math.sin(t * 3)
        fill_ellipse(ctx, x, y0 + 6, 22, 10, '#ffe8a3'); radial_glow(ctx, x, y0 + 30, 230, '#ffe8a3', 0.3 * f)
        poly(ctx, [(x - 22, y0 + 8), (x + 22, y0 + 8), (x + 150, y1), (x - 150, y1)], '#ffe8a3', 0.07 * f)


# ------------------------------------------------------------------ vehicles
AV_JEEP = (('#e63946', '#ffd60a', '#1d3557'), ('#1d3557', '#e9c46a', '#e63946'), ('#2a9d8f', '#f4a261', '#264653'),
           ('#ffd60a', '#e63946', '#3a0ca3'), ('#f1faee', '#e63946', '#1d3557'))


def av_wheel(ctx, x, y, r, t, spin):
    av_oell(ctx, x, y, r, r, '#1b1b1b', 3); fill_ellipse(ctx, x, y, r * 0.5, r * 0.5, '#c0c4c8')
    for k in range(5):
        a = t * spin + k * 2 * PI / 5
        line(ctx, x, y, x + r * 0.45 * math.cos(a), y + r * 0.45 * math.sin(a), 2, '#6c757d')


def av_jeepney(ctx, x, y, t, pal, flip=False, route='QUIAPO · DIVISORIA', night=False, seed=0):
    """Side-view jeepney at real scale (6.2 m), tyres on y, front facing right (flip = facing left)."""
    s = 6.2 * ppm(y) / 680
    c1, c2, c3 = pal
    ctx.save(); ctx.translate(x, y - 2.5 * abs(math.sin(t * 9 + seed)) * s); ctx.scale(s, s)
    if flip:
        ctx.scale(-1, 1)
    fill_ellipse(ctx, 0, 6, 340, 16, '#000000', 0.25)
    ctx.new_path(); poly(ctx, [(-330, -40), (-330, -190), (250, -190), (250, -40)], None); col(ctx, c1); ctx.fill_preserve(); av_stroke(ctx, 3)
    ctx.new_path(); poly(ctx, [(250, -40), (250, -158), (322, -150), (348, -112), (350, -40)], None); col(ctx, c1); ctx.fill_preserve(); av_stroke(ctx, 3)
    rect(ctx, -330, -150, 580, 18, c2); rect(ctx, -330, -120, 580, 8, c3)
    for k in range(9):                                                       # painted flames / stripes
        poly(ctx, [(-300 + k * 62, -60), (-270 + k * 62, -100), (-255 + k * 62, -60)], c2, 0.9)
    ctx.new_path(); poly(ctx, [(-345, -252), (272, -252), (292, -236), (-345, -236)], None); col(ctx, c3); ctx.fill_preserve(); av_stroke(ctx, 3)
    for k in range(6):                                                       # roof rack rails
        line(ctx, -320 + k * 110, -252, -320 + k * 110, -266, 3, '#adb5bd')
    line(ctx, -330, -266, 260, -266, 4, '#adb5bd')
    rnd = random.Random(seed)
    for k in range(7):                                                       # open side windows + passengers
        wx = -318 + k * 80
        rect(ctx, wx, -234, 66, 42, '#2b2d42')
        if rnd.random() < 0.7:
            bb = 2 * math.sin(t * 9 + k)
            fill_ellipse(ctx, wx + 33, -208 + bb, 15, 17, rnd.choice(['#8d5524', '#c68642', '#a8744f', '#e0ac69']))
            fill_ellipse(ctx, wx + 33, -222 + bb, 15, 8, '#1a0f0a')
        line(ctx, wx, -236, wx, -190, 4, '#adb5bd')
    ctx.new_path(); poly(ctx, [(252, -234), (266, -234), (308, -160), (252, -160)], None); col(ctx, '#8fa7b8'); ctx.fill_preserve(); av_stroke(ctx, 2.5)
    SS.box(ctx, -60, -292, 300, 32, '#f1faee', 2.5)
    text(ctx, route, 90, -276, 20, '#9b2226')
    for hx in (300, 330):                                                    # chrome horse ornaments on the hood
        poly(ctx, [(hx, -158), (hx + 6, -178), (hx + 14, -182), (hx + 12, -170), (hx + 6, -160)], '#dee2e6')
    SS.box(ctx, 340, -104, 16, 56, '#ced4da', 2)                              # grille
    SS.box(ctx, 346, -42, 20, 16, '#adb5bd', 2); SS.box(ctx, -346, -42, 22, 16, '#adb5bd', 2)
    line(ctx, -336, -190, -336, -60, 4, '#adb5bd')                            # rear grab bar + step
    fill_ellipse(ctx, 342, -122, 11, 9, '#fff3b0')
    if night:
        radial_glow(ctx, 420, -110, 200, '#fff3b0', 0.4); radial_glow(ctx, -340, -100, 70, '#ff4d4d', 0.5)
    av_wheel(ctx, -215, 0, 44, t, 10 * (-1 if flip else 1)); av_wheel(ctx, 220, 0, 44, t, 10 * (-1 if flip else 1))
    ctx.restore()


def av_tricycle(ctx, x, y, t, c='#e63946', flip=False, night=False, seed=0):
    s = 2.6 * ppm(y) / 300
    ctx.save(); ctx.translate(x, y - 2 * abs(math.sin(t * 14 + seed)) * s); ctx.scale(s, s)
    if flip:
        ctx.scale(-1, 1)
    fill_ellipse(ctx, 0, 4, 160, 10, '#000000', 0.25)
    SS.box(ctx, -150, -150, 160, 110, c, 3)                                   # sidecar cabin
    SS.box(ctx, -160, -168, 180, 22, SS.shade(c, 0.7), 3)
    rect(ctx, -128, -136, 110, 54, '#2b2d42')
    fill_ellipse(ctx, -74, -112, 14, 16, '#c68642'); fill_ellipse(ctx, -74, -125, 14, 7, '#1a0f0a')
    text(ctx, 'TODA', -70, -60, 16, '#ffffff')
    line(ctx, 10, -60, 120, -60, 10, '#343a40'); line(ctx, 60, -60, 120, -130, 8, '#343a40')
    fill_rrect(ctx, 20, -90, 70, 30, 10, SS.shade(c, 0.8))
    fill_ellipse(ctx, 52, -150, 14, 16, '#a8744f'); fill_ellipse(ctx, 52, -160, 16, 12, '#f1faee')  # driver + helmet
    line(ctx, 52, -134, 52, -96, 10, '#457b9d'); line(ctx, 52, -124, 116, -128, 6, '#457b9d')
    if night:
        radial_glow(ctx, 160, -120, 110, '#fff3b0', 0.4)
    av_wheel(ctx, -70, 0, 28, t, 14); av_wheel(ctx, 30, 0, 28, t, 14); av_wheel(ctx, 128, 0, 28, t, 14)
    ctx.restore()


def _av_leg(ctx, top, a_up, bend, L1, L2, c, front=True, coat='#8b5a2b'):
    """Jointed horse leg: upper (forearm / gaskin) -> knee or hock -> cannon -> fetlock -> pastern -> hoof."""
    kx, ky = top[0] + L1 * math.sin(a_up), top[1] + L1 * math.cos(a_up)
    a2 = a_up + (-bend if front else bend * 0.6)
    fx, fy = kx + L2 * math.sin(a2), ky + L2 * math.cos(a2)
    a3 = a2 + (0.5 if front else 0.45)                     # pastern slopes forward
    px, py = fx + 11 * math.sin(a3), fy + 11 * math.cos(a3)
    ux, uy = math.cos(a_up), -math.sin(a_up)                     # perpendicular to the upper leg
    t0 = (top[0], top[1] - 26)
    ctx.new_path()
    ctx.move_to(t0[0] - 17 * ux, t0[1] - 17 * uy)
    ctx.curve_to(t0[0] - 18 * ux + 10 * math.sin(a_up), t0[1] + 22, kx - 9 * ux, ky - 18, kx - 7 * ux, ky - 7 * uy)
    ctx.line_to(kx + 7 * ux, ky + 7 * uy)
    ctx.curve_to(kx + 9 * ux, ky - 18, t0[0] + 18 * ux, t0[1] + 20, t0[0] + 17 * ux, t0[1] + 17 * uy)
    ctx.close_path(); col(ctx, coat); ctx.fill_preserve(); av_stroke(ctx, 2.2)
    line(ctx, kx, ky, fx, fy, 13, AV_INK); line(ctx, kx, ky, fx, fy, 9, c)
    fill_ellipse(ctx, kx, ky, 6.5, 6.5, c)                 # knee / hock joint
    line(ctx, fx, fy, px, py, 9, AV_INK); line(ctx, fx, fy, px, py, 6, c)
    fill_ellipse(ctx, fx, fy, 5.5, 5, c)                   # fetlock
    ctx.save(); ctx.translate(px, py); ctx.rotate(-a3 * 0.4)
    poly(ctx, [(-7, -2), (8, -3), (11, 7), (-8, 7)], '#2b1d12'); ctx.new_path()
    ctx.move_to(-7, -2); ctx.line_to(8, -3); ctx.line_to(11, 7); ctx.line_to(-8, 7); ctx.close_path(); av_stroke(ctx, 2)
    ctx.restore()


def av_horse(ctx, tr, coat='#8b5a2b', points='#3b2414', mane='#1c120b'):
    """Side-view kalesa pony (true anatomy, facing +x, ground y=0, withers ~-150): barrel, croup, arched neck,
    wedge head with muzzle, ears, mane + tail, bay points on the lower legs, white blaze, bridle, blinkers, collar.
    Diagonal trot: near-fore with far-hind, far-fore with near-hind; knees fold on the forward swing."""
    def leg(top, ph, front, c):
        sw = math.sin(ph); lift = max(0.0, math.cos(ph))
        _av_leg(ctx, top, (0.32 if front else -0.22) * sw + (0.0 if front else 0.12), (1.1 if front else 0.9) * lift, 46, 44, c, front,
                coat=coat if c == points else far)
    far = SS.shade(coat, 0.72)
    leg((300, -92), tr + PI, True, SS.shade(points, 0.8))       # far fore
    leg((168, -96), tr, False, SS.shade(points, 0.8))           # far hind
    leg((302, -96), tr, True, points)                           # near fore (tops tuck under the body)
    leg((166, -100), tr + PI, False, points)                    # near hind
    # tail
    sw = 6 * math.sin(tr * 0.5)
    ctx.new_path(); ctx.move_to(146, -136); ctx.curve_to(118 + sw, -128, 108 + sw, -90, 116 + sw * 1.5, -52)
    ctx.curve_to(124 + sw, -70, 134, -104, 152, -126); ctx.close_path(); col(ctx, mane); ctx.fill_preserve(); av_stroke(ctx, 2.5)
    # body: croup -> back -> withers -> crest -> poll -> head -> throat -> chest -> belly -> stifle -> buttock
    ctx.new_path()
    ctx.move_to(150, -140)
    ctx.curve_to(185, -152, 230, -140, 262, -146)              # back
    ctx.curve_to(285, -150, 300, -160, 312, -170)              # withers
    ctx.curve_to(330, -190, 342, -206, 356, -212)              # crest up to the poll
    ctx.curve_to(368, -212, 378, -200, 392, -180)              # forehead / face
    ctx.curve_to(400, -168, 404, -158, 398, -150)              # muzzle
    ctx.curve_to(390, -146, 376, -150, 366, -156)              # chin / jaw
    ctx.curve_to(352, -158, 344, -150, 336, -138)              # throat latch
    ctx.curve_to(330, -122, 326, -108, 318, -98)               # chest
    ctx.curve_to(300, -84, 270, -80, 240, -80)                 # girth / belly
    ctx.curve_to(210, -80, 186, -84, 172, -92)                 # flank / stifle
    ctx.curve_to(150, -100, 136, -112, 136, -124)              # gaskin / buttock
    ctx.curve_to(136, -132, 142, -138, 150, -140)
    ctx.close_path(); col(ctx, coat); ctx.fill_preserve(); av_stroke(ctx, 3)
    poly(ctx, [(186, -146), (250, -142), (240, -132), (192, -136)], '#ffffff', 0.12)      # sheen on the back
    ctx.new_path(); ctx.move_to(178, -112); ctx.curve_to(176, -126, 186, -134, 196, -132); av_stroke(ctx, 1.6, a=0.5)   # hip muscle
    ctx.new_path(); ctx.move_to(306, -128); ctx.curve_to(296, -112, 300, -100, 310, -96); av_stroke(ctx, 1.6, a=0.5)   # shoulder
    # head details: blaze, nostril, mouth, eye, ears
    poly(ctx, [(376, -205), (382, -204), (398, -162), (392, -160)], '#f1f1f1', 0.95)
    fill_ellipse(ctx, 396, -156, 3.2, 2.4, '#1a1a1a')
    ctx.new_path(); ctx.move_to(384, -149); ctx.line_to(396, -148); av_stroke(ctx, 1.6)
    fill_ellipse(ctx, 368, -192, 4.2, 3.6, '#1a1a1a'); fill_ellipse(ctx, 369.2, -193.2, 1.3, 1.3, '#ffffff')
    for ex_, a_ in ((350, 0.0), (358, 0.25)):
        ctx.save(); ctx.translate(ex_, -210); ctx.rotate(0.35 + a_ + 0.06 * math.sin(tr * 0.7))
        ctx.new_path(); ctx.move_to(-5, 0); ctx.curve_to(-6, -12, -1, -20, 1, -22); ctx.curve_to(4, -16, 6, -8, 5, 0); ctx.close_path()
        col(ctx, coat if a_ else far); ctx.fill_preserve(); av_stroke(ctx, 2); ctx.restore()
    # mane along the crest + forelock
    for k in range(9):
        u = k / 8; bx = 300 + 54 * u; by = -164 - 44 * u + 6 * u * u
        fl = 3 * math.sin(tr * 0.9 + k)
        poly(ctx, [(bx - 6, by + 2), (bx + 6, by - 3), (bx - 4 + fl, by + 15)], mane)
    poly(ctx, [(352, -210), (362, -210), (366, -196)], mane)
    # harness: bridle, blinker, red collar, breast strap
    ctx.new_path(); ctx.move_to(352, -206); ctx.line_to(372, -152); ctx.move_to(358, -186); ctx.line_to(396, -170); av_stroke(ctx, 2.2, '#5c3a1e')
    SS.box(ctx, 360, -198, 14, 11, '#1b1b1b', 1.5)
    ctx.new_path(); ctx.move_to(316, -168); ctx.curve_to(304, -146, 308, -116, 322, -104); ctx.set_line_width(9); col(ctx, '#c1121f'); ctx.stroke_preserve()
    ctx.set_line_width(2); col(ctx, AV_INK); ctx.stroke()
    fill_ellipse(ctx, 314, -136, 4, 4, '#ffd166')
    line(ctx, 300, -110, 322, -104, 4, '#5c3a1e')


def av_kalesa(ctx, x, y, t, flip=False, seed=0):
    """Horse-drawn kalesa, trotting (legs alternate, carriage rocks)."""
    s = 4.6 * ppm(y) / 520
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    if flip:
        ctx.scale(-1, 1)
    fill_ellipse(ctx, 40, 4, 260, 12, '#000000', 0.25)
    tr = t * 7 + seed
    av_horse(ctx, tr)
    rock = 3 * math.sin(tr * 2)
    ctx.save(); ctx.translate(0, rock)
    SS.box(ctx, -150, -170, 220, 90, '#9b2226', 3)
    poly(ctx, [(-170, -170), (-150, -250), (80, -250), (90, -170)], '#264653')
    fill_ellipse(ctx, 40, -200, 14, 16, '#a8744f'); fill_ellipse(ctx, 40, -214, 16, 8, '#212529')   # kutsero
    line(ctx, 60, -190, 372, -168, 2, '#3d2b1f')                               # reins to the bit
    line(ctx, 70, -120, 300, -110, 5, '#5c4033')                               # shaft to the harness
    ctx.restore()
    for wx in (-40,):
        av_oell(ctx, wx, -60, 62, 62, '#e9c46a', 4); fill_ellipse(ctx, wx, -60, 54, 54, '#3d2b1f', 0.0)
        for k in range(10):
            a = tr * 0.6 + k * PI / 5
            line(ctx, wx, -60, wx + 58 * math.cos(a), -60 + 58 * math.sin(a), 3, '#6b4f3a')
    ctx.restore()


def av_traffic(ctx, t, lanes, night=False):
    """lanes: dicts kind/every/off/speed/dir/y/pal. Each vehicle loops on its own schedule."""
    for k, L in enumerate(lanes):
        ph = (t - L.get('off', 0)) % L['every']
        sp = L['speed']; d = L.get('dir', 1)
        x = (-520 + ph * sp) if d > 0 else (W + 520 - ph * sp)
        if -560 < x < W + 560:
            kind = L['kind']
            if kind == 'jeep':
                av_jeepney(ctx, x, L['y'], t, L.get('pal', AV_JEEP[k % len(AV_JEEP)]), flip=d < 0, route=L.get('route', 'QUIAPO · DIVISORIA'), night=night, seed=k)
            elif kind == 'trike':
                av_tricycle(ctx, x, L['y'], t, L.get('c', '#e63946'), flip=d < 0, night=night, seed=k)
            elif kind == 'kalesa':
                av_kalesa(ctx, x, L['y'], t, flip=d < 0, seed=k)
            elif kind == 'car':
                SS.car(ctx, x, L.get('c', '#6c757d'), flip=d < 0, y=L['y'], s=4.5 * ppm(L['y']) / 392)


def av_pass_times(lanes, dur):
    """Local times when each vehicle crosses the centre (for car_pass / horn cues)."""
    out = []
    for L in lanes:
        dt = (540 + 520) / L['speed']; k = 0
        while L.get('off', 0) + k * L['every'] + dt < dur:
            out.append((round(L.get('off', 0) + k * L['every'] + dt, 2), L['kind'])); k += 1
    return sorted(out)


# ------------------------------------------------------------------ bystanders (ALL ANGLES, user 2026-12-11)
def av_bystanders(ctx, t, people):
    """people: list of (P, O, x, y, facing) standing still on the far sidewalk: back = window-shopping,
    front = waiting / looking at the camera side, hl/hr/sl/sr = chatting or watching the street."""
    safe = E.STYLE.get('safe', True); E.STYLE['safe'] = False
    for k, (P, O, x, y, f) in enumerate(people):
        draw_person(ctx, P, O, x, y, av_h(y), f, t, 'stand', 'neutral' if f == 'back' else 'happy', phase=k * 1.3)
    E.STYLE['safe'] = safe


# ------------------------------------------------------------------ pedestrians (real chibi bodies, walking)
def av_walkers(ctx, t, crowd, y0=1128, y1=1162, umbrellas=False):
    """crowd: list of (name, P, O). Far-sidewalk pedestrians walking left/right at true scale."""
    safe = E.STYLE.get('safe', True); E.STYLE['safe'] = False
    rnd = random.Random(8)
    for k, (nm, P, O) in enumerate(crowd):
        y = rnd.uniform(y0, y1); d = rnd.choice((-1, 1)); sp = 1.3 * ppm(y) * rnd.uniform(0.8, 1.15)
        span = W + 200
        x = ((rnd.uniform(0, span) + d * sp * t) % span) - 100
        h = av_h(y) * rnd.uniform(0.92, 1.05)
        draw_person(ctx, P, O, x, y, h, (('sr', 'r', 'hr') if d > 0 else ('sl', 'l', 'hl'))[k % 3], t, 'walk', 'neutral', phase=k * 0.7)
        if umbrellas:
            hx, hy = x + d * h * 0.08, y - h * 1.05
            line(ctx, hx, hy, hx, y - h * 0.55, 2, '#212529')
            ctx.new_path(); ctx.arc(hx, hy, h * 0.32, PI, 2 * PI); ctx.close_path()
            col(ctx, ('#e63946', '#1d3557', '#ffd60a', '#2a9d8f')[k % 4]); ctx.fill_preserve(); av_stroke(ctx, 2)
    E.STYLE['safe'] = safe


# ------------------------------------------------------------------ food props (drawn in the gripping hand)
def av_steam(ctx, t, x, y, w=60, n=5, a=0.35, hgt=200, s=1.0):
    for k in range(n):
        u = (t * 0.45 + k / n) % 1
        xx = x + (k - n / 2 + 0.5) * w / n + 14 * s * math.sin(t * 2 + k * 1.3) * u
        fill_ellipse(ctx, xx, y - u * hgt * s, (8 + u * 26) * s, (8 + u * 22) * s, '#ffffff', a * (1 - u))


def av_bowl(ctx, x, y, m, t, tilt=0.0, steam=True, full=True):
    """Pares bowl at (x, y) = rim centre; m = px per metre. White ceramic, blue rim, brown broth, beef, onions."""
    r = 0.075 * m
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt)
    ctx.new_path(); ctx.move_to(-r, 0); ctx.curve_to(-r, r * 1.05, r, r * 1.05, r, 0); ctx.close_path()
    col(ctx, '#f8f9fa'); ctx.fill_preserve(); av_stroke(ctx, max(1.2, 0.012 * m))
    line(ctx, -r * 0.92, r * 0.18, r * 0.92, r * 0.18, max(1, 0.008 * m), '#1d4ed8', 0.8)
    av_oell(ctx, 0, 0, r, r * 0.28, '#f8f9fa', max(1, 0.01 * m))
    if full:
        fill_ellipse(ctx, 0, 0.02 * r, r * 0.86, r * 0.2, '#6f3b1d')
        for dx in (-0.4, 0.15, 0.5):
            fill_ellipse(ctx, dx * r, 0, r * 0.2, r * 0.1, '#4a2511')
        for dx in (-0.1, 0.35):
            fill_ellipse(ctx, dx * r, -0.03 * r, r * 0.07, r * 0.04, '#52b788')
    ctx.restore()
    if steam and full:
        av_steam(ctx, t, x, y - r * 0.2, w=r * 1.2, n=3, a=0.28, hgt=0.3 * m, s=0.0025 * m)


def av_plate(ctx, x, y, m, t):
    """Plate of sinangag (garlic rice) with braised beef."""
    r = 0.12 * m
    av_oell(ctx, x, y, r, r * 0.26, '#f8f9fa', max(1, 0.01 * m))
    fill_ellipse(ctx, x - r * 0.25, y - r * 0.08, r * 0.45, r * 0.18, '#fff8e7')
    for k in range(6):
        fill_ellipse(ctx, x - r * 0.45 + k * r * 0.08, y - r * 0.16, r * 0.06, r * 0.04, '#e9c46a')
    fill_ellipse(ctx, x + r * 0.35, y - r * 0.05, r * 0.32, r * 0.12, '#5a2d12')


def av_spoon(ctx, hx, hy, tx, ty, m, food=True):
    line(ctx, hx, hy, tx, ty, max(1.5, 0.012 * m), '#adb5bd')
    av_oell(ctx, tx, ty, 0.018 * m, 0.011 * m, '#ced4da', max(1, 0.006 * m))
    if food:
        fill_ellipse(ctx, tx, ty - 0.004 * m, 0.012 * m, 0.006 * m, '#6f3b1d')


def av_fist(ctx, x, y, P, m, d=1, kind='grip', ang=0.0):
    """A real hand (user 2026-12-11 'fix the hand of the customer while eating'):
    grip    = fist around a spoon / ladle handle: knuckle row, curled finger lines, thumb on top
    support = open palm under a bowl / plate: palm + four fingers wrapping up the side, thumb over the rim"""
    lw = max(1, 0.008 * m); sk = P.skin; dk = SS.shade(sk, 0.72)
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(d, 1)
    if kind == 'support':
        av_oell(ctx, 0, 0.012 * m, 0.05 * m, 0.022 * m, sk, lw)                            # palm under the bowl
        for k in range(4):                                                                # fingers up the side
            fx = 0.03 * m + k * 0.004 * m
            av_oell(ctx, fx, -0.004 * m - k * 0.011 * m, 0.013 * m, 0.008 * m, sk, lw)
        av_oell(ctx, -0.018 * m, -0.022 * m, 0.022 * m, 0.008 * m, sk, lw)                 # thumb over the rim
    else:
        av_oell(ctx, 0, 0, 0.032 * m, 0.028 * m, sk, lw)                                   # fist
        for k in range(3):                                                                # curled finger creases
            yy = -0.012 * m + k * 0.011 * m
            line(ctx, 0.006 * m, yy, 0.028 * m, yy, max(1, 0.005 * m), dk)
        av_oell(ctx, -0.006 * m, -0.026 * m, 0.02 * m, 0.01 * m, sk, lw)                   # thumb on top
    ctx.restore()


def av_forearm(ctx, ex, ey, hx, hy, c, m):
    """Sleeve + wrist drawn in front of the chibi face when the hand comes up to the mouth."""
    line(ctx, ex, ey, hx, hy, 0.085 * m, AV_INK)
    line(ctx, ex, ey, hx, hy, 0.085 * m - max(2, 0.016 * m), c)


def _av_sleeve(P, O):
    if O.get('sleeves') == 'tank':
        return P.skin
    return O.get('jacket') or O.get('shirt') or P.skin


# ------------------------------------------------------------------ eaters + vendor (correct hand actions)
_AV_PROBE = {}


def _av_pts(ctx, key, P, O, x, y, h, face, t, ex):
    """Mouth + shoulder of this person (user space), measured once on an invisible surface."""
    if key not in _AV_PROBE:
        pr = cairo.Context(cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None)); pr.set_matrix(ctx.get_matrix())
        E.HEADPT.clear(); E.REACH.clear()
        draw_person(pr, P, O, x, y, h, face, 0.0, 'stand', ex)
        m_ = pr.device_to_user(*E.HEADPT['m']); s_ = pr.device_to_user(*E.HEADPT['sh'])
        _AV_PROBE[key] = (m_[0] - x, m_[1] - y, s_[0] - x, s_[1] - y)
    mx, my, sx, sy = _AV_PROBE[key]
    return (x + mx, y + my), (x + sx, y + sy)


def _av_ease(a, b, u):
    u = u * u * (3 - 2 * u)
    return a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u


def av_eater(ctx, t, key, P, O, x, y, face='r', style='bowl', phase=0.0):
    """A customer standing and eating pares.
    bowl : bowl held level at the chest (near hand), spoon scoops broth -> rises -> in the mouth (chewing) -> back
    plate: plate of sinangag + beef held at the chest, spoon carries rice to the mouth
    sip  : both hands lift the bowl to the lips and sip the hot broth, then lower it and blow on it."""
    h = av_h(y); m = ppm(y); d = 1 if face in ('r', 'hr', 'sr') else -1
    safe = E.STYLE.get('safe', True); E.STYLE['safe'] = False
    mouth, sh = _av_pts(ctx, key, P, O, x, y, h, face, t, 'happy')
    u = (t / 2.8 + phase) % 1.0
    chest = (sh[0] + d * 0.16 * m, sh[1] + 0.2 * m)
    talk = False
    if style in ('bowl', 'plate'):
        dip = (chest[0] - d * 0.01 * m, chest[1] - 0.02 * m)
        at_mouth = (mouth[0] + d * 0.05 * m, mouth[1] + 0.035 * m)
        if u < 0.22:
            sp = (dip[0] + 0.01 * m * math.sin(t * 9), dip[1])
        elif u < 0.4:
            sp = _av_ease(dip, at_mouth, (u - 0.22) / 0.18)
        elif u < 0.62:
            sp = at_mouth
        elif u < 0.8:
            sp = _av_ease(at_mouth, dip, (u - 0.62) / 0.18)
        else:
            sp = dip
        talk = 0.4 <= u < 0.92                                               # chewing
        spoon_hand = (sp[0] + d * 0.035 * m, sp[1] + 0.03 * m)
        hold_hand = (chest[0] + d * 0.05 * m, chest[1] + 0.02 * m)
        E.REACH.clear(); E.REACH[-d] = ctx.user_to_device(*hold_hand); E.REACH[d] = ctx.user_to_device(*spoon_hand)
        draw_person(ctx, P, O, x, y, h, face, t, 'stand', 'happy', talk=talk, phase=phase)
        E.REACH.clear()
        if style == 'bowl':
            av_bowl(ctx, chest[0], chest[1], m * AV_PROP, t, full=True)
        else:
            av_plate(ctx, chest[0], chest[1], m * AV_PROP, t)
        av_fist(ctx, hold_hand[0] - d * 0.02 * m, hold_hand[1] + 0.02 * m, P, m * 1.3, d=d, kind='support')
        food = 0.22 <= u < 0.5
        lift = clamp((chest[1] - sp[1]) / max(1.0, chest[1] - at_mouth[1]))        # 0 at the bowl, 1 at the mouth
        if lift > 0.15:                                                         # arm visibly in front of the face
            elb = (chest[0] + d * 0.16 * m, chest[1] + 0.06 * m)
            av_forearm(ctx, elb[0], elb[1], spoon_hand[0] + d * 0.02 * m, spoon_hand[1] + 0.02 * m, _av_sleeve(P, O), m)
        av_spoon(ctx, spoon_hand[0], spoon_hand[1], sp[0], sp[1], m * AV_PROP, food=food)
        av_fist(ctx, spoon_hand[0], spoon_hand[1], P, m * 1.25, d=d, kind='grip')
    else:                                                                    # sip
        low = chest; high = (mouth[0] + d * 0.06 * m, mouth[1] + 0.045 * m)
        if u < 0.25:
            c = _av_ease(low, high, u / 0.25); tilt = 0.0
        elif u < 0.55:
            c = high; tilt = -d * 0.35 * math.sin(min(1, (u - 0.25) / 0.1) * PI / 2)
        elif u < 0.75:
            c = _av_ease(high, low, (u - 0.55) / 0.2); tilt = 0.0
        else:
            c = low; tilt = 0.0
        r = 0.075 * m * AV_PROP
        L_, R_ = (c[0] - r * 0.95, c[1] + r * 0.35), (c[0] + r * 0.95, c[1] + r * 0.35)
        E.REACH.clear(); E.REACH[1] = ctx.user_to_device(*L_); E.REACH[-1] = ctx.user_to_device(*R_)
        draw_person(ctx, P, O, x, y, h, face, t, 'stand', 'happy', talk=(0.3 <= u < 0.5), phase=phase)
        E.REACH.clear()
        av_bowl(ctx, c[0], c[1], m * AV_PROP, t, tilt=tilt)
        if c[1] < low[1] - 0.05 * m:                                            # both forearms up in front
            for hx_, sd in ((L_[0], -1), (R_[0], 1)):
                av_forearm(ctx, hx_ + sd * 0.1 * m, low[1] + 0.08 * m, hx_, c[1] + r * 0.35, _av_sleeve(P, O), m)
        av_fist(ctx, L_[0], L_[1], P, m * 1.2, d=-1, kind='support'); av_fist(ctx, R_[0], R_[1], P, m * 1.2, d=1, kind='support')
        if u >= 0.8:                                                         # blowing on the hot broth
            for k in range(3):
                q = (t * 2 + k / 3) % 1
                fill_ellipse(ctx, mouth[0] + d * (0.04 + q * 0.12) * m, mouth[1] + q * 0.08 * m, 0.01 * m, 0.006 * m, '#ffffff', 0.5 * (1 - q))
    E.STYLE['safe'] = safe


# ------------------------------------------------------------------ the pares cart
def av_umbrella(ctx, t, cx, rim_y, R, pal=AV_UMB):
    """Big market umbrella: 8 panels alternating red/green/yellow/blue, scalloped valance, ribs, finial, gentle sway."""
    ry = R * 0.24; apex = (cx, rim_y - R * 0.42)
    sw = 0.025 * math.sin(t * 1.2)
    ctx.save(); ctx.translate(cx, rim_y - R * 0.42); ctx.rotate(sw); ctx.translate(-cx, -(rim_y - R * 0.42))
    av_oell(ctx, cx, rim_y, R, ry, '#3d2b1f', 3, 0.85)                       # shaded underside
    n = 8
    pts = [(cx + R * math.cos(k * 2 * PI / n + 0.2), rim_y + ry * math.sin(k * 2 * PI / n + 0.2)) for k in range(n + 1)]
    order = sorted(range(n), key=lambda k: math.sin((k + 0.5) * 2 * PI / n + 0.2))
    for k in order:                                                          # back panels first, front last
        a0, a1 = k * 2 * PI / n + 0.2, (k + 1) * 2 * PI / n + 0.2
        ctx.new_path(); ctx.move_to(*apex)
        for j in range(9):
            a = a0 + (a1 - a0) * j / 8
            ctx.line_to(cx + R * math.cos(a), rim_y + ry * math.sin(a))
        ctx.close_path()
        c = pal[k % len(pal)]
        front = math.sin((a0 + a1) / 2) > 0
        col(ctx, c if front else SS.shade(c, 0.78)); ctx.fill_preserve(); av_stroke(ctx, 2.5)
        if front:                                                            # sun highlight + scalloped valance
            mid = (a0 + a1) / 2
            poly(ctx, [apex, (cx + R * 0.7 * math.cos(mid - 0.12), rim_y + ry * 0.7 * math.sin(mid - 0.12)),
                       (cx + R * 0.7 * math.cos(mid + 0.05), rim_y + ry * 0.7 * math.sin(mid + 0.05))], '#ffffff', 0.18)
            for j in range(3):
                a = a0 + (a1 - a0) * (j + 0.5) / 3
                px, py = cx + R * math.cos(a), rim_y + ry * math.sin(a)
                flut = 2 * math.sin(t * 4 + k + j)
                ctx.new_path(); ctx.arc(px, py + flut, R * 0.07, 0, PI); ctx.close_path()
                col(ctx, c); ctx.fill_preserve(); av_stroke(ctx, 1.5)
    fill_ellipse(ctx, apex[0], apex[1] - 6, 9, 9, '#ffd166'); line(ctx, apex[0], apex[1] - 6, apex[0], apex[1] - 26, 4, '#adb5bd')
    ctx.restore()


def av_pares_cart(ctx, t, x, y, night=False, sign='PARES', price='₱50', pal=AV_UMB, vendor=None):
    """Detailed pares cart at real scale, standing on the plaza at floor y (cart centre x).
    Big umbrella, steel counter, big kaldero boiling on a gas burner (bubbles, beef, steam), glass rice case,
    stacked bowls, toyo/chili/calamansi, LPG tank, wheels, push handle, painted sign. vendor = (key, P, O) ladling."""
    m0 = ppm(y); m = m0
    # FOOD CART SCALE (user 2026-12-11): the counter sits at an adult chibi's chest, the vendor's head shows above it
    if vendor:
        _vy = y - 0.06 * m0; _vh = av_h(_vy)
        _mo, _sh = _av_pts(ctx, vendor[0], vendor[1], vendor[2], x, _vy, _vh, 'front', t, 'happy')
        m = max(0.3, (y - (_sh[1] + 0.07 * _vh)) / 1.0 / m0) * m0
    else:
        _vh = av_h(y); m = 0.42 * _vh
    X = lambda v: x + v * m
    Y = lambda v: y - v * m
    av_umbrella_pole = (X(0.05), Y(2.25))
    _ptop = y - 1.3 * av_h(y)
    line(ctx, av_umbrella_pole[0], Y(0.95), av_umbrella_pole[0], _ptop, 0.05 * m0, AV_INK)
    line(ctx, av_umbrella_pole[0], Y(0.95), av_umbrella_pole[0], _ptop, 0.03 * m0, '#adb5bd')
    pot_x = X(-0.5)
    # vendor behind the cart: ladle goes pot -> over the bowl he holds -> pours -> back
    if vendor:
        key, P, O = vendor
        vy = y - 0.06 * m0; vh = av_h(vy)
        safe = E.STYLE.get('safe', True); E.STYLE['safe'] = False
        mouth, sh = _av_pts(ctx, key, P, O, X(0.05), vy, vh, 'front', t, 'happy')
        u = (t / 3.2) % 1.0
        pot_pt = (pot_x + 0.04 * m, Y(1.28)); bowl_pt = (X(0.28), Y(1.16))
        if u < 0.35:
            lp = (pot_pt[0] + 0.05 * m * math.sin(t * 5), pot_pt[1]); tilt = 0.0
        elif u < 0.55:
            lp = _av_ease(pot_pt, (bowl_pt[0] - 0.04 * m, bowl_pt[1] - 0.12 * m), (u - 0.35) / 0.2); tilt = 0.0
        elif u < 0.75:
            lp = (bowl_pt[0] - 0.04 * m, bowl_pt[1] - 0.12 * m); tilt = 0.9 * math.sin(min(1, (u - 0.55) / 0.1) * PI / 2)
        else:
            lp = _av_ease((bowl_pt[0] - 0.04 * m, bowl_pt[1] - 0.12 * m), pot_pt, (u - 0.75) / 0.25); tilt = 0.0
        ladle_hand = (lp[0], lp[1] - 0.32 * m)
        hold_hand = (bowl_pt[0] + 0.07 * m, bowl_pt[1] + 0.02 * m)
        E.REACH.clear(); E.REACH[1] = ctx.user_to_device(*ladle_hand); E.REACH[-1] = ctx.user_to_device(*hold_hand)
        draw_person(ctx, P, O, X(0.05), vy, vh, 'front', t, 'stand', 'happy', phase=0.3)
        E.REACH.clear(); E.STYLE['safe'] = safe
    # ---- cart body
    for wx in (-0.55, 0.55):
        av_wheel(ctx, X(wx), Y(0.22), 0.22 * m, 0, 0)
    SS.box(ctx, X(-0.85), Y(0.95), 1.7 * m, 0.62 * m, '#c1121f', 2.5)        # painted side panel
    SS.box(ctx, X(-0.85), Y(0.95), 1.7 * m, 0.1 * m, '#ced4da', 2.5)         # steel lip
    text(ctx, sign, X(-0.2), Y(0.62), int(0.2 * m), '#ffd166', outline=AV_INK, ow=max(2, int(0.02 * m)))
    text(ctx, price, X(0.55), Y(0.62), int(0.14 * m), '#ffffff', outline=AV_INK, ow=max(2, int(0.015 * m)))
    text(ctx, 'MAMI · SINANGAG', X(0.0), Y(0.42), int(0.075 * m), '#fefae0')
    SS.box(ctx, X(-0.8), Y(0.33), 1.6 * m, 0.05 * m, '#6c757d', 2)           # lower shelf
    av_oell(ctx, X(-0.45), Y(0.2), 0.12 * m, 0.16 * m, '#e63946', 2)         # LPG tank
    line(ctx, X(0.85), Y(0.8), X(1.05), Y(1.0), 0.03 * m, '#495057')         # push handle
    line(ctx, X(-0.8), Y(0.33), X(-0.85), Y(0.0), 0.025 * m, '#495057')      # stand leg
    SS.box(ctx, X(-0.92), Y(1.0), 1.84 * m, 0.06 * m, '#dee2e6', 2.5)       # counter top
    # ---- gas burner + big kaldero, boiling
    for k in range(7):
        fx = pot_x + (k - 3) * 0.05 * m
        fh = (0.03 + 0.02 * abs(math.sin(t * 15 + k))) * m
        poly(ctx, [(fx - 0.015 * m, Y(1.0)), (fx, Y(1.0) - fh), (fx + 0.015 * m, Y(1.0))], '#4cc9f0', 0.9)
    pw, ph_ = 0.27 * m, 0.27 * m
    SS.box(ctx, pot_x - pw, Y(1.04) - ph_, 2 * pw, ph_, '#adb5bd', 2.5)
    rect(ctx, pot_x - pw + 4, Y(1.04) - ph_ + 4, 0.06 * m, ph_ - 8, '#ffffff', 0.35)
    for sx in (-1, 1):
        SS.box(ctx, pot_x + sx * pw - (0.07 * m if sx < 0 else 0), Y(1.04) - ph_ * 0.75, 0.07 * m, 0.04 * m, '#6c757d', 2)
    rim_y = Y(1.04) - ph_
    av_oell(ctx, pot_x, rim_y, pw, 0.07 * m, '#ced4da', 2.5)
    fill_ellipse(ctx, pot_x, rim_y + 0.01 * m, pw * 0.88, 0.055 * m, '#6f3b1d')
    for k in range(5):                                                       # beef chunks bobbing in the broth
        fill_ellipse(ctx, pot_x + (k - 2) * 0.1 * m, rim_y + 0.01 * m + 0.006 * m * math.sin(t * 6 + k), 0.04 * m, 0.016 * m, '#4a2511')
    for k in range(9):                                                       # boiling bubbles pop
        q = (t * 1.8 + k * 0.37) % 1
        bx = pot_x + ((k * 0.211) % 1 - 0.5) * 1.6 * pw
        av_oell(ctx, bx, rim_y + 0.01 * m, (0.006 + 0.016 * q) * m, (0.004 + 0.01 * q) * m, '#8a4b25', 1, 0.9 * (1 - q))
    av_steam(ctx, t, pot_x, rim_y, w=1.6 * pw, n=7, a=0.4 if not night else 0.3, hgt=0.8 * m, s=0.0065 * m)
    poly(ctx, [(pot_x + pw * 0.85, rim_y + 2), (pot_x + pw * 1.05, rim_y - 0.25 * m), (pot_x + pw * 1.25, rim_y - 0.24 * m),
               (pot_x + pw * 1.05, rim_y + 4)], '#ced4da')                   # lid leaning on the pot
    if vendor:                                                               # the ladle in the vendor's hand
        cup = (lp[0], lp[1])
        line(ctx, ladle_hand[0], ladle_hand[1], cup[0], cup[1], 0.02 * m, '#6c757d')
        ctx.save(); ctx.translate(*cup); ctx.rotate(tilt)
        av_oell(ctx, 0, 0, 0.05 * m, 0.03 * m, '#adb5bd', 2)
        ctx.restore()
        if 0.6 <= u < 0.75:                                                  # broth pouring into the bowl
            line(ctx, cup[0] + 0.03 * m, cup[1] + 0.01 * m, bowl_pt[0], bowl_pt[1], 0.015 * m, '#6f3b1d', 0.85)
        av_fist(ctx, ladle_hand[0], ladle_hand[1], P, m0 * 1.2, d=-1, kind='grip')
        av_bowl(ctx, bowl_pt[0], bowl_pt[1], m * AV_PROP, t, full=u > 0.62 or u < 0.2)
        av_fist(ctx, hold_hand[0], hold_hand[1], P, m0 * 1.2, d=1, kind='support')
    # ---- glass rice case, bowls, condiments
    SS.box(ctx, X(0.5), Y(1.26), 0.36 * m, 0.24 * m, '#e7f5ff', 2.5)
    rect(ctx, X(0.5) + 3, Y(1.26) + 3, 0.36 * m - 6, 0.24 * m - 6, '#bde0fe', 0.35)
    fill_ellipse(ctx, X(0.68), Y(1.08), 0.14 * m, 0.05 * m, '#fff8e7')         # sinangag tray
    for k in range(6):
        fill_ellipse(ctx, X(0.58) + k * 0.04 * m, Y(1.1), 0.012 * m, 0.008 * m, '#e9c46a')
    av_steam(ctx, t + 1.3, X(0.68), Y(1.26), w=0.2 * m, n=3, a=0.2, hgt=0.25 * m, s=0.004 * m)
    for k in range(4):                                                       # stacked bowls
        av_oell(ctx, X(-0.86), Y(1.04) - k * 0.035 * m, 0.08 * m, 0.022 * m, '#f8f9fa', 1.5)
        line(ctx, X(-0.93), Y(1.04) - k * 0.035 * m + 0.01 * m, X(-0.79), Y(1.04) - k * 0.035 * m + 0.01 * m, 1.5, '#1d4ed8', 0.7)
    for k, (bc, bh) in enumerate((('#3d1f0f', 0.2), ('#c1121f', 0.15), ('#f1faee', 0.12))):   # toyo, chili, vinegar
        SS.box(ctx, X(0.82) + k * 0.05 * m, Y(1.0) - bh * m, 0.035 * m, bh * m, bc, 1.5)
    av_oell(ctx, X(0.3), Y(1.04), 0.07 * m, 0.025 * m, '#f8f9fa', 1.5)       # calamansi dish
    for k in range(3):
        fill_ellipse(ctx, X(0.28) + k * 0.025 * m, Y(1.055), 0.012 * m, 0.012 * m, '#52b788')
    # ---- umbrella on top, banner, night bulb
    _R = 1.05 * m0 if vendor else 1.3 * m
    _rim = min(Y(2.35), (y - 1.12 * _vh - _R * 0.3)) if vendor else Y(2.35)
    av_umbrella(ctx, t, av_umbrella_pole[0], _rim, _R, pal)
    if night:
        bx, by = av_umbrella_pole[0] + 0.25 * m, Y(2.05)
        line(ctx, bx, Y(2.3), bx, by, 1.5, '#212529')
        fill_ellipse(ctx, bx, by, 0.035 * m, 0.045 * m, '#fff3b0'); radial_glow(ctx, bx, by, 1.3 * m, '#ffe8a3', 0.35)


# ================================================================== STREET ANIMALS (user 2026-12-11: "all kinds of common
# animals, depends on the environment"). Accurate side-view cartoons (true anatomy), outlined like pets.py.
# Needs pets.py exec'd first (_oe, _PO, draw_cat). Scale helpers take real size in metres via ppm(y).
AV_ASPIN = [dict(fur='#c68b59', dark='#8a5a33', belly='#f1d3a8'),      # classic brown aspin
            dict(fur='#2b2b2b', dark='#151515', belly='#6b6b6b'),      # black
            dict(fur='#efe2c4', dark='#b89b6a', belly='#fffaf0'),      # cream
            dict(fur='#8a6a4d', dark='#4a3626', belly='#d9b98c')]      # brindle-brown
AV_STRAYCAT = [dict(kind='cat', fur='#9a8f84', belly='#d8d0c6', eye='#b5e48c', stripes='#5c544c'),   # gray tabby
               dict(kind='cat', fur='#f8f9fa', belly='#ffffff', eye='#ffd60a', stripes='#f28c28'),   # white + orange patches
               dict(kind='cat', fur='#3a3a3a', belly='#f1f1f1', eye='#7cb518', stripes=None)]        # tuxedo


def av_aspin(ctx, D, x, y, s, face, t, mode='walk'):
    """Aspin (Filipino street dog), side view, ~95 units tall. mode: walk / trot / sit / beg / sniff / sleep."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 if face > 0 else -1), s)
    f, dk, bl = D['fur'], D['dark'], D['belly']
    if mode == 'sleep':
        br = 1 + 0.03 * math.sin(t * 2.2)
        ctx.save(); ctx.scale(1, br); _oe(ctx, 0, -16, 40, 16, f); ctx.restore()
        _oe(ctx, 34, -12, 14, 10, f); _oe(ctx, 46, -9, 8, 5, f); fill_ellipse(ctx, 53, -10, 2.6, 2.2, '#111111')
        poly(ctx, [(28, -20), (26, -32), (36, -22)], dk)
        line(ctx, 33, -13, 39, -13, 1.6, '#111111')
        ctx.set_line_width(6); col(ctx, f); ctx.move_to(-38, -14); ctx.curve_to(-46, -2, -20, 4, 0, -2); ctx.stroke()
        for k in range(3):
            ph = (t * 0.45 + k / 3) % 1
            text(ctx, 'z', 52 + 14 * ph, -30 - 28 * ph, 12, '#333333' if f != '#2b2b2b' else '#cccccc')
        ctx.restore(); return
    wag = math.sin(t * (12 if mode in ('beg', 'sit') else 7)) * (0.5 if mode in ('beg', 'sit') else 0.3)
    if mode in ('sit', 'beg'):
        # tail sweeping the ground
        ctx.set_line_width(8); col(ctx, _PO); ctx.move_to(-14, -8); ctx.curve_to(-30, -6, -40, -14 + 10 * wag, -44, -26 + 14 * wag); ctx.stroke()
        ctx.set_line_width(6); col(ctx, f); ctx.move_to(-14, -8); ctx.curve_to(-30, -6, -40, -14 + 10 * wag, -44, -26 + 14 * wag); ctx.stroke()
        _oe(ctx, -4, -24, 22, 22, f)                                    # haunch
        _oe(ctx, -12, -4, 14, 5, f)                                     # hind paw
        _oe(ctx, 12, -48, 15, 26, f); fill_ellipse(ctx, 18, -46, 8, 18, bl)   # upright chest
        for dx in (10, 20):                                             # straight front legs
            line(ctx, dx, -34, dx, -2, 8, _PO); line(ctx, dx, -34, dx, -2, 6, f); _oe(ctx, dx + 2, -2, 5, 3, f)
        hx, hy = 22, -80 - (3 * abs(math.sin(t * 3)) if mode == 'beg' else 0)
        tilt = -0.25 if mode == 'beg' else 0.0
    else:
        trot = mode == 'trot'
        sp = 11 if trot else 7
        tl = (-40, -44)
        ctx.set_line_width(8); col(ctx, _PO)
        ctx.move_to(*tl); ctx.curve_to(-52, -58, -46 + 8 * wag, -80, -32 + 10 * wag, -76); ctx.stroke()      # curled-up tail
        ctx.set_line_width(6); col(ctx, f)
        ctx.move_to(*tl); ctx.curve_to(-52, -58, -46 + 8 * wag, -80, -32 + 10 * wag, -76); ctx.stroke()
        for k, dx in enumerate((-30, -20, 22, 32)):
            sw = math.sin(t * sp + k * PI + (PI / 2 if k > 1 else 0)) * (9 if trot else 6)
            c_ = dk if k in (0, 2) else f
            line(ctx, dx, -36, dx + sw, -2, 9, _PO); line(ctx, dx, -36, dx + sw, -2, 7, c_)
            _oe(ctx, dx + sw + 2, -2, 5, 3, c_)
        bob = abs(math.sin(t * sp)) * (2.5 if trot else 1.2)
        ctx.translate(0, -bob)
        _oe(ctx, 0, -44, 42, 16, f)                                     # lean body
        fill_ellipse(ctx, 4, -34, 30, 5, bl)
        _oe(ctx, 32, -50, 14, 17, f)                                    # chest
        sniff = mode == 'sniff'
        hx, hy = (52, -30 + 2 * math.sin(t * 9)) if sniff else (48, -70)
        tilt = 0.5 if sniff else 0.0
    # head: skull, long muzzle, black nose, semi-erect ears with folded tips
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(tilt)
    poly(ctx, [(-8, -8), (-10, -27), (2, -12)], _PO); poly(ctx, [(-7, -9), (-9, -24), (0, -12)], dk)
    poly(ctx, [(-10, -27), (-4, -24), (-6, -20)], dk)
    _oe(ctx, 0, 0, 15, 13, f)
    _oe(ctx, 15, 4, 11, 7, f); fill_ellipse(ctx, 14, 8, 8, 3, bl)
    fill_ellipse(ctx, 25, 2, 3.6, 3, '#111111'); fill_ellipse(ctx, 24.2, 1, 1, 0.8, '#ffffff', 0.7)
    poly(ctx, [(4, -9), (3, -24), (12, -10)], _PO); poly(ctx, [(5, -10), (4, -21), (11, -10)], f)
    poly(ctx, [(3, -24), (9, -20), (7, -17)], dk)                        # folded ear tip
    fill_ellipse(ctx, 5, -3, 2.8, 3.2, '#2b1a10'); fill_ellipse(ctx, 5.8, -4.2, 0.9, 0.9, '#ffffff')
    line(ctx, 15, 10, 23, 9, 1.4, '#3a2a20')
    if mode == 'beg':                                                    # little panting tongue
        fill_ellipse(ctx, 20, 12 + abs(math.sin(t * 6)) * 1.5, 3, 4, '#ff7b9c')
    ctx.restore()
    ctx.restore()


def av_pigeon(ctx, x, y, s, face, t, ph=0.0, c=('#8d99ae', '#5c677d')):
    """Rock pigeon pecking / strutting. ~34 units long."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 if face > 0 else -1), s)
    cyc = (t * 0.9 + ph) % 1.0
    peck = max(0.0, math.sin(cyc * 2 * PI)) if cyc < 0.5 else 0.0
    step = math.sin(t * 8 + ph * 6) * 2 if cyc >= 0.5 else 0.0
    for dx in (-2, 3):
        line(ctx, dx, -8, dx + step * (1 if dx > 0 else -1), 0, 2.2, '#d1495b')
    poly(ctx, [(-14, -14), (-24, -10), (-22, -16)], c[1])               # tail
    _oe(ctx, 0, -14, 14, 9, c[0], 1.2)
    fill_ellipse(ctx, -2, -16, 9, 5, c[1])                               # folded wing
    for k in range(2):
        line(ctx, -8 + k * 5, -16, -2 + k * 5, -15, 1.6, '#3d405b')      # wing bars
    hx, hy = 10 + 5 * peck, -24 + 14 * peck
    _oe(ctx, 6 + 2 * peck, -20 + 6 * peck, 6, 7, '#6a7f8f', 1.0)          # neck
    fill_ellipse(ctx, 6 + 2 * peck, -19 + 6 * peck, 4, 4, '#5a9e6f', 0.8)  # iridescent green
    fill_ellipse(ctx, 7 + 2 * peck, -17 + 6 * peck, 3, 3, '#8e5ea2', 0.7)  # purple sheen
    _oe(ctx, hx, hy, 5.5, 5, c[0], 1.0)
    poly(ctx, [(hx + 4, hy - 1), (hx + 9, hy + 0.5), (hx + 4, hy + 1.5)], '#3d3d3d')
    fill_ellipse(ctx, hx + 1.5, hy - 1.5, 1.4, 1.4, '#e85d04'); fill_ellipse(ctx, hx + 1.5, hy - 1.5, 0.6, 0.6, '#111111')
    ctx.restore()


def av_chicken(ctx, x, y, s, face, t, ph=0.0, rooster=False, c=None):
    """Native manok: hen (brown) or rooster (red-orange hackles, green-black sickle tail). ~60 units tall.
    Pecks the ground, scratches; the rooster lifts his head and crows now and then."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 if face > 0 else -1), s)
    body = c or ('#b5651d' if rooster else '#a0522d')
    cyc = (t * 0.55 + ph) % 1.0
    crow = rooster and 0.70 < cyc < 0.86
    peck = 0.0 if crow else (max(0.0, math.sin(cyc * 4 * PI)) if cyc < 0.5 else 0.0)
    scr = math.sin(t * 10 + ph) * 3 if 0.5 <= cyc < 0.7 else 0.0
    for dx, k in ((-4, 1), (5, -1)):
        line(ctx, dx, -16, dx + scr * k, 0, 3, '#e9b949'); line(ctx, dx + scr * k, 0, dx + scr * k + 5, 1, 2, '#e9b949')
    if rooster:                                                          # sickle tail feathers
        for k, cc in enumerate(('#0b3d2e', '#1b1b1b', '#14532d', '#0b3d2e')):
            ctx.set_line_width(5 - k * 0.6); col(ctx, cc)
            ctx.move_to(-14, -26); ctx.curve_to(-30, -50 - k * 6, -46, -44 - k * 4, -44 + k * 3, -20 + k * 3); ctx.stroke()
    else:
        poly(ctx, [(-14, -22), (-30, -40), (-26, -22), (-30, -30), (-18, -18)], shade(body, 0.8))
    _oe(ctx, 0, -24, 18, 14, body, 1.4)
    fill_ellipse(ctx, -2, -24, 11, 7, shade(body, 0.8))                  # wing
    for k in range(3):
        line(ctx, -9 + k * 4, -22, -3 + k * 4, -20, 1.2, shade(body, 0.6))
    nx, ny = (14 + 10 * peck, -36 + 22 * peck) if not crow else (18, -46)
    ctx.set_line_width(9); col(ctx, '#d97706' if rooster else body)
    ctx.move_to(8, -28); ctx.line_to(nx - 2, ny + 4); ctx.stroke()      # neck (hackles)
    _oe(ctx, nx, ny, 6.5, 6, '#e07a1f' if rooster else body, 1.0)
    cr = 1.4 if rooster else 0.8                                         # comb + wattle
    for k in range(3):
        fill_ellipse(ctx, nx - 3 + k * 3, ny - 6 - 2 * cr, 2.2 * cr, 3 * cr, '#d00000')
    fill_ellipse(ctx, nx + 4, ny + 6, 2 * cr, 3 * cr, '#d00000')
    if crow:
        poly(ctx, [(nx + 5, ny - 2), (nx + 13, ny - 5), (nx + 6, ny)], '#f2c14e')
        poly(ctx, [(nx + 5, ny + 1), (nx + 12, ny + 4), (nx + 6, ny - 0.5)], '#f2c14e')
        q = (cyc - 0.70) / 0.16
        text(ctx, 'KUKUTILAOK!', nx + 40, ny - 18 - 6 * q, 13, '#ffffff', outline='#7f1d1d', ow=3, a=min(1, 3 * (1 - q)))
    else:
        poly(ctx, [(nx + 5, ny - 1), (nx + 11, ny + 1), (nx + 5, ny + 2)], '#f2c14e')
    fill_ellipse(ctx, nx + 1.5, ny - 1.5, 1.4, 1.4, '#111111')
    ctx.restore()


def av_moths(ctx, t, x, y, n=5, r=26):
    """Moths fluttering around a lit street lamp at night."""
    for k in range(n):
        a = t * (2.2 + k * 0.37) + k * 1.9
        mx, my = x + math.cos(a) * r * (0.7 + 0.3 * math.sin(t + k)), y + math.sin(a * 1.3) * r * 0.6
        fl = abs(math.sin(t * 30 + k))
        fill_ellipse(ctx, mx - 3 * fl, my, 3 * fl + 0.5, 2.2, '#f1e3c8', 0.85)
        fill_ellipse(ctx, mx + 3 * fl, my, 3 * fl + 0.5, 2.2, '#f1e3c8', 0.85)


def _av_sc(y, metres, units):
    return metres * ppm(y) / units


def av_wander(t, x0, x1, speed, ph=0.0, rest=0.45):
    """Back-and-forth stroll between x0..x1 with pauses. Returns (x, face, moving)."""
    L = abs(x1 - x0); T = 2 * L / max(1e-3, speed) * (1 + rest)
    q = ((t + ph * T) % T) / T
    leg = 1 / (2 * (1 + rest))
    if q < leg:
        return x0 + (x1 - x0) * q / leg, (1 if x1 > x0 else -1), True
    if q < 0.5:
        return x1, (1 if x1 > x0 else -1), False
    if q < 0.5 + leg:
        return x1 + (x0 - x1) * (q - 0.5) / leg, (-1 if x1 > x0 else 1), True
    return x0, (-1 if x1 > x0 else 1), False


def av_pigeon_flock(ctx, t, xs, y, seed=3):
    rnd = random.Random(seed)
    for k, bx in enumerate(xs):
        yy = y + rnd.uniform(-14, 14); s = _av_sc(yy, 0.32, 34)
        x = bx + math.sin(t * 0.4 + k) * 14
        av_pigeon(ctx, x, yy, s, 1 if math.sin(t * 0.3 + k * 2) > 0 else -1, t, ph=k * 0.27,
                  c=(('#8d99ae', '#5c677d'), ('#adb5bd', '#6c757d'), ('#6c757d', '#343a40'), ('#e9ecef', '#adb5bd'))[k % 4])

# detailed + correct animals override the simple ones above (user 2026-12-11)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else _HERE, 'andingtv_animals.py')).read())
AV_STRAYCAT = [dict(kind='cat', fur='#9a8f84', belly='#e6dfd6', eye='#b5e48c', stripes='#5c544c'),          # gray tabby
               dict(kind='cat', fur='#f8f9fa', belly='#ffffff', eye='#ffd60a', stripes=None, patch='#e8892c'),   # white + orange (calico-ish)
               dict(kind='cat', fur='#3a3a3a', belly='#f1f1f1', eye='#9ef01a', stripes=None)]                    # tuxedo
# detailed tube neon signs (user 2026-12-11: "add some neon sign")
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else _HERE, 'andingtv_neon.py')).read())
# real Manila street details from the user's reference photo (user 2026-12-11)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else _HERE, 'andingtv_streetlife.py')).read())

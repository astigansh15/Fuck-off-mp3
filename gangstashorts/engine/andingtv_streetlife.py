# REAL MANILA STREET DETAILS (user 2026-12-11, from a reference photo of a Philippine side street:
# "can you add some details that is not there in my environment"). exec'd at the end of andingtv_env.py.
# Spaghetti cable bundles + slack coils, concrete poles with stencils / striped base / cobra-head streetlight,
# padyak pedicabs with painted names and plastic rain covers, barangay welcome board, painted tin ad sign,
# rusty yero awnings, unfinished hollow-block top floors with rebar + water tanks + dish antennas,
# fiesta tarpaulin, monobloc tambayan, cracked/patched asphalt with puddles and a manhole.
# All names and products are invented (no real brands, no real officials).

_WIRE = ('#151515', '#1f1f1f', '#2b2b2b', '#151515', '#3a3a3a', '#1f1f1f', '#7a1c1c', '#b08900', '#1d4e89', '#4a5a2a')


def av_cable_bundle(ctx, t, xa, ya, xb, yb, s, n=9, spread=7, seed=0, sway=4):
    """A sagging spaghetti bundle of n cables, loosely zip-tied, swaying slightly."""
    rnd = random.Random(seed)
    sw = sway * math.sin(t * 0.7 + seed)
    for i in range(n):
        dy0 = rnd.uniform(-spread, spread); dy1 = rnd.uniform(-spread, spread)
        si = s + sw + rnd.uniform(-spread, spread) * 1.4
        av_sag(ctx, xa, ya + dy0, xb, yb + dy1, si, rnd.choice((1.4, 1.8, 2.2, 2.6)), rnd.choice(_WIRE), 0.95)
    for k in range(1, 8):                                               # zip ties / tape wraps
        u = k / 8 + rnd.uniform(-0.03, 0.03)
        px, py = av_sag_pt(xa, ya, xb, yb, s + sw, u)
        line(ctx, px, py - spread - 3, px + 2, py + spread + 3, 3, '#0d0d0d', 0.9)


def av_cable_coil(ctx, x, y, r=24, n=5, seed=0):
    """Slack loop of spare cable coiled and hung on the pole."""
    rnd = random.Random(seed)
    for k in range(n):
        ctx.new_path(); ctx.save(); ctx.translate(x + rnd.uniform(-3, 3), y + k * 3); ctx.scale(1, 1.35)
        ctx.arc(0, 0, r + rnd.uniform(-3, 3), 0, 2 * PI); ctx.restore()
        av_stroke(ctx, 2.2, rnd.choice(_WIRE[:6]), 0.95)
    fill_rrect(ctx, x - 6, y - r * 1.35 - 4, 12, 8, 2, '#0d0d0d')


def av_concrete_pole(ctx, t, x, base=1166, top=250, num='411', night=False, lamp_dir=1, flyers=True, seed=0):
    """Tapered concrete Meralco-style pole (generic, no logo): crossarms + insulators, transformer cans, cobra-head
    streetlight, stencilled number plate, red/white painted base, stapled flyers, junction box, slack coil."""
    wb, wt = 26, 15
    poly(ctx, [(x - wb / 2, base), (x - wt / 2, top), (x + wt / 2, top), (x + wb / 2, base)], '#a9a59c')
    poly(ctx, [(x + wb / 2 - 7, base), (x + wt / 2 - 4, top), (x + wt / 2, top), (x + wb / 2, base)], '#8c887f')   # shade side
    ctx.new_path(); ctx.move_to(x - wb / 2, base); ctx.line_to(x - wt / 2, top); ctx.line_to(x + wt / 2, top); ctx.line_to(x + wb / 2, base)
    av_stroke(ctx, 1.6, AV_INK, 0.9)
    rnd = random.Random(seed)
    for k in range(6):                                                  # weather stains
        yy = rnd.uniform(top + 40, base - 200)
        line(ctx, x - 4 + rnd.uniform(-3, 3), yy, x - 3, yy + rnd.uniform(30, 70), 2, '#6f6b63', 0.35)
    for k in range(5):                                                  # red / white painted base bands
        yb = base - 30 - k * 24
        rect(ctx, x - wb / 2 + 0.5, yb, wb - 1, 12, '#c1121f' if k % 2 == 0 else '#f8f9fa', 0.95)
    for k, yy in enumerate((top + 14, top + 46)):                       # crossarms + insulators
        fill_rrect(ctx, x - 70, yy - 5, 140, 10, 2, '#6b6b6b')
        for dx in (-62, -30, 30, 62):
            fill_rrect(ctx, x + dx - 4, yy - 16, 8, 12, 2, '#e9ecef'); line(ctx, x + dx, yy - 16, x + dx, yy - 22, 2, '#151515')
    for k, dx in enumerate((-30, 30)):                                  # transformer cans
        SS.box(ctx, x + dx - 17, top + 70, 34, 52, '#8d99ae', 2)
        rect(ctx, x + dx - 17, top + 70, 34, 6, '#6c757d')
        for j in range(3):
            line(ctx, x + dx - 12 + j * 8, top + 82, x + dx - 12 + j * 8, top + 114, 1.4, '#5c677d', 0.8)
    ax = x + lamp_dir * 95                                              # cobra-head streetlight
    ctx.new_path(); ctx.move_to(x, top + 150); ctx.curve_to(x + lamp_dir * 40, top + 120, ax - lamp_dir * 30, top + 118, ax, top + 124)
    av_stroke(ctx, 4, '#6b6b6b')
    ctx.save(); ctx.translate(ax, top + 126); ctx.scale(lamp_dir, 1)
    poly(ctx, [(-8, -8), (30, -8), (36, 2), (-6, 4)], '#b7b7b7'); rect(ctx, -2, 3, 30, 4, '#fff3b0' if night else '#e9ecef')
    ctx.restore()
    if night:
        radial_glow(ctx, ax + lamp_dir * 16, top + 134, 130, '#ffe8a3', 0.35)
    rect(ctx, x - 13, top + 190, 26, 34, '#1d3557'); text(ctx, num, x, top + 212, 14, '#f1faee')   # stencilled number plate
    SS.box(ctx, x + 10, base - 260, 26, 34, '#495057', 1.5)             # junction box
    av_cable_coil(ctx, x - 4, top + 290, 22, 5, seed + 3)
    if flyers:                                                          # stapled flyers (invented)
        for k, (msg, c) in enumerate((('BEDSPACE', '#ffffff'), ('TUTOR', '#fff3b0'), ('PALOCHINA', '#caf0f8'))):
            yy = base - 340 + k * 34; a = rnd.uniform(-0.12, 0.12)
            ctx.save(); ctx.translate(x - 2, yy); ctx.rotate(a)
            fill_rrect(ctx, -15, -12, 30, 24, 1, c); text(ctx, msg[:6], 0, 3, 6, '#2b2d42', bold=False)
            ctx.restore()


def av_cable_mess(ctx, t, poles, top=250, night=False, drops=()):
    """The Manila spaghetti: several thick bundles between and past the poles, one fat diagonal bundle, and
    single drop wires from the pole down into houses."""
    p0, p1 = poles
    for j, (dy, s, n) in enumerate(((10, 45, 10), (40, 60, 7), (70, 85, 12), (105, 55, 6))):
        av_cable_bundle(ctx, t, -60, top + dy + 30, p0, top + dy, s * 0.5, n, 6, seed=j * 7 + 1)
        av_cable_bundle(ctx, t, p0, top + dy, p1, top + dy + (j % 2) * 10, s, n, 7, seed=j * 7 + 2)
        av_cable_bundle(ctx, t, p1, top + dy + (j % 2) * 10, W + 60, top + dy + 40, s * 0.5, n, 6, seed=j * 7 + 3)
    av_cable_bundle(ctx, t, p0 - 20, top - 30, W + 80, top - 140, 70, 16, 10, seed=99, sway=6)   # fat bundle crossing high
    for k, (dx, dy) in enumerate(drops):                                # drop wires into the houses
        av_sag(ctx, p0 if dx < p0 + (p1 - p0) / 2 else p1, top + 120, dx, dy, 30 + k * 8, 1.6, '#151515', 0.9)
        fill_ellipse(ctx, dx, dy, 4, 4, '#e9ecef')


def av_padyak(ctx, x, y, t, name='JOSUE', c='#e85d04', flip=False, cover=True, seed=0):
    """Parked padyak (bicycle + sidecar): painted name panel, roof, clear plastic rain cover, worn bench."""
    s = 2.2 * ppm(y) / 300
    ctx.save(); ctx.translate(x, y); ctx.scale(-s if flip else s, s)
    fill_ellipse(ctx, 0, 4, 150, 9, '#000000', 0.25)
    SS.box(ctx, -150, -175, 150, 22, shade(c, 0.75), 2.5)                # sidecar roof
    for xx in (-146, -8):
        line(ctx, xx, -153, xx, -95, 5, '#3a3a3a')
    SS.box(ctx, -150, -100, 150, 74, c, 2.5)                             # body
    fill_rrect(ctx, -140, -92, 130, 30, 4, '#f1faee', 0.9)               # painted name panel
    ctx.save(); ctx.translate(-75, -70); ctx.scale(-1 if flip else 1, 1)            # name never mirrored
    text(ctx, name, 0, 0, 22 if len(name) < 7 else 17, shade(c, 0.55)); ctx.restore()
    fill_rrect(ctx, -136, -126, 120, 26, 4, '#d4a373')                   # bench back
    rect(ctx, -140, -48, 130, 8, '#2b2b2b', 0.7)
    for k in range(5):                                                   # step grille
        line(ctx, -138 + k * 30, -26, -128 + k * 30, -10, 2, '#2b2b2b')
    if cover:                                                            # clear plastic, rolled half down
        poly(ctx, [(-152, -155), (2, -155), (6, -110), (-20, -98), (-60, -112), (-110, -96), (-156, -108)], '#e9f5ff', 0.42)
        for k in range(5):
            line(ctx, -140 + k * 30, -154, -136 + k * 30 + 4 * math.sin(t * 2 + k + seed), -104, 1.2, '#ffffff', 0.7)
        ctx.new_path(); ctx.move_to(-152, -155); ctx.line_to(2, -155); av_stroke(ctx, 2, '#c9d6df', 0.9)
    av_wheel(ctx, -75, 0, 22, t, 0)                                      # sidecar wheel
    # bicycle in front of the sidecar
    for wx in (10, 120):
        ctx.new_path(); ctx.arc(wx, -2, 30, 0, 2 * PI); av_stroke(ctx, 4, '#151515')
        for k in range(8):
            a = k * PI / 4
            line(ctx, wx, -2, wx + 28 * math.cos(a), -2 + 28 * math.sin(a), 1, '#8d99ae', 0.8)
    for (ax, ay, bx, by) in ((10, -2, 55, -2), (55, -2, 45, -55), (45, -55, 10, -2), (45, -55, 105, -55), (55, -2, 105, -55), (105, -55, 120, -2)):
        line(ctx, ax, ay, bx, by, 4, shade(c, 0.6))
    line(ctx, 105, -55, 100, -80, 4, '#3a3a3a'); line(ctx, 88, -82, 112, -80, 4, '#3a3a3a')        # handlebar
    fill_rrect(ctx, 32, -66, 28, 8, 4, '#2b2b2b')                       # saddle
    ctx.restore()


def av_brgy_sign(ctx, x, y, w=190, brgy='411', zone='42'):
    """Yellow barangay welcome board on the wall, with the officials' roster (invented names)."""
    h = w * 1.15
    fill_rrect(ctx, x + 4, y + 6, w, h, 4, '#000000', 0.25)
    fill_rrect(ctx, x, y, w, h, 4, '#ffd60a'); ctx.new_path(); ctx.rectangle(x + 4, y + 4, w - 8, h - 8); av_stroke(ctx, 2, '#9b2226')
    text(ctx, 'MALIGAYANG PAGDATING', x + w / 2, y + 22, w * 0.075, '#9b2226')
    text(ctx, 'BRGY. %s · ZONE %s' % (brgy, zone), x + w / 2, y + 44, w * 0.085, '#1d3557')
    names = ('KAP. NELIA G.', 'KGD. MARIVIC A.', 'KGD. ROMEO D.', 'KGD. ALFREDO S.', 'KGD. BONNIE R.', 'SK CHAIR KEVIN T.', 'SEC. CYNTHIA L.')
    for k, n in enumerate(names):
        text(ctx, n, x + 14, y + 70 + k * (h - 82) / len(names), w * 0.058, '#1b1b1b', align='left', bold=k == 0)
    for k in range(4):                                                   # rust drips from the screws
        sx = x + (8 if k < 2 else w - 8); sy = y + (8 if k % 2 == 0 else h - 8)
        fill_ellipse(ctx, sx, sy, 3, 3, '#6c757d'); line(ctx, sx, sy, sx, sy + 14, 2, '#9c4a1a', 0.5)


def av_tin_ad(ctx, x, y, w=150, h=180, line1='SARAP', line2='MAG-MERIENDA!', brand='ALING DORY', sub="ALING DORY'S CANTEEN"):
    """Old painted tin advertising sign (invented product), riveted, rust at the edges, name plate below."""
    fill_rrect(ctx, x + 4, y + 6, w, h, 3, '#000000', 0.25)
    rect(ctx, x, y, w, h, '#f8f9fa'); rect(ctx, x, y, w, h * 0.38, '#1d3557')
    text(ctx, line1, x + 10, y + h * 0.15, h * 0.09, '#f1faee', align='left', bold=False)
    text(ctx, line2, x + 10, y + h * 0.3, h * 0.085, '#ffd60a', align='left')
    fill_ellipse(ctx, x + w * 0.5, y + h * 0.62, w * 0.3, h * 0.2, '#e63946')
    text(ctx, brand.split()[-1][:4], x + w * 0.5, y + h * 0.66, h * 0.15, '#ffffff')
    rect(ctx, x, y + h * 0.86, w, h * 0.14, '#e63946'); text(ctx, sub, x + w / 2, y + h * 0.95, h * 0.06, '#ffffff')
    rnd = random.Random(int(x))
    for k in range(9):                                                   # rust patches
        fill_ellipse(ctx, x + rnd.choice((rnd.uniform(0, 10), rnd.uniform(w - 10, w))), y + rnd.uniform(0, h), rnd.uniform(3, 7), rnd.uniform(3, 9), '#9c4a1a', 0.55)
    for sx, sy in ((x + 6, y + 6), (x + w - 6, y + 6), (x + 6, y + h - 6), (x + w - 6, y + h - 6)):
        fill_ellipse(ctx, sx, sy, 3, 3, '#6c757d')
    ctx.new_path(); ctx.rectangle(x, y, w, h); av_stroke(ctx, 2, AV_INK, 0.9)


def av_yero_awning(ctx, x, y, w, d=46, c='#8d99ae', seed=0):
    """Corrugated galvanized-iron (yero) awning sloping out from the wall, rust streaks, wooden posts/brackets."""
    rnd = random.Random(seed)
    poly(ctx, [(x, y), (x + w, y), (x + w + 8, y + d), (x - 8, y + d)], c)
    for k in range(int(w / 9)):
        xx = x + k * 9
        line(ctx, xx, y, xx + (xx - x - w / 2) * 0.03, y + d, 2, shade(c, 0.72), 0.8)
    for k in range(5):
        xx = x + rnd.uniform(0, w)
        line(ctx, xx, y + rnd.uniform(0, d * 0.4), xx + 1, y + d, rnd.uniform(4, 9), '#9c4a1a', 0.35)
    line(ctx, x - 8, y + d, x + w + 8, y + d, 2.5, shade(c, 0.55))
    for xx in (x + 12, x + w - 12):                                      # wooden brackets
        line(ctx, xx, y + d, xx - 6, y + d + 40, 4, '#6b4f3a')


def av_rooftop(ctx, x, yroof, w, tank=True, dish=True, rebar=True, seed=0):
    """Unfinished hollow-block top floor: CHB courses, rebar sticking up with bent tips, blue water tank, dish."""
    rnd = random.Random(seed)
    hb = 46
    rect(ctx, x, yroof - hb, w, hb, '#b9b3a8')
    for r in range(3):                                                   # CHB block courses
        yy = yroof - hb + r * hb / 3
        line(ctx, x, yy, x + w, yy, 1, '#8a857c', 0.8)
        off = 0 if r % 2 == 0 else 20
        for k in range(int(w / 40) + 1):
            xx = x + off + k * 40
            if xx < x + w:
                line(ctx, xx, yy, xx, yy + hb / 3, 1, '#8a857c', 0.8)
    ctx.new_path(); ctx.rectangle(x, yroof - hb, w, hb); av_stroke(ctx, 1.6, AV_INK, 0.85)
    if rebar:
        for k in range(int(w / 50)):
            rx = x + 20 + k * 50 + rnd.uniform(-6, 6); rh = rnd.uniform(26, 44)
            line(ctx, rx, yroof - hb, rx, yroof - hb - rh, 2, '#6b3e26')
            line(ctx, rx, yroof - hb - rh, rx + rnd.choice((-7, 7)), yroof - hb - rh - 5, 2, '#6b3e26')
    if tank:
        tx = x + w * rnd.uniform(0.15, 0.4)
        SS.box(ctx, tx, yroof - hb - 70, 54, 70, '#1d6fb8', 2)
        fill_ellipse(ctx, tx + 27, yroof - hb - 70, 27, 7, '#3a8bd6'); line(ctx, tx + 4, yroof - hb - 40, tx + 50, yroof - hb - 40, 1.5, '#135090')
    if dish:
        dx = x + w * rnd.uniform(0.6, 0.85)
        line(ctx, dx, yroof - hb, dx, yroof - hb - 40, 3, '#6c757d')
        ctx.save(); ctx.translate(dx, yroof - hb - 48); ctx.rotate(-0.5)
        fill_ellipse(ctx, 0, 0, 22, 18, '#e9ecef'); ctx.new_path(); ctx.save(); ctx.scale(22, 18); ctx.arc(0, 0, 1, 0, 2 * PI); ctx.restore()
        av_stroke(ctx, 1.5, AV_INK, 0.8); line(ctx, 0, 0, 16, -14, 2, '#6c757d'); ctx.restore()


def av_tarp(ctx, t, x, y, w, h, title='MALIGAYANG KAPISTAHAN!', sub='BRGY. 411 · MAYO 15', seed=0):
    """Fiesta tarpaulin hung from the wires by its corner ropes, bellying in the wind."""
    b = 6 * math.sin(t * 1.6 + seed)
    line(ctx, x, y, x - 10, y - 40, 1.5, '#e9ecef'); line(ctx, x + w, y, x + w + 10, y - 40, 1.5, '#e9ecef')
    ctx.new_path(); ctx.move_to(x, y); ctx.curve_to(x + w * 0.3, y + b, x + w * 0.7, y - b, x + w, y)
    ctx.line_to(x + w, y + h); ctx.curve_to(x + w * 0.7, y + h - b, x + w * 0.3, y + h + b, x, y + h); ctx.close_path()
    p = ctx.copy_path()
    vg = cairo.LinearGradient(x, y, x + w, y)
    for k, cc in enumerate(('#e63946', '#ffb703', '#2a9d8f', '#3a86ff')):
        r, g, bb = [int(cc[i:i + 2], 16) / 255 for i in (1, 3, 5)]; vg.add_color_stop_rgb(k / 3, r, g, bb)
    ctx.set_source(vg); ctx.fill()
    ctx.new_path(); ctx.append_path(p); av_stroke(ctx, 1.6, AV_INK, 0.8)
    text(ctx, title, x + w / 2, y + h * 0.45, h * 0.26, '#ffffff', outline='#1b1b1b')
    text(ctx, sub, x + w / 2, y + h * 0.8, h * 0.17, '#fff3b0')
    for k in range(4):                                                   # grommets
        fill_ellipse(ctx, x + 6 + k * (w - 12) / 3, y + 5, 2.5, 2.5, '#e9ecef')


def av_monobloc(ctx, x, y, s, c='#f8f9fa', flip=False):
    """Monobloc plastic chair, side view. s = px per metre."""
    k = -1 if flip else 1; u = s / 100
    line(ctx, x - k * 20 * u, y, x - k * 22 * u, y - 44 * u, 3, shade(c, 0.8))
    line(ctx, x + k * 20 * u, y, x + k * 22 * u, y - 44 * u, 3, shade(c, 0.8))
    fill_rrect(ctx, x - 25 * u, y - 48 * u, 50 * u, 7 * u, 3, c)
    poly(ctx, [(x - k * 24 * u, y - 46 * u), (x - k * 30 * u, y - 86 * u), (x - k * 14 * u, y - 88 * u), (x - k * 12 * u, y - 48 * u)], c)
    for j in range(3):
        line(ctx, x - k * (25 - j * 1.5) * u, y - (56 + j * 9) * u, x - k * (15 - j * 1) * u, y - (56 + j * 9) * u, 1.2, shade(c, 0.7), 0.8)


def av_tambayan(ctx, t, x, y):
    """Sidewalk hangout: monobloc table + chairs, a softdrink bottle, a deck of cards, a radio."""
    s = ppm(y)
    av_monobloc(ctx, x - 0.75 * s, y, s, '#f8f9fa'); av_monobloc(ctx, x + 0.8 * s, y, s, '#2a9d8f', flip=True)
    fill_rrect(ctx, x - 0.45 * s, y - 0.72 * s, 0.9 * s, 0.06 * s, 3, '#f1faee')
    for dx in (-0.38, 0.38):
        line(ctx, x + dx * s, y - 0.68 * s, x + dx * s * 1.05, y, 3, '#dee2e6')
    rect(ctx, x - 0.25 * s, y - 0.86 * s, 0.06 * s, 0.14 * s, '#6a994e', 0.85)         # bottle (unbranded)
    rect(ctx, x - 0.05 * s, y - 0.75 * s, 0.12 * s, 0.03 * s, '#f8f9fa')                # cards
    fill_rrect(ctx, x + 0.12 * s, y - 0.84 * s, 0.24 * s, 0.12 * s, 3, '#343a40')       # little radio
    fill_ellipse(ctx, x + 0.19 * s, y - 0.78 * s, 0.035 * s, 0.035 * s, '#adb5bd')


def av_road_wear(ctx, seed=0, night=False):
    """Cracked, patched asphalt: darker repair patches, hairline cracks, a pothole puddle, a manhole cover."""
    rnd = random.Random(seed)
    for k in range(4):                                                   # asphalt repair patches
        x = rnd.uniform(40, W - 200); y = rnd.uniform(AV_ROAD0 + 12, AV_ROAD1 - 40)
        poly(ctx, [(x, y), (x + rnd.uniform(90, 170), y + rnd.uniform(-4, 4)), (x + rnd.uniform(80, 160), y + rnd.uniform(18, 34)), (x + rnd.uniform(-8, 8), y + rnd.uniform(18, 30))],
             '#2a2b2e' if not night else '#232428', 0.55)
    for k in range(9):                                                   # hairline cracks
        x = rnd.uniform(0, W); y = rnd.uniform(AV_ROAD0 + 5, AV_ROAD1 - 5)
        pts = [(x, y)]
        for j in range(4):
            x += rnd.uniform(10, 26); y += rnd.uniform(-5, 5); pts.append((x, y))
        ctx.new_path(); ctx.move_to(*pts[0])
        for p_ in pts[1:]:
            ctx.line_to(*p_)
        av_stroke(ctx, 1.2, '#1b1b1b', 0.6)
    px = rnd.uniform(150, W - 250); py = AV_ROAD1 - 30                   # pothole puddle reflecting the sky
    fill_ellipse(ctx, px, py, 62, 9, '#2b2b2b', 0.8)
    fill_ellipse(ctx, px, py - 1, 54, 6, '#8fb3d9' if not night else '#3d4a63', 0.75)
    line(ctx, px - 30, py - 2, px + 10, py - 2, 1.5, '#ffffff', 0.5)
    mx = rnd.uniform(200, W - 200); my = AV_PLAZA + 90                   # manhole cover on the plaza
    fill_ellipse(ctx, mx, my, 46, 12, '#5c5c5c'); fill_ellipse(ctx, mx, my, 40, 9, '#6c6c6c')
    for k in range(-3, 4):
        line(ctx, mx + k * 10, my - 7, mx + k * 10, my + 7, 1.2, '#4a4a4a', 0.8)
    for k in range(10):                                                  # gum / stains on the pavement
        fill_ellipse(ctx, rnd.uniform(0, W), rnd.uniform(AV_PLAZA + 30, H - 40), rnd.uniform(3, 8), rnd.uniform(2, 4), '#3a3a3a', 0.12)

# ANDINGTV 3D STREET (user 2026-12-11: "make a street a 3d looking angle"): one-point perspective looking down a
# narrow Binondo / Ongpin-style street. Shophouse walls recede to a vanishing point, frontal blade signs stick out of the
# walls toward the camera, red lantern strings cross overhead every few metres, red lampposts with a gold dragon coiled
# on them, wire bundles, parked scooters, condo towers + an old domed building at the far end, people walking toward /
# away from the camera (front / back views, scaled by depth). Needs andingtv_env.py exec'd first.
#
# Camera: eye 1.6 m above the road, looking down +Z. Screen x = VX + F*X/Z, y = VY - F*(Y-1.6)/Z.
# Floor y=1660 (where the hosts stand) is Z ~ 3.3 m, the bottom of the frame Z ~ 2.2 m.

V3_VX, V3_VY, V3_F, V3_EYE = 540.0, 1300.0, 1000.0, 1.6
V3_WALL = 5.6          # walls at X = +-5.6 m (narrow street)
V3_ROAD = 3.3          # road edge (sidewalk beyond)
V3_FAR = 95.0          # end of the street (cross street + backdrop)


def v3(X, Y, Z):
    Z = max(Z, 0.3)
    return V3_VX + V3_F * X / Z, V3_VY - V3_F * (Y - V3_EYE) / Z


def v3_s(Z):            # px per metre at depth Z
    return V3_F / max(Z, 0.3)


def v3_h(Z):            # chibi host height at depth Z (hosts: 430 px at y 1660)
    return 430.0 * (V3_F * V3_EYE / (1660 - V3_VY)) / max(Z, 0.3)


def v3_z_of_y(y):       # depth of a floor point at screen y
    return V3_F * V3_EYE / max(1.0, y - V3_VY)


def _v3_quad(ctx, pts, c, a=1.0, lw=0.0, lc=None):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); col(ctx, c, a)
    if lw:
        ctx.fill_preserve(); ctx.set_line_width(lw); col(ctx, lc or AV_INK); ctx.stroke()
    else:
        ctx.fill()


def _v3_wallq(side, z0, z1, y0, y1, X=None):
    X = side * V3_WALL if X is None else X
    return [v3(X, y0, z0), v3(X, y0, z1), v3(X, y1, z1), v3(X, y1, z0)]


V3_BLD = ['#b23a2e', '#e8d5b0', '#7a9e7e', '#c9a227', '#9b4a3c', '#f1e3c8', '#5c677d', '#d4a373']
V3_SHOP = [('#ffd166', '#9b2226'), ('#c1121f', '#ffd166'), ('#1b1b1b', '#ffd166'), ('#2d6a4f', '#fefae0'),
           ('#fefae0', '#7f1d1d'), ('#9b2226', '#fefae0')]


def _v3_buildings(ctx, side, seed):
    """Shophouses along one wall, far to near: walls, floor bands, windows with grilles, aircons, shutters, awnings."""
    R = random.Random(seed)
    segs = []
    z = 2.0
    while z < V3_FAR:
        w = R.uniform(5.0, 8.0); h = R.choice((9.5, 11.0, 12.5, 14.0, 16.0))
        segs.append((z, min(V3_FAR, z + w), h, R.choice(V3_BLD), R.choice(V3_SHOP), R.random()))
        z += w
    for z0, z1, h, c, (sb, sf), r in reversed(segs):
        _v3_quad(ctx, _v3_wallq(side, z0, z1, 0, h), c)
        _v3_quad(ctx, _v3_wallq(side, z0, z1, h - 0.6, h), SS.shade(c, 0.8))           # parapet band
        # front edge of the next building sticks out slightly: a thin end face (gives depth between houses)
        e = side * (V3_WALL - 0.25)
        _v3_quad(ctx, [v3(side * V3_WALL, 0, z0), v3(e, 0, z0), v3(e, h, z0), v3(side * V3_WALL, h, z0)], SS.shade(c, 0.62))
        # upper floors: windows w/ grilles + aircon units
        nwin = max(1, int((z1 - z0) / 2.2))
        for fl in range(1, int(h // 3.2)):
            y0 = fl * 3.2 + 0.9; y1 = y0 + 1.5
            _v3_quad(ctx, _v3_wallq(side, z0 + 0.05, z1 - 0.05, y0 - 0.12, y0 - 0.02), SS.shade(c, 0.85))
            for k in range(nwin):
                wz0 = z0 + (k + 0.25) * (z1 - z0) / nwin; wz1 = wz0 + 0.5 * (z1 - z0) / nwin
                lit = R.random() < 0.25
                _v3_quad(ctx, _v3_wallq(side, wz0, wz1, y0, y1), '#2b3a4a' if not lit else '#ffe8a3')
                for g in range(1, 4):                                                    # window grille bars
                    gz = wz0 + (wz1 - wz0) * g / 4
                    a, b = v3(side * V3_WALL, y0, gz), v3(side * V3_WALL, y1, gz)
                    line(ctx, a[0], a[1], b[0], b[1], max(1, 0.03 * v3_s(gz)), '#1b1b1b', 0.8)
                if R.random() < 0.35 and wz0 < 40:                                       # aircon box
                    Xi, Xo = side * V3_WALL, side * (V3_WALL - 0.45)
                    _v3_quad(ctx, [v3(Xi, y0 - 0.1, wz0), v3(Xo, y0 - 0.1, wz0), v3(Xo, y0 - 0.6, wz0), v3(Xi, y0 - 0.6, wz0)], '#dee2e6')
                    _v3_quad(ctx, [v3(Xo, y0 - 0.1, wz0), v3(Xo, y0 - 0.1, wz1), v3(Xo, y0 - 0.6, wz1), v3(Xo, y0 - 0.6, wz0)], '#ced4da')
        # ground floor: shop opening, roll-up shutter or lit interior, sign band, awning
        _v3_quad(ctx, _v3_wallq(side, z0 + 0.2, z1 - 0.2, 0, 2.6), '#3a2a20' if r < 0.3 else '#f3e9d2')
        if r >= 0.3:
            for k in range(4):                                                           # goods on shelves
                zz = z0 + 0.4 + k * (z1 - z0 - 0.8) / 4
                _v3_quad(ctx, _v3_wallq(side, zz, zz + 0.6, 0.9, 1.9), R.choice(('#e63946', '#ffd166', '#2a9d8f', '#f4a261')), 0.8)
        else:
            for k in range(8):                                                           # shutter slats
                yy = 0.3 * k
                a, b = v3(side * V3_WALL, yy, z0 + 0.2), v3(side * V3_WALL, yy, z1 - 0.2)
                line(ctx, a[0], a[1], b[0], b[1], 1.2, '#6c757d', 0.8)
        _v3_quad(ctx, _v3_wallq(side, z0 + 0.1, z1 - 0.1, 2.65, 3.3), sb)               # sign band
        Xa = side * (V3_WALL - 1.1)                                                      # awning sloping out
        _v3_quad(ctx, [v3(side * V3_WALL, 3.4, z0 + 0.1), v3(side * V3_WALL, 3.4, z1 - 0.1),
                       v3(Xa, 2.8, z1 - 0.1), v3(Xa, 2.8, z0 + 0.1)], SS.shade(sf, 0.9), 0.95)
        for k in range(int((z1 - z0) / 0.5)):                                            # awning stripes
            if k % 2:
                zz = z0 + 0.1 + k * 0.5
                _v3_quad(ctx, [v3(side * V3_WALL, 3.4, zz), v3(side * V3_WALL, 3.4, zz + 0.5),
                               v3(Xa, 2.8, zz + 0.5), v3(Xa, 2.8, zz)], '#ffffff', 0.55)


def _v3_backdrop(ctx):
    """Far end of the street: a cross street, condo towers, an old domed building, overcast sky."""
    g = cairo.LinearGradient(0, 0, 0, V3_VY)
    g.add_color_stop_rgb(0, 0.72, 0.8, 0.88); g.add_color_stop_rgb(1, 0.93, 0.9, 0.85)
    ctx.rectangle(0, 0, W, V3_VY + 5); ctx.set_source(g); ctx.fill()
    for k, (x, w, h, c) in enumerate(((300, 120, 820, '#9aa5b1'), (430, 90, 620, '#b8c0c8'), (700, 140, 900, '#8d99ae'),
                                      (820, 100, 560, '#c9ced6'), (560, 70, 420, '#adb5bd'))):
        top = V3_VY - h * 0.55
        rect(ctx, x - w / 2, top, w, V3_VY - top, c)
        for j in range(int((V3_VY - top) // 16)):                                        # floor lines + windows
            line(ctx, x - w / 2, top + j * 16, x + w / 2, top + j * 16, 1, '#ffffff', 0.35)
        for i in range(int(w // 18)):
            line(ctx, x - w / 2 + 9 + i * 18, top, x - w / 2 + 9 + i * 18, V3_VY, 1, '#6c757d', 0.25)
        rect(ctx, x - w / 2, top, w, 8, SS.shade(c, 0.8))
    # old domed building (invented, colonial style) at the end of the street
    bx, bw = 560, 120; by = V3_VY - 70
    rect(ctx, bx - bw / 2, by, bw, 70, '#f1e3c8')
    for i in range(5):
        rect(ctx, bx - bw / 2 + 10 + i * 22, by + 18, 10, 40, '#b08968')
    ctx.new_path(); ctx.arc(bx, by, 34, PI, 2 * PI); ctx.close_path(); col(ctx, '#7a9e7e'); ctx.fill()
    line(ctx, bx, by - 34, bx, by - 52, 3, '#5c677d'); fill_ellipse(ctx, bx, by - 54, 4, 4, '#ffd166')


def _v3_ground(ctx):
    """Road (asphalt with patches, centre dashes), curbs, tiled sidewalks, all receding to the vanishing point."""
    _v3_quad(ctx, [v3(-V3_ROAD, 0, 2.0), v3(V3_ROAD, 0, 2.0), v3(V3_ROAD, 0, V3_FAR), v3(-V3_ROAD, 0, V3_FAR)], '#5b5d63')
    for s in (-1, 1):
        _v3_quad(ctx, [v3(s * V3_ROAD, 0, 2.0), v3(s * V3_WALL, 0, 2.0), v3(s * V3_WALL, 0, V3_FAR), v3(s * V3_ROAD, 0, V3_FAR)], '#c9bfae')
        _v3_quad(ctx, [v3(s * V3_ROAD, 0, 2.0), v3(s * (V3_ROAD + 0.18), 0, 2.0), v3(s * (V3_ROAD + 0.18), 0, V3_FAR),
                       v3(s * V3_ROAD, 0, V3_FAR)], '#e9e2d4')                          # curb top
        z = 2.0
        while z < 40:                                                                    # sidewalk tile joints
            a, b = v3(s * (V3_ROAD + 0.18), 0, z), v3(s * V3_WALL, 0, z)
            line(ctx, a[0], a[1], b[0], b[1], 1, '#a89f8f', 0.7); z += 0.8
        for xx in (0.9, 1.6):
            a, b = v3(s * (V3_ROAD + xx), 0, 2.0), v3(s * (V3_ROAD + xx), 0, 40)
            line(ctx, a[0], a[1], b[0], b[1], 1, '#a89f8f', 0.6)
    z = 2.5
    while z < V3_FAR:                                                                    # centre dashes
        _v3_quad(ctx, [v3(-0.06, 0, z), v3(0.06, 0, z), v3(0.06, 0, z + 1.5), v3(-0.06, 0, z + 1.5)], '#f1e3a0', 0.9)
        z += 3.5
    R = random.Random(4)
    for k in range(10):                                                                  # asphalt patches + manhole
        zz = R.uniform(3, 30); xx = R.uniform(-2.8, 2.2); ww = R.uniform(0.5, 1.4)
        _v3_quad(ctx, [v3(xx, 0, zz), v3(xx + ww, 0, zz), v3(xx + ww, 0, zz + ww * 1.4), v3(xx, 0, zz + ww * 1.4)], '#4d4f55', 0.8)
    cx, cy = v3(1.2, 0, 6.0); s = v3_s(6.0)
    av_oell(ctx, cx, cy, 0.4 * s, 0.4 * s * 1.6 / 6.0, '#3d3f44', 1.5)


def _v3_static(c):
    _v3_backdrop(c)
    _v3_ground(c)
    _v3_buildings(c, -1, 11)
    _v3_buildings(c, 1, 23)


# ------------------------------------------------------------------ dynamic layer (drawn far -> near)
def _v3_blade(ctx, t, side, Z, txt, bg, fg, h=4.2, y0=4.0, lit=False):
    """Vertical shop sign sticking out of the wall, facing the camera (letters stacked)."""
    X = side * (V3_WALL - 0.55); s = v3_s(Z)
    x, ytop = v3(X, y0 + h, Z); _, ybot = v3(X, y0, Z)
    w = 0.75 * s
    a, b = v3(side * V3_WALL, y0 + h * 0.85, Z), v3(X, y0 + h * 0.85, Z)
    line(ctx, a[0], a[1], b[0], b[1], max(1, 0.05 * s), '#343a40')                     # bracket
    SS.box(ctx, x - w / 2, ytop, w, ybot - ytop, bg, max(1, 0.03 * s))
    rect(ctx, x - w / 2 + 0.06 * s, ytop + 0.06 * s, w - 0.12 * s, ybot - ytop - 0.12 * s, fg, 0.0)
    n = len(txt); fs = min(0.55 * s, (ybot - ytop) / (n + 0.6))
    for k, ch in enumerate(txt):
        text(ctx, ch, x, ytop + (k + 0.95) * (ybot - ytop) / (n + 0.3), int(max(6, fs)), fg)
    if lit:
        radial_glow(ctx, x, (ytop + ybot) / 2, 1.4 * s, fg, 0.18 + 0.05 * math.sin(t * 9))


def _v3_lantern_row(ctx, t, Z, k):
    """String of red lanterns crossing the street at depth Z."""
    xa, ya = v3(-V3_WALL, 7.2, Z); xb, yb = v3(V3_WALL, 7.0, Z)
    s = v3_s(Z)
    av_lantern_string(ctx, t + k * 0.7, xa, ya, xb, yb, s=0.9 * s, n=7, r=max(3, 0.22 * s))


def _v3_wires(ctx, t, Z, k):
    xa, ya = v3(-V3_WALL, 8.6 + 0.3 * (k % 3), Z); xb, yb = v3(V3_WALL, 8.4, Z + 3)
    for j in range(4):
        av_sag(ctx, xa, ya + j * 2, xb, yb + j * 2, 0.5 * v3_s(Z) + j * 3, max(1, 0.025 * v3_s(Z)), '#1b1b1b', 0.85)


def _v3_dragon_post(ctx, t, side, Z):
    """Red lamppost with a gold dragon coiled up the pole and a lantern lamp on top (Ongpin)."""
    X = side * (V3_ROAD + 0.45); s = v3_s(Z)
    bx, by = v3(X, 0, Z); tx, ty = v3(X, 4.8, Z)
    pw = max(2, 0.16 * s)
    rect(ctx, bx - pw * 0.9, by - 0.35 * s, pw * 1.8, 0.35 * s, '#7f1d1d')               # base
    line(ctx, bx, by, tx, ty, pw + 3, AV_INK); line(ctx, bx, by, tx, ty, pw, '#c1121f')
    # dragon: back half of the coil, then front half (helix around the pole)
    for front in (False, True):
        pts = []
        for i in range(60):
            u = i / 59; ang = u * 3 * 2 * PI + t * 0.0
            if (math.cos(ang) > 0) != front:
                if pts:
                    ctx.new_path(); ctx.move_to(*pts[0])
                    for p in pts[1:]: ctx.line_to(*p)
                    ctx.set_line_width(max(2, 0.12 * s) + 2); col(ctx, '#7a5a00'); ctx.stroke_preserve()
                    ctx.set_line_width(max(1.5, 0.12 * s)); col(ctx, '#ffcc33'); ctx.stroke()
                pts = []; continue
            yy = 0.6 + u * 3.8
            px_, py_ = v3(X + 0.18 * math.sin(ang), yy, Z - 0.18 * math.cos(ang))
            pts.append((px_, py_))
        if pts:
            ctx.new_path(); ctx.move_to(*pts[0])
            for p in pts[1:]: ctx.line_to(*p)
            ctx.set_line_width(max(2, 0.12 * s) + 2); col(ctx, '#7a5a00'); ctx.stroke_preserve()
            ctx.set_line_width(max(1.5, 0.12 * s)); col(ctx, '#ffcc33'); ctx.stroke()
    hx, hy = v3(X + 0.2, 4.5, Z)                                                         # dragon head + whiskers
    fill_ellipse(ctx, hx, hy, 0.16 * s, 0.11 * s, '#ffcc33')
    fill_ellipse(ctx, hx + 0.05 * s, hy - 0.02 * s, 0.03 * s, 0.03 * s, '#c1121f')
    line(ctx, hx + 0.12 * s, hy, hx + 0.3 * s, hy - 0.08 * s * (1 + 0.3 * math.sin(t * 2)), max(1, 0.02 * s), '#ffcc33')
    # lamp: arm + red lantern
    lx, ly = v3(X - side * 0.6, 4.7, Z)
    line(ctx, tx, ty, lx, ly, max(1.5, 0.06 * s), '#7f1d1d')
    av_oell(ctx, lx, ly + 0.25 * s, 0.2 * s, 0.25 * s, '#d00000', max(1, 0.02 * s))
    fill_rrect(ctx, lx - 0.1 * s, ly, 0.2 * s, 0.05 * s, 1, '#ffd166')


def _v3_scooter(ctx, side, Z, c):
    """Parked scooter seen from behind at the curb."""
    X = side * (V3_ROAD + 0.35); s = v3_s(Z)
    x, y = v3(X, 0, Z)
    fill_ellipse(ctx, x, y, 0.35 * s, 0.06 * s, '#000000', 0.25)
    rect(ctx, x - 0.05 * s, y - 0.45 * s, 0.1 * s, 0.45 * s, '#1b1b1b')                  # rear wheel
    _v3_quad(ctx, [(x - 0.22 * s, y - 0.4 * s), (x + 0.22 * s, y - 0.4 * s), (x + 0.18 * s, y - 0.85 * s), (x - 0.18 * s, y - 0.85 * s)], c, 1, 2)
    rect(ctx, x - 0.2 * s, y - 0.95 * s, 0.4 * s, 0.1 * s, '#212529')                    # seat
    fill_ellipse(ctx, x, y - 0.5 * s, 0.06 * s, 0.035 * s, '#ff4d4d')                    # tail light
    line(ctx, x - 0.32 * s, y - 1.15 * s, x + 0.32 * s, y - 1.15 * s, max(1, 0.04 * s), '#343a40')   # handlebar
    for d in (-1, 1):
        fill_ellipse(ctx, x + d * 0.34 * s, y - 1.22 * s, 0.05 * s, 0.035 * s, '#adb5bd')  # mirrors


V3_SIGNS = [(-1, 9.0, 'KAINAN', '#c1121f', '#ffd166', True), (1, 12.5, 'HOPIA', '#ffd166', '#9b2226', False),
            (-1, 16.0, 'GINTO', '#1b1b1b', '#ffd166', False), (1, 20.0, 'TSAA', '#2d6a4f', '#fefae0', False),
            (-1, 26.0, 'SIOPAO', '#fefae0', '#c1121f', True), (1, 30.0, 'PANSITERIA', '#9b2226', '#fefae0', False),
            (-1, 38.0, 'DIMSUM', '#ffd166', '#1d3557', False), (1, 44.0, 'BOTIKA', '#1d3557', '#fefae0', False)]


def v3_street(ctx, t, walkers=(), scooters=True):
    """The full 3D street background. walkers = [(P, O, X, z0, speed, phase)] (speed m/s, + = away from camera)."""
    av_cached(ctx, 'v3_static', _v3_static)
    items = []                                                                           # (Z, draw) far -> near
    for k, Z in enumerate(range(8, 70, 6)):
        items.append((Z + 0.01, lambda c, Z=Z, k=k: _v3_lantern_row(c, t, Z, k)))
    for k, Z in enumerate(range(5, 60, 9)):
        items.append((Z + 0.02, lambda c, Z=Z, k=k: _v3_wires(c, t, Z, k)))
    for side, Z, txt, bg, fg, lit in V3_SIGNS:
        items.append((Z, lambda c, side=side, Z=Z, txt=txt, bg=bg, fg=fg, lit=lit: _v3_blade(c, t, side, Z, txt, bg, fg, lit=lit)))
    for Z in (7.0, 19.0, 31.0, 43.0):
        for side in (-1, 1):
            items.append((Z + side * 0.3, lambda c, side=side, Z=Z: _v3_dragon_post(c, t, side, Z + side * 3)))
    if scooters:
        for side, Z, cc in ((-1, 11.0, '#e63946'), (-1, 12.6, '#1d4ed8'), (1, 15.0, '#f1faee'), (1, 23.0, '#2a9d8f'), (-1, 27.0, '#ffd166')):
            items.append((Z, lambda c, side=side, Z=Z, cc=cc: _v3_scooter(c, side, Z, cc)))
    for P, O, X, z0, sp, ph in walkers:
        L = 40.0
        Z = 4.0 + ((z0 - 4.0) + sp * t) % L if sp >= 0 else 4.0 + ((z0 - 4.0) + sp * t) % L
        items.append((Z, lambda c, P=P, O=O, X=X, Z=Z, sp=sp, ph=ph: draw_person(
            c, P, O, *v3(X, 0, Z), v3_h(Z), 'back' if sp > 0 else 'front', t, 'walk', 'happy', phase=ph)))
    for Z, fn in sorted(items, key=lambda q: -q[0]):
        fn(ctx)

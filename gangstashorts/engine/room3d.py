# ROOM 3D (user 2026-12-11: "all backgrounds, characters and environment like ANDINGTV"): one-point perspective
# interiors and stages with the same camera idea as andingtv_3d.py: walls, ceiling and floor recede to a vanishing
# point, furniture is real-size 3D boxes (front / top / side faces, shaded, thin clean outline, contact shadows),
# animated environment motion (TV flicker, fire flicker, curtain sway, lamp glow, weather in the window).
# exec'd by a spec after andingtv_env.py. Static parts go through av_cached so renders stay fast.
#
# Camera: eye 1.6 m above the floor, looking down +Z. Screen x = R3_VX + F*X/Z, y = R3_VY - F*(Y - 1.6)/Z.
# Characters keep the cast convention (y 1660, chibi height 430), like v3_h in andingtv_3d.py.

R3_VX, R3_VY, R3_F, R3_EYE = 540.0, 860.0, 1000.0, 1.6


def r3(X, Y, Z):
    Z = max(Z, 0.25)
    return R3_VX + R3_F * X / Z, R3_VY - R3_F * (Y - R3_EYE) / Z


def r3_s(Z):
    return R3_F / max(Z, 0.25)


def _r3_mix(a, b, k):
    A = [int(a.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]
    B = [int(b.lstrip('#')[i:i + 2], 16) for i in (0, 2, 4)]
    return '#%02x%02x%02x' % tuple(int(A[i] + (B[i] - A[i]) * k) for i in range(3))


def r3_quad(ctx, pts, c, a=1.0, lw=2.0, lc=None):
    ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); col(ctx, c, a)
    if lw:
        ctx.fill_preserve(); ctx.set_line_width(lw); col(ctx, lc or AV_INK, 0.85 * a); ctx.stroke()
    else:
        ctx.fill()


def r3_face(ctx, kind, X0, X1, Y0, Y1, Z0, Z1, c, a=1.0, lw=2.0):
    """kind: front (at Z0) | top (at Y1) | left (at X0) | right (at X1) | floor (at Y0, X0..X1, Z0..Z1)."""
    if kind == 'front':
        P = [r3(X0, Y0, Z0), r3(X1, Y0, Z0), r3(X1, Y1, Z0), r3(X0, Y1, Z0)]
    elif kind in ('top', 'floor'):
        Y = Y1 if kind == 'top' else Y0
        P = [r3(X0, Y, Z0), r3(X1, Y, Z0), r3(X1, Y, Z1), r3(X0, Y, Z1)]
    elif kind == 'left':
        P = [r3(X0, Y0, Z0), r3(X0, Y0, Z1), r3(X0, Y1, Z1), r3(X0, Y1, Z0)]
    else:
        P = [r3(X1, Y0, Z0), r3(X1, Y0, Z1), r3(X1, Y1, Z1), r3(X1, Y1, Z0)]
    r3_quad(ctx, P, c, a, lw)
    return P


def r3_shadow(ctx, X0, X1, Z0, Z1, a=0.28, grow=0.12):
    """Soft contact shadow on the floor under a box, pushed away from the key light (upper left)."""
    for k, g in enumerate((grow, grow * 0.5, 0.0)):
        r3_quad(ctx, [r3(X0 - g + 0.05, 0, Z0 - g), r3(X1 + g + 0.12, 0, Z0 - g), r3(X1 + g + 0.12, 0, Z1 + g), r3(X0 - g + 0.05, 0, Z1 + g)],
                '#000000', a * (0.35 + 0.3 * k), lw=0)


def r3_box(ctx, X0, X1, Y0, Y1, Z0, Z1, c, top=None, side=None, lw=2.0, shadow=True):
    """Solid box with real size in metres: visible side, top and front faces, shaded from an upper-left key light."""
    if shadow and Y0 <= 0.01:
        r3_shadow(ctx, X0, X1, Z0, Z1)
    side = side or _r3_mix(c, '#000000', 0.28)
    top = top or _r3_mix(c, '#ffffff', 0.18)
    if X0 > 0:
        r3_face(ctx, 'left', X0, X1, Y0, Y1, Z0, Z1, side, lw=lw)
    elif X1 < 0:
        r3_face(ctx, 'right', X0, X1, Y0, Y1, Z0, Z1, _r3_mix(c, '#000000', 0.12), lw=lw)
    if Y1 < R3_EYE:
        r3_face(ctx, 'top', X0, X1, Y0, Y1, Z0, Z1, top, lw=lw)
    elif Y0 > R3_EYE:
        r3_quad(ctx, [r3(X0, Y0, Z0), r3(X1, Y0, Z0), r3(X1, Y0, Z1), r3(X0, Y0, Z1)], _r3_mix(c, '#000000', 0.35), lw=lw)
    return r3_face(ctx, 'front', X0, X1, Y0, Y1, Z0, Z1, c, lw=lw)


def r3_room(ctx, Xw, Yc, Zb, wall, wall2, ceil_c, floor_c, trim='#f4efe4', side_shade=0.12, floor_lines=None, ceil_rows=True):
    """Shell of a room Xw half-width, Yc ceiling height, back wall at Zb: ceiling, side walls, back wall, floor, trims."""
    Zn = 0.6
    # ceiling
    r3_quad(ctx, [r3(-Xw, Yc, Zn), r3(Xw, Yc, Zn), r3(Xw, Yc, Zb), r3(-Xw, Yc, Zb)], ceil_c, lw=0)
    if ceil_rows:
        Z = Zb
        while Z > 1.2:
            a, b = r3(-Xw, Yc, Z), r3(Xw, Yc, Z)
            line(ctx, a[0], a[1], b[0], b[1], 1.5, _r3_mix(ceil_c, '#000000', 0.2), 0.6); Z -= 0.9
        for X in (-Xw * 0.5, 0.0, Xw * 0.5):
            a, b = r3(X, Yc, Zb), r3(X, Yc, Zn)
            line(ctx, a[0], a[1], b[0], b[1], 1.5, _r3_mix(ceil_c, '#000000', 0.2), 0.5)
    # side walls
    for sgn in (-1, 1):
        X = sgn * Xw
        r3_quad(ctx, [r3(X, 0, Zn), r3(X, 0, Zb), r3(X, Yc, Zb), r3(X, Yc, Zn)], _r3_mix(wall2, '#000000', side_shade if sgn > 0 else 0.0), lw=0)
        for (y0, y1) in ((0, 0.12), (Yc - 0.1, Yc)):         # baseboard + crown molding along the wall
            r3_quad(ctx, [r3(X, y0, Zn), r3(X, y0, Zb), r3(X, y1, Zb), r3(X, y1, Zn)], trim, lw=0)
    # back wall
    vgrad_pts = [r3(-Xw, Yc, Zb), r3(Xw, 0, Zb)]
    vgrad(ctx, vgrad_pts[0][0], vgrad_pts[0][1], vgrad_pts[1][0] - vgrad_pts[0][0], vgrad_pts[1][1] - vgrad_pts[0][1],
          [(0, wall), (1, wall2)])
    for (y0, y1) in ((0, 0.12), (Yc - 0.1, Yc)):
        r3_face(ctx, 'front', -Xw, Xw, y0, y1, Zb, Zb, trim, lw=0)
    # floor
    r3_quad(ctx, [r3(-Xw, 0, Zn), r3(Xw, 0, Zn), r3(Xw, 0, Zb), r3(-Xw, 0, Zb)], floor_c, lw=0)
    if floor_lines:
        kind, lc = floor_lines
        if kind == 'planks':
            X = -Xw
            while X <= Xw + 1e-6:
                a, b = r3(X, 0, Zb), r3(X, 0, Zn)
                line(ctx, a[0], a[1], b[0], b[1], 1.5, lc, 0.45); X += 0.18
        Z = Zb
        while Z > 0.8:
            a, b = r3(-Xw, 0, Z), r3(Xw, 0, Z)
            line(ctx, a[0], a[1], b[0], b[1], 1.2, lc, 0.35 if kind == 'planks' else 0.18); Z -= (1.2 if kind == 'planks' else 0.35)
    # room corner edges (clear wall and floor lines)
    for sgn in (-1, 1):
        for (p, q) in ((r3(sgn * Xw, 0, Zb), r3(sgn * Xw, Yc, Zb)), (r3(sgn * Xw, 0, Zb), r3(sgn * Xw, 0, Zn)),
                       (r3(sgn * Xw, Yc, Zb), r3(sgn * Xw, Yc, Zn))):
            line(ctx, p[0], p[1], q[0], q[1], 2.2, AV_INK, 0.55)
    a, b = r3(-Xw, 0, Zb), r3(Xw, 0, Zb); line(ctx, a[0], a[1], b[0], b[1], 2.2, AV_INK, 0.55)
    a, b = r3(-Xw, Yc, Zb), r3(Xw, Yc, Zb); line(ctx, a[0], a[1], b[0], b[1], 2.2, AV_INK, 0.55)


def r3_side_rect(ctx, sgn, Xw, Za, Zb, Ya, Yb, c, a=1.0, lw=2.0):
    """A flat rectangle on a side wall (window, frame, fireplace face) between depths Za..Zb and heights Ya..Yb."""
    X = sgn * Xw
    pts = [r3(X, Ya, Za), r3(X, Ya, Zb), r3(X, Yb, Zb), r3(X, Yb, Za)]
    r3_quad(ctx, pts, c, a, lw)
    return pts


def r3_clip_quad(ctx, pts):
    ctx.save(); ctx.new_path(); ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    ctx.close_path(); ctx.clip()


def r3_fire(ctx, t, cx, by, w, h):
    """Flickering log fire (flames, embers, glow)."""
    radial_glow(ctx, cx, by - h * 0.3, w * 1.6, '#ff9e40', 0.35 + 0.1 * math.sin(t * 9))
    for k in range(5):
        fx = cx - w * 0.4 + k * w * 0.2
        fh = h * (0.55 + 0.35 * abs(math.sin(t * (6 + k) + k)))
        poly(ctx, [(fx - w * 0.12, by), (fx + w * 0.12, by), (fx + w * 0.03 * math.sin(t * 7 + k), by - fh)], ('#ff6d00', '#ffb703', '#ff9e00')[k % 3], 0.92)
        poly(ctx, [(fx - w * 0.05, by), (fx + w * 0.05, by), (fx, by - fh * 0.55)], '#fff3b0', 0.9)
    fill_rrect(ctx, cx - w * 0.45, by - h * 0.08, w * 0.9, h * 0.1, 4, '#5c3a1e')


def r3_snow_window(ctx, t, pts, night=True, city=True):
    """Window glass on any quad: Detroit night sky, rooftops with lit windows, falling snow."""
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    r3_clip_quad(ctx, pts)
    vgrad(ctx, x0, y0, x1 - x0, y1 - y0, [(0, '#0b1230'), (1, '#2b3a67')])
    fill_ellipse(ctx, x0 + (x1 - x0) * 0.7, y0 + (y1 - y0) * 0.22, 12, 12, '#fdfcdc')
    if city:
        rr = random.Random(5); bx = x0
        while bx < x1:
            bw = rr.uniform(16, 36); bh = rr.uniform(0.2, 0.45) * (y1 - y0)
            rect(ctx, bx, y1 - bh, bw, bh, '#141b33')
            poly(ctx, [(bx - 3, y1 - bh), (bx + bw / 2, y1 - bh - 12), (bx + bw + 3, y1 - bh)], '#e9ecef', 0.9)   # snowy roof
            for wy in range(int(y1 - bh + 8), int(y1 - 4), 10):
                if rr.random() < 0.5:
                    rect(ctx, bx + 5, wy, 5, 5, '#ffd166', 0.85)
            bx += bw + 2
    rr = random.Random(11)
    for k in range(40):
        px = x0 + (rr.random() * (x1 - x0) + 10 * math.sin(t * 0.8 + k)) % (x1 - x0)
        py = y0 + (rr.random() * (y1 - y0) + t * 30 * (0.6 + rr.random())) % (y1 - y0)
        fill_ellipse(ctx, px, py, 1.8, 1.8, '#ffffff', 0.9)
    ctx.restore()


def r3_curtain(ctx, t, top, bot, w, c, sway=0.0, side=1):
    """A hanging curtain panel between two screen points (top left of rod, bottom), folds, gentle sway."""
    (tx, ty), (bx, by) = top, bot
    s = 6 * math.sin(t * 1.3 + side) * (1 + sway)
    poly(ctx, [(tx, ty), (tx + w, ty), (bx + w * 1.05 + s, by), (bx + s, by)], c)
    for k in range(1, 4):
        fx = tx + w * k / 4; gx = bx + w * 1.05 * k / 4 + s
        line(ctx, fx, ty, gx, by, 2, _r3_mix(c, '#000000', 0.3), 0.6)


def r3_lamp_glow(ctx, x, y, r, c='#ffe3b3', a=0.22, t=0.0):
    radial_glow(ctx, x, y, r, c, a * (0.95 + 0.05 * math.sin(t * 3)))

# NEON SIGNS (user 2026-12-11: "add some neon sign"). exec'd at the end of andingtv_env.py.
# Real bent-glass tube neon: every letter/icon is a glass tube on a dark backing board held by standoffs, with a
# transformer box and a cable to the wall. Lit = layered colour glow + hot white-ish core; unlit (daytime off)
# = tinted glass with a highlight. Real behaviour: mains hum, a stuttering sign, a dead/flickering letter,
# a sequenced chasing arrow, a start-up flicker when the sign is switched on at dusk.


def _nmix(c, k):
    """Blend colour c toward white by k (hot core of a lit tube)."""
    r, g, b = [int(c[i:i + 2], 16) for i in (1, 3, 5)]
    r, g, b = [int(v + (255 - v) * k) for v in (r, g, b)]
    return '#%02x%02x%02x' % (r, g, b)


def neon_level(t, mode='steady', seed=0, t_on=None):
    """Brightness 0..1. steady: mains hum; stutter: drops out now and then; dying: weak irregular flicker.
    t_on: the sign is switched on at t_on (dark before, start-up flicker for ~0.8 s)."""
    if t_on is not None:
        if t < t_on:
            return 0.0
        dt = t - t_on
        if dt < 0.8:
            return (0.9 if math.sin(dt * 47 + seed) > 0.2 else 0.08) * min(1, dt * 3 + 0.3)
    hum = 0.95 + 0.05 * math.sin(t * 50 + seed)
    if mode == 'stutter':
        p = (t + seed * 1.7) % 7.0
        if 5.9 < p < 6.5:
            return hum * (0.12 if math.sin(p * 61) > -0.2 else 0.85)
    elif mode == 'dying':
        return hum * max(0.08, 0.55 + 0.45 * math.sin(t * 9.1 + seed) * math.sin(t * 3.3 + seed * 2))
    return hum


def neon_tube(ctx, c, w, lit, day=False):
    """Stroke the current path as a glass neon tube. lit 0..1. Consumes the path."""
    p = ctx.copy_path(); ctx.new_path()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)

    def st(width, colr, a):
        if a <= 0.004:
            return
        ctx.new_path(); ctx.append_path(p); ctx.set_line_width(width); col(ctx, colr, a); ctx.stroke()
    # the glass itself (always visible)
    st(w * 1.25, '#1c1c22', 0.45)
    st(w, shade(c, 0.6), 0.85 * (1 - lit) + 0.2)
    st(w * 0.32, '#ffffff', 0.35 * (1 - lit))
    if lit > 0:
        g = 0.45 if day else 1.0                                       # glow is weak in daylight
        for k, (ww, a) in enumerate(((w * 7.5, 0.05), (w * 4.2, 0.11), (w * 2.3, 0.26))):
            st(ww, c, a * lit * g)
        st(w, c, lit)
        st(w * 0.42, _nmix(c, 0.72), lit)
    ctx.new_path()


def _ntext_paths(ctx, s, x, y, size, family):
    """Centered text; returns list of (char, x_left) and total width; leaves no path."""
    set_font(ctx, size, False, family)
    ws = [ctx.text_extents(ch).x_advance for ch in s]
    tw = sum(ws); xl = x - tw / 2; out = []
    for ch, w_ in zip(s, ws):
        out.append((ch, xl)); xl += w_
    ext = ctx.text_extents(s)
    return out, tw, y - ext.y_bearing / 2 - ext.height / 2 - ext.y_bearing / 2


def neon_letters(ctx, t, s, x, y, size, c, lit, family='Bebas Neue', w=None, dead=None, day=False, seed=0):
    """Tube lettering centered on (x, y). dead: index of a letter that flickers (bad electrode)."""
    w = w or max(2.2, size * 0.075)
    chars, tw, base = _ntext_paths(ctx, s, x, y, size, family)
    set_font(ctx, size, False, family)
    ext = ctx.text_extents(s); by = y + ext.height / 2
    for i, (ch, xl) in enumerate(chars):
        if ch == ' ':
            continue
        lv = lit
        if dead is not None and i == dead:
            lv = lit * neon_level(t, 'dying', seed + i)
        ctx.new_path(); ctx.move_to(xl, by); ctx.text_path(ch)
        neon_tube(ctx, c, w, lv, day)
    return tw


def neon_icon(ctx, t, kind, x, y, u, c, lit, c2=None, day=False):
    """Bent-tube pictograms, u = size. bowl (steaming), mic, star, arrow, heart, note, cup."""
    w = max(2.2, u * 0.07); c2 = c2 or c
    ctx.new_path()
    if kind == 'bowl':
        ctx.arc(x, y, u * 0.5, 0.05 * PI, 0.95 * PI); neon_tube(ctx, c, w, lit, day)
        ctx.move_to(x - u * 0.62, y); ctx.line_to(x + u * 0.62, y); neon_tube(ctx, c, w, lit, day)
        ctx.move_to(x - u * 0.18, y + u * 0.5); ctx.line_to(x + u * 0.18, y + u * 0.5); neon_tube(ctx, c, w, lit, day)
        ctx.move_to(x + u * 0.15, y - u * 0.05); ctx.line_to(x + u * 0.75, y - u * 0.75); neon_tube(ctx, c2, w * 0.8, lit, day)   # chopsticks
        ctx.move_to(x + u * 0.3, y - u * 0.02); ctx.line_to(x + u * 0.88, y - u * 0.6); neon_tube(ctx, c2, w * 0.8, lit, day)
        for k in range(3):                                            # steam wisps light in sequence
            sx = x - u * 0.32 + k * u * 0.24
            on = lit * (1.0 if (int(t * 3) + k) % 3 != 0 else 0.25)
            ctx.move_to(sx, y - u * 0.12)
            ctx.curve_to(sx - u * 0.14, y - u * 0.3, sx + u * 0.14, y - u * 0.45, sx, y - u * 0.66)
            neon_tube(ctx, '#f1faee', w * 0.75, on, day)
    elif kind == 'mic':
        ctx.arc(x, y - u * 0.3, u * 0.22, 0, 2 * PI); neon_tube(ctx, c, w, lit, day)
        ctx.move_to(x - u * 0.1, y - u * 0.08); ctx.line_to(x - u * 0.05, y + u * 0.55)
        ctx.line_to(x + u * 0.05, y + u * 0.55); ctx.line_to(x + u * 0.1, y - u * 0.08); neon_tube(ctx, c2, w, lit, day)
        for k in range(2):                                            # sound waves pulse
            on = lit * (0.25 + 0.75 * (int(t * 4) % 3 > k))
            ctx.new_path(); ctx.arc(x, y - u * 0.3, u * (0.4 + k * 0.17), -0.35 * PI, 0.05 * PI); neon_tube(ctx, c2, w * 0.7, on, day)
    elif kind == 'star':
        pts = [(x + u * (0.5 if k % 2 == 0 else 0.22) * math.cos(-PI / 2 + k * PI / 5),
                y + u * (0.5 if k % 2 == 0 else 0.22) * math.sin(-PI / 2 + k * PI / 5)) for k in range(10)]
        ctx.move_to(*pts[0])
        for p_ in pts[1:]:
            ctx.line_to(*p_)
        ctx.close_path(); neon_tube(ctx, c, w, lit, day)
    elif kind == 'heart':
        ctx.move_to(x, y + u * 0.45)
        ctx.curve_to(x - u * 0.7, y - u * 0.05, x - u * 0.35, y - u * 0.6, x, y - u * 0.22)
        ctx.curve_to(x + u * 0.35, y - u * 0.6, x + u * 0.7, y - u * 0.05, x, y + u * 0.45)
        neon_tube(ctx, c, w, lit, day)
    elif kind == 'note':
        ctx.arc(x - u * 0.2, y + u * 0.3, u * 0.14, 0, 2 * PI); neon_tube(ctx, c, w, lit, day)
        ctx.move_to(x - u * 0.06, y + u * 0.3); ctx.line_to(x - u * 0.06, y - u * 0.45); ctx.line_to(x + u * 0.3, y - u * 0.3)
        neon_tube(ctx, c, w, lit, day)
    elif kind == 'cup':                                               # coffee / tea cup with saucer
        ctx.move_to(x - u * 0.4, y - u * 0.2); ctx.line_to(x - u * 0.3, y + u * 0.3); ctx.line_to(x + u * 0.3, y + u * 0.3)
        ctx.line_to(x + u * 0.4, y - u * 0.2); ctx.close_path(); neon_tube(ctx, c, w, lit, day)
        ctx.arc(x + u * 0.45, y, u * 0.13, -PI / 2, PI / 2); neon_tube(ctx, c, w, lit, day)
        ctx.move_to(x - u * 0.55, y + u * 0.42); ctx.line_to(x + u * 0.55, y + u * 0.42); neon_tube(ctx, c2, w, lit, day)


def _nboard(ctx, x, y, w, h, r=12, frame='#3d3d46', cable_to=None):
    """Dark backing board (raceway) with standoff bolts, transformer box and cable."""
    if cable_to:
        cx, cy = cable_to
        ctx.new_path(); ctx.move_to(x + w * 0.5 - 20, y + h); ctx.curve_to(x + w * 0.5 - 20, y + h + 30, cx, cy - 30, cx, cy)
        av_stroke(ctx, 2.2, '#1b1b1f', 0.8)
    fill_rrect(ctx, x + 5, y + 7, w, h, r, '#000000', 0.25)
    fill_rrect(ctx, x, y, w, h, r, '#121219', 0.92)
    ctx.new_path(); ctx.rectangle(x + 3, y + 3, w - 6, h - 6); av_stroke(ctx, 1.4, frame, 0.9)
    for bx, by in ((x + 9, y + 9), (x + w - 9, y + 9), (x + 9, y + h - 9), (x + w - 9, y + h - 9)):
        fill_ellipse(ctx, bx, by, 3.2, 3.2, '#8d8d96')
    fill_rrect(ctx, x + w - 46, y + h - 3, 34, 16, 3, '#4a4e57')           # transformer box under the board
    fill_rrect(ctx, x + w - 40, y + h + 2, 22, 4, 2, '#2b2d33')


def neon_sign(ctx, s, x, y, size, c='#f72585', t=0.0, frame=True, family='Bebas Neue', **kw):
    """Drop-in upgrade of the old flat neon_sign: tube lettering, board, border tube, optional icon/sub line."""
    av_neon_sign(ctx, t, x, y, s, c, size, family=family, **kw)


def av_neon_sign(ctx, t, x, y, s, c, size=54, family='Bebas Neue', lit=None, mode='steady', seed=0, t_on=None,
                 border=None, icon=None, icon_c=None, sub=None, sub_c=None, dead=None, day=False, cable_to=None, pad=None):
    """A complete neon sign centred at (x, y): board, border tube, lettering, optional icon (left) + sub line."""
    lv = neon_level(t, mode, seed, t_on) if lit is None else lit
    set_font(ctx, size, False, family); tw = ctx.text_extents(s).x_advance
    iu = size * 1.15 if icon else 0
    sw = 0
    if sub:
        set_font(ctx, size * 0.42, False, 'Bebas Neue'); sw = ctx.text_extents(sub).x_advance
    pad = pad if pad is not None else size * 0.42
    W = max(tw + iu, sw) + pad * 2; H = size * (1.45 + (0.5 if sub else 0))
    bx, by = x - W / 2, y - H / 2
    _nboard(ctx, bx, by, W, H, cable_to=cable_to)
    if border:
        ctx.new_path()
        rr = 10; ix, iy, iw, ih = bx + 9, by + 9, W - 18, H - 18
        ctx.move_to(ix + rr, iy); ctx.arc(ix + iw - rr, iy + rr, rr, -PI / 2, 0); ctx.arc(ix + iw - rr, iy + ih - rr, rr, 0, PI / 2)
        ctx.arc(ix + rr, iy + ih - rr, rr, PI / 2, PI); ctx.arc(ix + rr, iy + rr, rr, PI, 1.5 * PI); ctx.close_path()
        neon_tube(ctx, border, max(2, size * 0.05), lv, day)
    ty = by + size * 0.72 + (0.06 * size)
    if icon:
        neon_icon(ctx, t, icon, bx + pad + iu * 0.45, ty, size * 0.85, icon_c or c, lv, c2=border or c, day=day)
    neon_letters(ctx, t, s, bx + pad + iu + tw / 2, ty, size, c, lv, family, dead=dead, day=day, seed=seed)
    if sub:
        neon_letters(ctx, t, sub, x, by + H - size * 0.44, size * 0.42, sub_c or c, lv, 'Bebas Neue', w=2.0, day=day, seed=seed + 5)
    return lv


def av_neon_blade(ctx, t, x, y, s, c, size=46, wall_side=-1, lit=None, mode='steady', seed=0, t_on=None,
                  border=None, dead=None, day=False, box='#15151c', family='Bebas Neue'):
    """Vertical projecting (blade) sign hanging off the wall on an iron bracket; letters stacked top to bottom.
    (x, y) = top centre of the box; wall_side -1 = wall on the left."""
    lv = neon_level(t, mode, seed, t_on) if lit is None else lit
    n = len(s); W = size * 1.35; step = size * 1.02; H = n * step + size * 0.6
    bx = x - W / 2
    wx = x + wall_side * (W / 2 + 34)                                  # wall face
    for yy in (y + 14, y + H - 20):                                    # bracket arms + diagonal braces
        line(ctx, wx, yy, x + wall_side * (W / 2 - 2), yy, 4, '#2b2d42')
        fill_rrect(ctx, wx - 6 if wall_side < 0 else wx - 2, yy - 10, 8, 20, 2, '#2b2d42')
    line(ctx, wx, y + 70, x + wall_side * (W / 2 - 2), y + 16, 2.6, '#2b2d42')
    fill_rrect(ctx, bx + 6, y + 8, W, H, 10, '#000000', 0.25)
    fill_rrect(ctx, bx, y, W, H, 10, box, 0.95)
    ctx.new_path(); ctx.rectangle(bx + 3, y + 3, W - 6, H - 6); av_stroke(ctx, 1.4, '#3d3d46', 0.9)
    fill_rrect(ctx, bx - 4, y - 8, W + 8, 10, 3, '#3d3d46')            # cap
    if border:
        ctx.new_path(); ctx.rectangle(bx + 9, y + 9, W - 18, H - 18); neon_tube(ctx, border, max(2, size * 0.055), lv, day)
    for i, ch in enumerate(s):
        lvi = lv * (neon_level(t, 'dying', seed + i) if dead == i else 1.0)
        neon_letters(ctx, t, ch, x, y + size * 0.3 + step * (i + 0.5), size, c, lvi, family, day=day, seed=seed + i)
    return lv


def av_neon_arrow(ctx, t, x, y, L, c, lit=1.0, d=1, n=6, day=False):
    """Chasing arrow: n chevron tubes lighting in sequence, pointing d (+1 right, -1 left)."""
    u = L / n
    for k in range(n):
        on = lit * (1.0 if (int(t * 7) - k) % n in (0, 1, 2) else 0.18)
        cx = x + d * (k * u - L / 2)
        ctx.new_path(); ctx.move_to(cx - d * u * 0.25, y - u * 0.4); ctx.line_to(cx + d * u * 0.25, y); ctx.line_to(cx - d * u * 0.25, y + u * 0.4)
        neon_tube(ctx, c, max(2.2, u * 0.14), on, day)


def av_neon_glow_wall(ctx, x, y, rx, ry, c, lit):
    """Coloured light the sign throws on the wall/awning around it."""
    if lit <= 0:
        return
    g = cairo.RadialGradient(x, y, 0, x, y, rx)
    r, gg, b = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    g.add_color_stop_rgba(0, r, gg, b, 0.22 * lit); g.add_color_stop_rgba(1, r, gg, b, 0)
    ctx.save(); ctx.translate(x, y); ctx.scale(1, ry / rx); ctx.translate(-x, -y)
    ctx.set_source(g); ctx.arc(x, y, rx, 0, 2 * PI); ctx.fill(); ctx.restore()

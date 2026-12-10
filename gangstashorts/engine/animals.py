# Accurate cartoon farm animals (side view), exec'd by specs. Local coords: feet at (0,0), facing right; s = scale (1 ~ 260px long).
_OL = '#1f1f1f'


def _path(ctx, pts, close=True):
    """pts: list of ('m',x,y) / ('l',x,y) / ('c',x1,y1,x2,y2,x,y)."""
    ctx.new_path()
    for p in pts:
        if p[0] == 'm':
            ctx.move_to(*p[1:])
        elif p[0] == 'l':
            ctx.line_to(*p[1:])
        else:
            ctx.curve_to(*p[1:])
    if close:
        ctx.close_path()


def _fill_ol(ctx, c, lw=4):
    col(ctx, c); ctx.fill_preserve(); ctx.set_line_width(lw); col(ctx, _OL); ctx.stroke()


def _leg(ctx, x, top, w, c, hoof, bend=0.0):
    _path(ctx, [('m', x - w / 2, top), ('l', x + w / 2, top), ('c', x + w / 2 + bend, top + 40, x + w * 0.45, -14, x + w * 0.42, -12),
                ('l', x - w * 0.42, -12), ('c', x - w * 0.45, -14, x - w / 2 + bend, top + 40, x - w / 2, top)])
    _fill_ol(ctx, c, 3)
    _path(ctx, [('m', x - w * 0.46, -14), ('l', x + w * 0.46, -14), ('l', x + w * 0.52, 0), ('l', x - w * 0.52, 0)])
    _fill_ol(ctx, hoof, 3)
    line(ctx, x, -12, x, 0, 2, '#000000', 0.6)          # cloven hoof split


def carabao(ctx, x, y, s, face=1, t=0.0, c='#4b4f58', dark='#33363d'):
    """Philippine carabao (swamp water buffalo): slate-grey barrel body, short sturdy legs, low long head,
    huge flat crescent horns sweeping back, droopy ears, thin tufted tail, pale 'chevron' on the throat."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    sw = 6 * math.sin(t * 2.0)
    # tail
    ctx.new_path(); ctx.move_to(-118, -118); ctx.curve_to(-140, -90, -134 + sw, -55, -130 + sw, -40)
    ctx.set_line_width(6); col(ctx, dark); ctx.stroke()
    fill_ellipse(ctx, -130 + sw, -36, 7, 12, '#1f1f1f')
    # far legs (darker)
    _leg(ctx, -78, -95, 30, dark, '#2b2b2b'); _leg(ctx, 74, -95, 30, dark, '#2b2b2b')
    # body: heavy barrel, slight hump at withers, belly dips low
    _path(ctx, [('m', -120, -120), ('c', -122, -170, -60, -178, 10, -172), ('c', 60, -168, 88, -186, 108, -166),
                ('c', 130, -146, 124, -110, 110, -92), ('c', 70, -74, -40, -70, -96, -84), ('c', -118, -92, -122, -104, -120, -120)])
    _fill_ol(ctx, c)
    fill_ellipse(ctx, -10, -150, 70, 10, '#ffffff', 0.07)    # soft sheen
    # near legs
    _leg(ctx, -94, -100, 34, c, '#2b2b2b'); _leg(ctx, 92, -100, 34, c, '#2b2b2b', bend=-4)
    # neck + low long head
    _path(ctx, [('m', 96, -170), ('c', 126, -170, 150, -150, 168, -128), ('l', 196, -98), ('c', 208, -84, 200, -64, 182, -64),
                ('c', 168, -64, 160, -72, 150, -86), ('c', 136, -100, 118, -104, 104, -100)])
    _fill_ol(ctx, c)
    _path(ctx, [('m', 120, -110), ('c', 128, -100, 138, -98, 148, -104), ('c', 140, -92, 128, -92, 120, -110)])   # pale throat chevron
    col(ctx, '#c9c9c9', 0.8); ctx.fill()
    fill_ellipse(ctx, 190, -76, 16, 13, '#3a3d44')            # broad muzzle
    fill_ellipse(ctx, 196, -80, 3.5, 2.5, '#111111')          # nostril
    fill_ellipse(ctx, 162, -120, 6, 6, '#111111'); fill_ellipse(ctx, 164, -122, 2, 2, '#ffffff')   # eye
    # droopy ear
    _path(ctx, [('m', 146, -134), ('c', 132, -130, 120, -122, 114, -112), ('c', 128, -114, 140, -120, 150, -128)])
    _fill_ol(ctx, dark, 3)
    # crescent horns: wide, flat, sweeping back and up, with growth ridges
    _path(ctx, [('m', 150, -142), ('c', 120, -176, 70, -190, 40, -170), ('c', 60, -178, 96, -170, 120, -150),
                ('c', 130, -142, 142, -136, 150, -142)])
    _fill_ol(ctx, '#7d746a', 3)
    for k in range(5):
        u = 0.2 + k * 0.14
        hx, hy = 150 - u * 105, -142 - math.sin(u * PI) * 36
        line(ctx, hx, hy - 7, hx + 4, hy + 7, 2, '#4a443d', 0.7)
    _path(ctx, [('m', 152, -146), ('c', 140, -190, 96, -214, 60, -206), ('c', 86, -202, 120, -186, 140, -150)])   # far horn
    _fill_ol(ctx, '#8d8378', 3)
    ctx.restore()


def cow(ctx, x, y, s, face=1, t=0.0, spots=True, c='#f8f9fa', c2='#dee2e6', udder=False):
    """Dairy-type cow: white coat with black patches, straight back, bony hips, long face with pink muzzle,
    sideways ears, short curved horns, tufted tail."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * face, s)
    sw = 6 * math.sin(t * 2.4)
    ctx.new_path(); ctx.move_to(-124, -150); ctx.curve_to(-136, -110, -132 + sw, -70, -128 + sw, -52)
    ctx.set_line_width(5); col(ctx, c2); ctx.stroke()
    fill_ellipse(ctx, -128 + sw, -46, 7, 13, '#1f1f1f')
    _leg(ctx, -82, -100, 24, c2, '#3d3d3d'); _leg(ctx, 72, -100, 24, c2, '#3d3d3d')
    body = [('m', -124, -150), ('c', -126, -176, -90, -184, -30, -180), ('l', 80, -182), ('c', 104, -182, 118, -170, 116, -146),
            ('c', 114, -118, 104, -104, 88, -100), ('c', 40, -92, -50, -92, -100, -102), ('c', -118, -110, -124, -128, -124, -150)]
    _path(ctx, body); _fill_ol(ctx, c)
    if spots:
        ctx.save(); _path(ctx, body); ctx.clip()
        for (sx, sy, rx, ry) in ((-70, -160, 38, 26), (10, -130, 44, 30), (80, -170, 26, 18), (-40, -108, 22, 12)):
            fill_ellipse(ctx, sx, sy, rx, ry, '#1f1f1f')
        ctx.restore()
    if udder:
        fill_ellipse(ctx, -10, -98, 22, 12, '#ffc2c7')
    _leg(ctx, -98, -104, 26, c, '#3d3d3d'); _leg(ctx, 90, -104, 26, c, '#3d3d3d', bend=-3)
    # neck + long face
    _path(ctx, [('m', 100, -180), ('c', 126, -186, 150, -178, 162, -164), ('l', 196, -116), ('c', 206, -100, 196, -86, 180, -88),
                ('c', 166, -90, 156, -100, 146, -116), ('c', 130, -130, 112, -122, 100, -112)])
    _fill_ol(ctx, c)
    if spots:
        fill_ellipse(ctx, 160, -156, 16, 14, '#1f1f1f')            # face patch
    fill_ellipse(ctx, 188, -98, 17, 13, '#ffadb5'); fill_ellipse(ctx, 194, -102, 3, 2.5, '#6d2e46')   # muzzle + nostril
    fill_ellipse(ctx, 166, -146, 6, 6, '#111111'); fill_ellipse(ctx, 168, -148, 2, 2, '#ffffff')
    _path(ctx, [('m', 150, -170), ('c', 136, -176, 120, -174, 112, -166), ('c', 126, -160, 140, -160, 152, -164)])   # sideways ear
    _fill_ol(ctx, c, 3)
    fill_ellipse(ctx, 128, -168, 9, 4, '#ffc2c7')
    _path(ctx, [('m', 156, -176), ('c', 154, -192, 162, -200, 172, -198), ('c', 166, -194, 164, -186, 164, -176)])   # short horn
    _fill_ol(ctx, '#e9d8a6', 3)
    ctx.restore()

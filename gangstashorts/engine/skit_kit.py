"""Skit kit: real-scale sets, rides, seats, held props, album/cover designs, colour logos and SFX cues.

exec'd inside scenes_wuskit (after the staging + weather block), so every skit gets it.
Everything is built at real-world scale with ppm(y) (pixels per metre at floor depth y), so a 1.8 m
person and a 2.1 m door / 3 m window / 4.8 m car read at the right ratio with the background visible.

Per-group usage in a spec:
  G['pose'] = {'METH': ('seat', 'office'), 'EM': ('ride', 'moto', '#e63946'), 'ICET': ('drive', 'lowrider', '#7b2cbf'),
               'GHOST': ('hold', 'money'), 'ROSS': ('hold_up', 'trophy'), 'FIFTY': ('gun',), 'JUDGE': ('judge',)}
  G['bg'] = 'office' | 'courtroom' | 'interrogation' | 'cell' | 'studio' | 'barbershop' | 'club' | 'hospital'
            | 'street_night' | 'highway' | 'marina' | 'jet_cabin' | 'record_store' | 'church' | 'rooftop'
  G['weather'] = 'rain' | 'storm' | 'indoor_storm' | 'snow' | 'fog' | 'clear_night' | 'sunny'
  G['sfx'] = [(line_idx, offset_s, 'kind'), ...]      # extra hand-placed sound effects
"""
import cairo as _cairo

KW = 1150            # floor line of the back wall


def _rgb(c):
    c = c.lstrip('#')
    return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))


def _mix(a, b, k):
    A, B = _rgb(a), _rgb(b)
    return '#%02x%02x%02x' % tuple(int(255 * (A[i] + (B[i] - A[i]) * k)) for i in range(3))


def _lgrad(x0, y0, x1, y1, stops):
    g = _cairo.LinearGradient(x0, y0, x1, y1)
    for o, c in stops:
        r, gg, b = _rgb(c)
        g.add_color_stop_rgb(o, r, gg, b)
    return g


def _rows(z0=12.0, z1=2.2, step=1.0):
    ys = []; z = z0
    while z > z1:
        ys.append(HORIZON + 2500 / z); z -= step
    return ys + [H + 40]


def floor_tiles(ctx, c1, c2, tile=1.0, y0=KW):
    ys = [y for y in _rows(step=tile) if y >= y0]
    for r in range(len(ys) - 1):
        a, b = ys[r], ys[r + 1]
        for c in range(-16, 16):
            X0, X1 = c * tile, (c + 1) * tile
            poly(ctx, [(floor_x(X0, a), a), (floor_x(X1, a), a), (floor_x(X1, b), b), (floor_x(X0, b), b)],
                 c1 if (r + c) % 2 == 0 else c2)


def floor_planks(ctx, c1, c2, y0=KW):
    rect(ctx, 0, y0, W, H - y0, c1)
    for X in range(-18, 19):
        line(ctx, floor_x(X * 0.6, y0), y0, floor_x(X * 0.6, H + 40), H + 40, 2, c2, 0.5)


def floor_carpet(ctx, c, y0=KW):
    vgrad(ctx, 0, y0, W, H - y0, [(0, _mix(c, '#000000', 0.25)), (1, c)])


def _setk(y):
    global KW
    KW = y


def ceiling(ctx, top, c, lights='panel', t=0.0):
    """Perspective ceiling above the back wall: panel rows recede to the horizon, fixtures at real spacing."""
    cc = c
    vgrad(ctx, 0, 0, W, top, [(0, _mix(cc, '#000000', 0.15)), (1, _mix(cc, '#000000', 0.35))])
    eye = HORIZON
    for z in (2.5, 3.2, 4.2, 5.6, 7.5, 10.0):        # rows 1 m apart (ceiling height ~ wall height above the eye)
        yy = eye - (eye - top) * (2500 / z) / (KW - HORIZON)
        if 0 < yy < top:
            line(ctx, 0, yy, W, yy, 2, _mix(cc, '#000000', 0.45), 0.6)
            if lights == 'panel':
                for X in (-2.5, 0.0, 2.5):
                    k = (2500 / z) / (KW - HORIZON)
                    xx = 540 + X * ppm(KW) * k
                    fill_rrect(ctx, xx - 0.5 * ppm(KW) * k, yy - 6 * k, ppm(KW) * k, 12 * k, 3, '#fffbe6', 0.9)
            elif lights == 'bulb':
                k = (2500 / z) / (KW - HORIZON)
                fill_ellipse(ctx, 540, yy + 10 * k, 12 * k, 8 * k, '#fff3b0'); radial_glow(ctx, 540, yy + 10 * k, 60 * k, '#fff3b0', 0.3)
    for X in range(-8, 9, 2):
        x0 = floor_x(X, KW)
        line(ctx, x0, top, 540 + (x0 - 540) * 3.0, 0, 2, _mix(cc, '#000000', 0.45), 0.5)


def wall(ctx, top, c1, c2, trim='#d4b483', ceil_c=None, m=None, lights='panel'):
    m = m or ppm(KW)
    ceiling(ctx, top, ceil_c or _mix(c1, '#ffffff', 0.25), lights)
    vgrad(ctx, 0, top, W, KW - top, [(0, c1), (1, c2)])
    rect(ctx, 0, top, W, 0.18 * m, trim)
    rect(ctx, 0, KW - 0.15 * m, W, 0.15 * m, _mix(c2, '#000000', 0.4))


# ------------------------------------------------------------------ windows with live weather
def sky_window(ctx, t, x, y, w, h, sky='night', frame='#e9ecef', city=True, blinds=False):
    """A window at real size; shows the scene weather (rain / storm / snow / night / sunny) and a skyline."""
    wx = WX.get('w', 'rain')
    stops = {'night': [(0, '#0b132b'), (1, '#1c2541')], 'day': [(0, '#74c0fc'), (1, '#d0ebff')],
             'dusk': [(0, '#3a0ca3'), (0.6, '#f72585'), (1, '#ffb703')]}[('day' if wx == 'sunny' else sky)]
    vgrad(ctx, x, y, w, h, stops)
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    if city:
        rr = random.Random(int(x))
        bx = x - 10
        while bx < x + w:
            bw = rr.uniform(0.12, 0.25) * w; bh = rr.uniform(0.25, 0.7) * h
            rect(ctx, bx, y + h - bh, bw, bh, '#0d1b2a' if sky != 'day' and wx != 'sunny' else '#5c677d')
            for wy in range(int(y + h - bh + 6), int(y + h), 9):
                for wxp in range(int(bx + 4), int(bx + bw - 4), 8):
                    if rr.random() < 0.35:
                        rect(ctx, wxp, wy, 3, 4, '#ffd166', 0.8)
            bx += bw + 3
    f = _flash_amt(NOW['tg']) if wx in ('storm', 'indoor_storm', 'rain') else 0
    if f > 0:
        rect(ctx, x, y, w, h, '#dbe7ff', 0.7 * f)
    if wx in ('rain', 'storm', 'indoor_storm'):
        rain_fx(ctx, t, NOW['tg'], x, y, x + w, y + h, n=max(8, int(w * h / 700)), a=0.55, slant=0.12)
    elif wx == 'snow':
        rr = random.Random(9)
        for k in range(max(6, int(w * h / 900))):
            px = x + (rr.random() * w + 12 * math.sin(t + k)) % w; py = y + (rr.random() * h + t * 40 * (0.5 + rr.random())) % h
            fill_ellipse(ctx, px, py, 2.2, 2.2, '#ffffff', 0.9)
    ctx.restore()
    fw = max(3, w * 0.04)
    ctx.set_line_width(fw); col(ctx, frame); ctx.rectangle(x, y, w, h); ctx.stroke()
    line(ctx, x + w / 2, y, x + w / 2, y + h, fw * 0.7, frame)
    if blinds:
        for k in range(int(h // 14)):
            rect(ctx, x, y + k * 14, w, 4, '#f1f3f5', 0.55)


WX = {'w': 'rain'}       # current scene weather (set per group / hook)
NOW = {'tg': 0.0}


def door(ctx, X, color='#5c2e0e', label=None, m=None, wd=1.0, ht=2.1, frame='#e9d8a6'):
    m = m or ppm(KW); cx = floor_x(X, KW)
    rect(ctx, cx - wd / 2 * m - 0.1 * m, KW - ht * m - 0.1 * m, wd * m + 0.2 * m, ht * m + 0.1 * m, frame)
    rect(ctx, cx - wd / 2 * m, KW - ht * m, wd * m, ht * m, color)
    fill_ellipse(ctx, cx + wd * 0.35 * m, KW - 1.0 * m, 0.04 * m + 1, 0.04 * m + 1, '#ffd166')
    if label:
        fill_rrect(ctx, cx - 0.35 * m, KW - 1.75 * m, 0.7 * m, 0.22 * m, 2, '#111')
        text(ctx, label, cx, KW - 1.64 * m, max(10, int(0.14 * m)), '#ffd166')


def plant(ctx, X, y=None, ht=1.3):
    y = y or KW + 40; m = ppm(y); cx = floor_x(X, y)
    poly(ctx, [(cx - 0.22 * m, y - 0.45 * m), (cx + 0.22 * m, y - 0.45 * m), (cx + 0.16 * m, y), (cx - 0.16 * m, y)], '#9c6644')
    for k in range(9):
        a = -1.2 + k * 0.3
        fill_ellipse(ctx, cx + math.sin(a) * 0.35 * m, y - 0.45 * m - (0.4 + 0.45 * math.cos(a)) * m * ht / 1.3,
                     0.09 * m, 0.22 * m, '#2d6a4f' if k % 2 else '#40916c')


# ------------------------------------------------------------------ colour logos & text
LOGO_STYLES = ('gold', 'chrome', 'fire', 'ice', 'neon', 'candy', 'blood', 'money', 'graffiti', 'platinum')


def color_logo(ctx, s, x, y, size, style='gold', family='Anton', angle=0.0, extrude=True, glow=None, t=0.0, maxw=None):
    """Coloured logo lettering: gradient fill + thick outline + 3D extrude + drop shadow (+ neon glow)."""
    if maxw:
        set_font(ctx, size, True, family)
        while ctx.text_extents(s).x_advance > maxw and size > 8:
            size -= 2; set_font(ctx, size, True, family)
    set_font(ctx, size, True, family)
    ext = ctx.text_extents(s)
    x0, y0 = -ext.x_advance / 2, size * 0.36
    pal = {'gold': ['#fff3b0', '#ffd166', '#b8860b', '#fff3b0'], 'chrome': ['#ffffff', '#adb5bd', '#343a40', '#e9ecef'],
           'fire': ['#fff3b0', '#ffb703', '#fb5607', '#9d0208'], 'ice': ['#ffffff', '#caf0f8', '#48cae4', '#0077b6'],
           'neon': [glow or '#f72585'] * 4, 'candy': ['#ff99c8', '#f72585', '#7209b7', '#ff99c8'],
           'blood': ['#ff595e', '#c1121f', '#6a040f', '#c1121f'], 'money': ['#d8f3dc', '#52b788', '#1b4332', '#95d5b2'],
           'graffiti': ['#ffbe0b', '#fb5607', '#ff006e', '#8338ec'], 'platinum': ['#ffffff', '#dee2e6', '#868e96', '#f8f9fa']}[style]
    ctx.save(); ctx.translate(x, y); ctx.rotate(angle)
    ctx.set_line_join(_cairo.LINE_JOIN_ROUND)
    if extrude and style != 'neon':
        for k in range(int(size * 0.09), 0, -1):
            ctx.move_to(x0 + k * 0.6, y0 + k); ctx.text_path(s); col(ctx, _mix(pal[2], '#000000', 0.55)); ctx.fill()
    ctx.move_to(x0 + size * 0.06, y0 + size * 0.12); ctx.text_path(s); col(ctx, '#000000', 0.45); ctx.fill()
    if style == 'neon':
        flick = 0.85 + 0.15 * math.sin(t * 17) * (1 if int(t * 3) % 7 else 0)
        for wdt, a in ((size * 0.35, 0.10), (size * 0.2, 0.18), (size * 0.1, 0.35)):
            ctx.move_to(x0, y0); ctx.text_path(s); ctx.set_line_width(wdt); col(ctx, pal[0], a * flick); ctx.stroke()
        ctx.move_to(x0, y0); ctx.text_path(s); ctx.set_line_width(size * 0.05); col(ctx, '#ffffff', flick); ctx.stroke()
        ctx.restore(); return ext.x_advance
    ctx.move_to(x0, y0); ctx.text_path(s); ctx.set_line_width(max(3, size * 0.12)); col(ctx, '#111111'); ctx.stroke_preserve()
    if style == 'graffiti':
        ctx.set_line_width(max(2, size * 0.06)); col(ctx, '#ffffff'); ctx.stroke_preserve()
    ctx.set_source(_lgrad(0, y0 - size * 0.75, 0, y0 + size * 0.05, [(0, pal[0]), (0.45, pal[1]), (0.55, pal[2]), (1, pal[3])]))
    ctx.fill()
    # glint sweeping across the letters
    gx = x0 + ((t * 0.35) % 1.6 - 0.3) * ext.x_advance
    ctx.save(); ctx.move_to(x0, y0); ctx.text_path(s); ctx.clip()
    poly(ctx, [(gx, y0 - size), (gx + size * 0.25, y0 - size), (gx - size * 0.15, y0 + 4), (gx - size * 0.4, y0 + 4)], '#ffffff', 0.45)
    ctx.restore()
    if style == 'graffiti':
        rr = random.Random(len(s))
        for k in range(len(s)):
            dx = x0 + rr.uniform(0.05, 0.95) * ext.x_advance; L = rr.uniform(0.1, 0.35) * size
            line(ctx, dx, y0 - 2, dx, y0 + L, size * 0.05, pal[k % 3 + 1]); fill_ellipse(ctx, dx, y0 + L, size * 0.04, size * 0.05, pal[k % 3 + 1])
    ctx.restore()
    return ext.x_advance


def neon_sign(ctx, s, x, y, size, c='#f72585', t=0.0, frame=True, family='Bebas Neue'):
    if frame:
        set_font(ctx, size, True, family); w_ = ctx.text_extents(s).x_advance
        fill_rrect(ctx, x - w_ / 2 - size * 0.4, y - size * 0.75, w_ + size * 0.8, size * 1.5, size * 0.3, '#0b0b12', 0.85)
    color_logo(ctx, s, x, y, size, 'neon', family=family, glow=c, t=t)


def graffiti_tag(ctx, s, x, y, size, t=0.0, angle=-0.08):
    color_logo(ctx, s, x, y, size, 'graffiti', family='Black Ops One', angle=angle, t=t)


# ------------------------------------------------------------------ album covers & music formats
COVER_STYLES = ('portrait', 'graffiti', 'minimal', 'chrome', 'gold', 'neon', 'retro', 'street', 'split')


def album_cover(ctx, x, y, s, title, artist, style='portrait', pal=('#e63946', '#ffd166', '#111111'), t=0.0,
                P=None, O=None, explicit=True, logo=None, tilt=0.0):
    """A designed square album cover centred at (x, y), side s. Original art only: no real artwork or logos."""
    c1, c2, c3 = pal
    ctx.save(); ctx.translate(x, y); ctx.rotate(tilt)
    h_ = s / 2
    fill_rrect(ctx, -h_ + s * 0.025, -h_ + s * 0.04, s, s, 2, '#000000', 0.45)
    ctx.save(); ctx.rectangle(-h_, -h_, s, s); ctx.clip()
    if style in ('portrait', 'split', 'retro'):
        if style == 'retro':
            vgrad(ctx, -h_, -h_, s, s, [(0, c3), (1, c1)])
            for k in range(6):
                rect(ctx, -h_, -h_ * 0.1 + k * s * 0.07, s, s * 0.035, [c1, c2, '#ffffff'][k % 3], 0.85)
            fill_ellipse(ctx, 0, -h_ * 0.15, s * 0.3, s * 0.3, c2)
        else:
            vgrad(ctx, -h_, -h_, s, s, [(0, c1), (1, _mix(c1, '#000000', 0.6))])
            for k in range(14):
                a = k * PI / 7 + t * 0.1
                poly(ctx, [(0, -h_ * 0.1), (math.cos(a) * s, math.sin(a) * s), (math.cos(a + 0.12) * s, math.sin(a + 0.12) * s)], c2, 0.18)
            if style == 'split':
                rect(ctx, 0, -h_, h_, s, c3, 0.55)
        if P is not None:
            draw_person(ctx, P, dict(O, tag=None), 0, h_ * 2.05, s * 1.25, 'front', t, 'stand', 'serious', phase=0.2)
    elif style == 'graffiti':
        rect(ctx, -h_, -h_, s, s, '#7f4f24')
        for r in range(12):
            for c in range(7):
                fill_rrect(ctx, -h_ + c * s / 6 - (s / 12 if r % 2 else 0), -h_ + r * s / 11, s / 6 - 3, s / 11 - 3, 1, _mix('#9c6644', '#7f4f24', (r * c) % 3 / 3))
        for k, cc in enumerate((c1, c2, '#3a86ff')):
            fill_ellipse(ctx, -h_ * 0.5 + k * h_ * 0.5, h_ * 0.2, s * 0.25, s * 0.18, cc, 0.35)
    elif style == 'minimal':
        rect(ctx, -h_, -h_, s, s, c1)
        rect(ctx, -h_ * 0.8, h_ * 0.35, s * 0.8, s * 0.012, c3)
    elif style == 'chrome':
        vgrad(ctx, -h_, -h_, s, s, [(0, '#000000'), (1, '#1b263b')])
        rr = random.Random(3); bx = -h_
        while bx < h_:
            bw = rr.uniform(0.06, 0.12) * s; bh = rr.uniform(0.15, 0.45) * s
            rect(ctx, bx, h_ - bh, bw, bh, '#0d1b2a'); bx += bw + 2
        radial_glow(ctx, h_ * 0.4, -h_ * 0.4, s * 0.35, c2, 0.5)
        star(ctx, h_ * 0.4, -h_ * 0.4, s * 0.12, s * 0.02, 4, t * 0.3, '#ffffff', 0.9)
    elif style == 'gold':
        rect(ctx, -h_, -h_, s, s, '#0b0b0b')
        ctx.set_line_width(s * 0.02); col(ctx, '#d4af37'); ctx.rectangle(-h_ * 0.88, -h_ * 0.88, s * 0.88, s * 0.88); ctx.stroke()
        ctx.set_line_width(s * 0.006); ctx.rectangle(-h_ * 0.82, -h_ * 0.82, s * 0.82, s * 0.82); ctx.stroke()
        _crown(ctx, 0, -h_ * 0.1, s * 0.32, '#d4af37')
    elif style == 'neon':
        vgrad(ctx, -h_, -h_, s, s, [(0, '#10002b'), (1, '#240046')])
        for k in range(8):                                                 # synth grid floor
            yy = h_ * 0.2 + (k / 8) ** 1.8 * h_ * 0.8
            line(ctx, -h_, yy, h_, yy, 1.5, c1, 0.6)
        for k in range(-6, 7):
            line(ctx, k * s * 0.03, h_ * 0.2, k * s * 0.18, h_, 1.5, c1, 0.6)
        fill_ellipse(ctx, 0, h_ * 0.05, s * 0.22, s * 0.22, c2, 0.9)
    elif style == 'street':
        vgrad(ctx, -h_, -h_, s, s, [(0, '#495057'), (1, '#212529')])
        rect(ctx, -h_, h_ * 0.4, s, h_ * 0.6, '#343a40')
        for k in range(5):
            rect(ctx, -h_ + k * s * 0.22, h_ * 0.62, s * 0.1, s * 0.015, '#ffd166')
        if P is not None:
            draw_person(ctx, P, dict(O, tag=None), -h_ * 0.2, h_ * 0.75, s * 0.85, 'front', t, 'stand', 'serious', phase=0.4)
    ctx.restore()
    # lettering
    if style == 'minimal':
        text(ctx, title.upper(), -h_ * 0.8, h_ * 0.1, max(10, int(s * 0.13)), c3, align='left', family='Anton')
        text(ctx, artist.upper(), -h_ * 0.8, h_ * 0.55, max(8, int(s * 0.06)), c3, align='left')
    else:
        color_logo(ctx, artist.upper(), 0, -h_ * 0.72, s * 0.15, logo or {'portrait': 'gold', 'graffiti': 'graffiti', 'chrome': 'chrome',
                   'gold': 'gold', 'neon': 'neon', 'retro': 'candy', 'street': 'platinum', 'split': 'fire'}[style],
                   glow=c1, t=t, maxw=s * 0.9, family='Black Ops One' if style == 'graffiti' else 'Anton')
        fill_rrect(ctx, -h_ * 0.85, h_ * 0.58, s * 0.85, s * 0.17, 3, '#000000', 0.55)
        text(ctx, title.upper(), 0, h_ * 0.665, max(8, int(s * 0.075)), '#ffffff', family='Bebas Neue')
    if explicit:
        fill_rrect(ctx, h_ * 0.6, h_ * 0.86, s * 0.17, s * 0.1, 1, '#ffffff')
        rect(ctx, h_ * 0.62, h_ * 0.88, s * 0.15, s * 0.06, '#000000')
        text(ctx, 'EXPLICIT', h_ * 0.765, h_ * 0.91, max(6, int(s * 0.03)), '#ffffff')
    # glossy sleeve shine
    sx_ = ((t * 0.25) % 1.5 - 0.25) * s - h_
    ctx.save(); ctx.rectangle(-h_, -h_, s, s); ctx.clip()
    poly(ctx, [(sx_, -h_), (sx_ + s * 0.12, -h_), (sx_ - s * 0.3, h_), (sx_ - s * 0.42, h_)], '#ffffff', 0.12)
    ctx.restore()
    ctx.set_line_width(2); col(ctx, '#000000', 0.6); ctx.rectangle(-h_, -h_, s, s); ctx.stroke()
    ctx.restore()


def _crown(ctx, x, y, w, c):
    poly(ctx, [(x - w / 2, y + w * 0.3), (x - w / 2, y - w * 0.15), (x - w / 4, y + w * 0.08), (x, y - w * 0.3),
               (x + w / 4, y + w * 0.08), (x + w / 2, y - w * 0.15), (x + w / 2, y + w * 0.3)], c)
    for dx in (-w / 2, 0, w / 2):
        fill_ellipse(ctx, x + dx, y - (w * 0.3 if dx == 0 else w * 0.15), w * 0.05, w * 0.05, '#e63946')


def vinyl_record(ctx, x, y, r, t, label='#e63946', spin=1.0):
    fill_ellipse(ctx, x, y, r, r, '#0b0b0b')
    for k in range(1, 9):
        ctx.arc(x, y, r * (0.4 + k * 0.07), 0, 2 * PI); ctx.set_line_width(1); col(ctx, '#2b2b2b'); ctx.stroke()
    a = t * spin * 3.5
    poly(ctx, [(x, y), (x + math.cos(a) * r, y + math.sin(a) * r), (x + math.cos(a + 0.25) * r, y + math.sin(a + 0.25) * r)], '#ffffff', 0.07)
    fill_ellipse(ctx, x, y, r * 0.33, r * 0.33, label); fill_ellipse(ctx, x, y, r * 0.04, r * 0.04, '#111')


def vinyl_sleeve(ctx, x, y, s, t, slide=0.5, **cover):
    vinyl_record(ctx, x + s * 0.45 * slide, y, s * 0.47, t, label=cover.get('pal', ('#e63946',))[0])
    album_cover(ctx, x, y, s, t=t, **cover)


def cassette(ctx, x, y, s, title, c='#ffbe0b', t=0.0):
    w_, h_ = s, s * 0.63
    fill_rrect(ctx, x - w_ / 2, y - h_ / 2, w_, h_, s * 0.04, '#212529')
    fill_rrect(ctx, x - w_ * 0.44, y - h_ * 0.42, w_ * 0.88, h_ * 0.55, s * 0.02, c)
    text(ctx, title.upper(), x, y - h_ * 0.3, max(8, int(s * 0.08)), '#111', family='Bebas Neue')
    fill_rrect(ctx, x - w_ * 0.3, y - h_ * 0.15, w_ * 0.6, h_ * 0.22, s * 0.05, '#343a40')
    for dx in (-0.17, 0.17):
        fill_ellipse(ctx, x + dx * w_, y - h_ * 0.04, s * 0.06, s * 0.06, '#f8f9fa')
        for k in range(6):
            a = t * 4 + k * PI / 3
            line(ctx, x + dx * w_, y - h_ * 0.04, x + dx * w_ + math.cos(a) * s * 0.05, y - h_ * 0.04 + math.sin(a) * s * 0.05, 1.5, '#495057')
    poly(ctx, [(x - w_ * 0.3, y + h_ / 2), (x - w_ * 0.22, y + h_ * 0.25), (x + w_ * 0.22, y + h_ * 0.25), (x + w_ * 0.3, y + h_ / 2)], '#343a40')


def cd_case(ctx, x, y, s, t=0.0, **cover):
    fill_rrect(ctx, x - s * 0.56, y - s * 0.52, s * 1.12, s * 1.04, 3, '#dee2e6', 0.9)
    rect(ctx, x - s * 0.56, y - s * 0.52, s * 0.07, s * 1.04, '#adb5bd')
    album_cover(ctx, x + s * 0.03, y, s * 0.96, t=t, **cover)
    poly(ctx, [(x - s * 0.5, y - s * 0.5), (x - s * 0.1, y - s * 0.5), (x - s * 0.5, y + s * 0.1)], '#ffffff', 0.18)


def magazine_cover(ctx, x, y, w_, mast, headline, t=0.0, P=None, O=None, c='#e63946'):
    h_ = w_ * 1.3
    ctx.save(); ctx.rectangle(x - w_ / 2, y - h_ / 2, w_, h_); ctx.clip()
    vgrad(ctx, x - w_ / 2, y - h_ / 2, w_, h_, [(0, '#f8f9fa'), (1, '#ced4da')])
    if P is not None:
        draw_person(ctx, P, dict(O, tag=None), x, y + h_ * 0.95, h_ * 1.25, 'front', t, 'stand', 'smirk', phase=0.1)
    ctx.restore()
    text(ctx, mast.upper(), x, y - h_ * 0.4, int(w_ * 0.2), c, family='Anton', outline='#111', ow=3)
    fill_rrect(ctx, x - w_ * 0.46, y + h_ * 0.25, w_ * 0.92, h_ * 0.16, 2, '#111', 0.75)
    text(ctx, headline.upper(), x, y + h_ * 0.33, max(8, int(w_ * 0.075)), '#ffd166', family='Bebas Neue')
    ctx.set_line_width(2); col(ctx, '#111'); ctx.rectangle(x - w_ / 2, y - h_ / 2, w_, h_); ctx.stroke()


def billboard(ctx, x, y, w_, t=0.0, **cover):
    """Roadside billboard on two posts (real size ~ 14 x 4.8 m) showing an album ad."""
    h_ = w_ * 0.34
    for dx in (-0.3, 0.3):
        rect(ctx, x + dx * w_ - 4, y, 8, h_ * 1.2, '#495057')
    rect(ctx, x - w_ / 2 - 6, y - h_ - 6, w_ + 12, h_ + 12, '#212529')
    vgrad(ctx, x - w_ / 2, y - h_, w_, h_, [(0, cover.get('pal', ('#111',))[0]), (1, '#111111')])
    album_cover(ctx, x - w_ * 0.32, y - h_ / 2, h_ * 0.85, t=t, **cover)
    color_logo(ctx, cover.get('artist', '').upper(), x + w_ * 0.17, y - h_ * 0.66, h_ * 0.24, 'gold', t=t, maxw=w_ * 0.58)
    text(ctx, ('"%s"  OUT NOW' % cover.get('title', '')).upper(), x + w_ * 0.17, y - h_ * 0.28, max(8, int(h_ * 0.11)), '#ffffff', family='Bebas Neue')


def poster(ctx, x, y, w_, title, sub, t=0.0, c='#ffbe0b', P=None, O=None):
    h_ = w_ * 1.45
    fill_rrect(ctx, x - w_ / 2, y - h_ / 2, w_, h_, 2, '#111')
    ctx.save(); ctx.rectangle(x - w_ / 2, y - h_ / 2, w_, h_); ctx.clip()
    radial_glow(ctx, x, y, w_ * 0.8, c, 0.4)
    if P is not None:
        draw_person(ctx, P, dict(O, tag=None), x, y + h_ * 0.5, h_ * 0.85, 'front', t, 'mic', 'happy', phase=0.3)
    ctx.restore()
    color_logo(ctx, title.upper(), x, y - h_ * 0.36, w_ * 0.2, 'fire', t=t, maxw=w_ * 0.9)
    text(ctx, sub.upper(), x, y + h_ * 0.4, max(8, int(w_ * 0.08)), '#ffffff', family='Bebas Neue')


def merch_tee(ctx, x, y, w_, logo, style='gold', c='#111111', t=0.0):
    poly(ctx, [(x - w_ * 0.5, y - w_ * 0.35), (x - w_ * 0.18, y - w_ * 0.45), (x + w_ * 0.18, y - w_ * 0.45), (x + w_ * 0.5, y - w_ * 0.35),
               (x + w_ * 0.42, y - w_ * 0.12), (x + w_ * 0.3, y - w_ * 0.18), (x + w_ * 0.3, y + w_ * 0.5), (x - w_ * 0.3, y + w_ * 0.5),
               (x - w_ * 0.3, y - w_ * 0.18), (x - w_ * 0.42, y - w_ * 0.12)], c)
    color_logo(ctx, logo.upper(), x, y, w_ * 0.16, style, t=t, maxw=w_ * 0.52)


def plaque_award(ctx, x, y, s, title, kind='platinum', t=0.0):
    fill_rrect(ctx, x - s * 0.4, y - s * 0.5, s * 0.8, s, 4, '#111')
    fill_rrect(ctx, x - s * 0.36, y - s * 0.46, s * 0.72, s * 0.92, 3, '#2b2b2b')
    vinyl_record(ctx, x, y - s * 0.1, s * 0.27, 0, label='#adb5bd')
    ctx.save(); ctx.arc(x, y - s * 0.1, s * 0.27, 0, 2 * PI); ctx.clip()
    rect(ctx, x - s * 0.3, y - s * 0.4, s * 0.6, s * 0.6, '#dee2e6' if kind == 'platinum' else '#ffd166', 0.6); ctx.restore()
    text(ctx, title.upper(), x, y + s * 0.3, max(7, int(s * 0.07)), '#ffffff', family='Bebas Neue')


def album_wall(ctx, x0, y0, cols, rows, s, covers, t=0.0, gap=None):
    gap = gap or s * 0.12
    for k, cv in enumerate(covers[:cols * rows]):
        r, c = divmod(k, cols)
        album_cover(ctx, x0 + c * (s + gap) + s / 2, y0 + r * (s + gap) + s / 2, s, t=t, **cv)


# ------------------------------------------------------------------ held props (engine.PROP_DRAW)
def _p_money(ctx, x, y, u, t, side, P):
    for k in range(5):
        a = -0.6 + k * 0.3
        ctx.save(); ctx.translate(x, y - 1 * u); ctx.rotate(a)
        fill_rrect(ctx, -2.2 * u, -9 * u, 4.4 * u, 9 * u, 0.4 * u, '#52b788'); rect(ctx, -1.6 * u, -8 * u, 3.2 * u, 7 * u, '#95d5b2')
        fill_ellipse(ctx, 0, -4.5 * u, 1 * u, 1.3 * u, '#2d6a4f'); ctx.restore()
    fill_ellipse(ctx, x, y, 1.9 * u, 1.9 * u, P.skin)


def _p_stack(ctx, x, y, u, t, side, P):
    fill_rrect(ctx, x - 4 * u, y - 3.5 * u, 8 * u, 4.5 * u, 0.5 * u, '#52b788')
    rect(ctx, x - 1 * u, y - 3.5 * u, 2 * u, 4.5 * u, '#ffd166')
    fill_ellipse(ctx, x, y, 1.9 * u, 1.9 * u, P.skin)


def _p_champagne(ctx, x, y, u, t, side, P):
    fill_rrect(ctx, x - 1.6 * u, y - 4 * u, 3.2 * u, 9 * u, 1.2 * u, '#1b4332')
    rect(ctx, x - 0.7 * u, y - 8.5 * u, 1.4 * u, 4.6 * u, '#1b4332'); rect(ctx, x - 0.8 * u, y - 9.5 * u, 1.6 * u, 1.6 * u, '#ffd166')
    rect(ctx, x - 1.6 * u, y - 1 * u, 3.2 * u, 2.6 * u, '#ffd166')
    fill_ellipse(ctx, x, y, 1.9 * u, 1.9 * u, P.skin)


def _p_trophy(ctx, x, y, u, t, side, P):
    poly(ctx, [(x - 3.5 * u, y - 11 * u), (x + 3.5 * u, y - 11 * u), (x + 2 * u, y - 6 * u), (x - 2 * u, y - 6 * u)], '#ffd166')
    rect(ctx, x - 0.6 * u, y - 6 * u, 1.2 * u, 4 * u, '#d4a017'); fill_rrect(ctx, x - 2.2 * u, y - 2.4 * u, 4.4 * u, 2.4 * u, 0.4 * u, '#6f4518')
    star(ctx, x, y - 9 * u, 1.5 * u, 0.6 * u, 5, t, '#fff3b0')
    fill_ellipse(ctx, x, y - 1 * u, 1.9 * u, 1.9 * u, P.skin)


def _p_briefcase(ctx, x, y, u, t, side, P):
    fill_rrect(ctx, x - 5 * u, y + 1.5 * u, 10 * u, 7 * u, 0.8 * u, '#3e2614')
    rect(ctx, x - 5 * u, y + 4 * u, 10 * u, 0.6 * u, '#ffd166')
    ctx.arc(x, y + 1.5 * u, 1.6 * u, PI, 2 * PI); ctx.set_line_width(0.7 * u); col(ctx, '#111'); ctx.stroke()
    fill_ellipse(ctx, x, y, 1.9 * u, 1.9 * u, P.skin)


def _p_chain(ctx, x, y, u, t, side, P):
    sw = 0.3 * math.sin(t * 3)
    for k in range(9):
        a = sw + (k - 4) * 0.15
        fill_ellipse(ctx, x + math.sin(a) * k * 0.9 * u, y + k * 1.0 * u, 0.6 * u, 0.6 * u, '#ffd166')
    _crown(ctx, x + math.sin(sw) * 8 * u, y + 10 * u, 4 * u, '#ffd166')
    fill_ellipse(ctx, x, y, 1.9 * u, 1.9 * u, P.skin)


def _p_album(ctx, x, y, u, t, side, P):
    album_cover(ctx, x, y - 6 * u, 13 * u, PROP_ALBUM.get('title', 'THE COME UP'), PROP_ALBUM.get('artist', 'GANGSTA'),
                style=PROP_ALBUM.get('style', 'gold'), pal=PROP_ALBUM.get('pal', ('#e63946', '#ffd166', '#111')), t=t, explicit=False)
    fill_ellipse(ctx, x, y, 1.9 * u, 1.9 * u, P.skin)


PROP_ALBUM = {}


def _p_cup(ctx, x, y, u, t, side, P):
    poly(ctx, [(x - 2 * u, y - 5 * u), (x + 2 * u, y - 5 * u), (x + 1.5 * u, y + 1.5 * u), (x - 1.5 * u, y + 1.5 * u)], '#e63946')
    fill_ellipse(ctx, x, y, 1.9 * u, 1.9 * u, P.skin)


def _p_book(ctx, x, y, u, t, side, P):
    fill_rrect(ctx, x - 3.5 * u, y - 7 * u, 7 * u, 9 * u, 0.4 * u, '#1d3557'); rect(ctx, x - 3.5 * u, y - 7 * u, 0.8 * u, 9 * u, '#ffd166')
    fill_ellipse(ctx, x, y, 1.9 * u, 1.9 * u, P.skin)


def _p_bat(ctx, x, y, u, t, side, P):
    ctx.save(); ctx.translate(x, y); ctx.rotate(side * 0.5)
    poly(ctx, [(-0.5 * u, 3 * u), (0.5 * u, 3 * u), (1.2 * u, -18 * u), (-1.2 * u, -18 * u)], '#c8a165'); ctx.restore()
    fill_ellipse(ctx, x, y, 1.9 * u, 1.9 * u, P.skin)


def _p_ball(ctx, x, y, u, t, side, P):
    fill_ellipse(ctx, x, y - 3.5 * u, 3.8 * u, 3.8 * u, '#f77f00')
    line(ctx, x - 3.8 * u, y - 3.5 * u, x + 3.8 * u, y - 3.5 * u, 0.4 * u, '#111'); line(ctx, x, y - 7.3 * u, x, y + 0.3 * u, 0.4 * u, '#111')
    fill_ellipse(ctx, x, y, 1.9 * u, 1.9 * u, P.skin)


def _p_keys(ctx, x, y, u, t, side, P):
    sw = 0.4 * math.sin(t * 5)
    ex_, ey_ = x + math.sin(sw) * 4 * u, y + math.cos(sw) * 4 * u
    line(ctx, x, y, ex_, ey_, 0.4 * u, '#adb5bd'); fill_rrect(ctx, ex_ - 1.5 * u, ey_, 3 * u, 4 * u, 0.6 * u, '#111')
    fill_ellipse(ctx, x, y, 1.9 * u, 1.9 * u, P.skin)


def _p_contract(ctx, x, y, u, t, side, P):
    fill_rrect(ctx, x - 3.5 * u, y - 9 * u, 7 * u, 9.5 * u, 0.3 * u, '#f8f9fa')
    for k in range(5):
        line(ctx, x - 2.5 * u, y - 7.5 * u + k * 1.5 * u, x + 2.5 * u, y - 7.5 * u + k * 1.5 * u, 0.25 * u, '#868e96')
    text(ctx, 'CONTRACT', x, y - 8.3 * u, max(5, int(1.1 * u)), '#111')
    fill_ellipse(ctx, x, y, 1.9 * u, 1.9 * u, P.skin)


def _p_mic(ctx, x, y, u, t, side, P):
    line(ctx, x, y, x, y - 6 * u, 1.8 * u, '#222222'); fill_ellipse(ctx, x, y - 7.5 * u, 2.2 * u, 2.6 * u, '#9aa0a6')
    fill_ellipse(ctx, x, y, 1.9 * u, 1.9 * u, P.skin)


def _p_gavel(ctx, x, y, u, t, side, P):
    line(ctx, x, y, x, y - 7 * u, 1.4 * u, '#6b3e1f'); fill_rrect(ctx, x - 5 * u, y - 9.4 * u, 10 * u, 4.4 * u, 1.2 * u, '#7a4520')


E.PROP_DRAW.update(money=_p_money, stack=_p_stack, champagne=_p_champagne, trophy=_p_trophy, briefcase=_p_briefcase,
                   chain=_p_chain, album=_p_album, cup=_p_cup, book=_p_book, bat=_p_bat, ball=_p_ball, keys=_p_keys,
                   contract=_p_contract, mic=_p_mic, gavel=_p_gavel)
PROP_SFX = {'money': 'cash', 'stack': 'cash', 'champagne': 'pop', 'trophy': 'chime', 'briefcase': 'stamp', 'chain': 'chime',
            'album': 'vinyl', 'cup': 'glass', 'keys': 'car_door', 'contract': 'paper', 'ball': 'impact', 'bat': 'whoosh'}


# ------------------------------------------------------------------ seats (office, couch, throne, barber, stool, pew, jet)
SEATS = {   # back colour, back height (m), seat height (m), arm rests
    'office': ('#212529', 1.25, 0.48, True), 'couch': ('#6a040f', 0.9, 0.42, True), 'throne': ('#d4af37', 1.9, 0.5, True),
    'barber': ('#c1121f', 1.15, 0.6, True), 'stool': (None, 0.0, 0.75, False), 'pew': ('#6f4518', 0.95, 0.45, False),
    'jet': ('#e9d8a6', 1.2, 0.45, True), 'witness': ('#6f4518', 1.0, 0.62, False), 'judge': ('#3e2614', 1.5, 0.72, True),
    'interview': ('#495057', 0.9, 0.45, False)}


def seated(ctx, P, O, x, y, h, face, t, act, ex, phase=0.0, seat='office', desk=None, lift=0.0, nameplate=None, prop=None):
    """Person sitting at real scale: chair back behind, body lowered to seat height (+ optional platform lift),
    legs hidden by a desk / bench front or drawn bent over the seat edge."""
    m = h / 1.8
    back_c, back_h, seat_h, arms = SEATS[seat]
    ly = y - lift * m
    if back_c:
        fill_rrect(ctx, x - 0.32 * m, ly - (seat_h + back_h) * m, 0.64 * m, back_h * m, 0.12 * m, back_c)
        if seat == 'throne':
            _crown(ctx, x, ly - (seat_h + back_h) * m - 0.05 * m, 0.45 * m, '#ffd166')
    drop = (0.47 - seat_h / 1.8) * h          # hips go down onto the seat
    top = {'office': 0.76, 'judge': 1.05, 'witness': 1.05, 'table': 0.76, 'anchor': 0.8, 'console': 0.95}.get(desk)
    if top and act in ('desk', 'stand', 'gavel', 'gavel_once'):
        dy_ = ly - top * m + 0.03 * m
        grip(ctx, None if act.startswith('gavel') else (x + 0.24 * m, dy_), (x - 0.24 * m, dy_))
    ctx.save(); ctx.rectangle(0, 0, W, (ly - top * m + 0.02 * m) if top else (ly - seat_h * m + 0.06 * m)); ctx.clip()
    draw_person(ctx, P, O, x, ly + drop, h, face, t, act, ex, phase=phase, prop=prop)
    ctx.restore()
    E.REACH.clear()
    if desk is None:
        # thighs toward the viewer + shins down to the floor
        pc = O.get('pants') or '#1f2a44'
        fill_rrect(ctx, x - 0.2 * m, ly - seat_h * m - 0.04 * m, 0.4 * m, 0.16 * m, 0.05 * m, pc)
        for sx in (-1, 1):
            rect(ctx, x + sx * 0.1 * m - 0.06 * m, ly - seat_h * m + 0.1 * m, 0.12 * m, (seat_h - 0.1) * m, pc)
            fill_rrect(ctx, x + sx * 0.1 * m - 0.08 * m, ly - 0.07 * m, 0.16 * m + (0.04 * m if sx > 0 else 0), 0.08 * m, 0.03 * m, O.get('shoes') or '#111')
        if back_c and arms:
            for sx in (-1, 1):
                fill_rrect(ctx, x + sx * 0.3 * m - 0.06 * m, ly - (seat_h + 0.25) * m, 0.12 * m, 0.25 * m, 0.04 * m, _mix(back_c, '#000000', 0.25))
        if seat == 'stool':
            rect(ctx, x - 0.02 * m, ly - seat_h * m, 0.04 * m, seat_h * m, '#adb5bd')
    else:
        DESKS[desk](ctx, x, ly, m, t, nameplate)


def _desk_office(ctx, x, y, m, t, name):
    rect(ctx, x - 0.85 * m, y - 0.76 * m, 1.7 * m, 0.06 * m, '#6f4518')
    rect(ctx, x - 0.8 * m, y - 0.7 * m, 1.6 * m, 0.7 * m, '#4a2e1c')
    rect(ctx, x + 0.35 * m, y - 1.0 * m, 0.38 * m, 0.24 * m, '#111'); rect(ctx, x + 0.37 * m, y - 0.98 * m, 0.34 * m, 0.2 * m, '#3a86ff', 0.7)
    if name:
        fill_rrect(ctx, x - 0.35 * m, y - 0.6 * m, 0.7 * m, 0.14 * m, 2, '#ffd166')
        text(ctx, name, x, y - 0.53 * m, max(9, int(0.09 * m)), '#111')


def _desk_judge(ctx, x, y, m, t, name):      # the high bench (front panel 1.25 m over the raised platform)
    rect(ctx, x - 1.4 * m, y - 1.05 * m, 2.8 * m, 0.1 * m, '#8b5a2b')
    rect(ctx, x - 1.35 * m, y - 0.95 * m, 2.7 * m, 0.95 * m + 0.6 * m, '#5c3a21')
    for k in range(4):
        rect(ctx, x - 1.25 * m + k * 0.65 * m, y - 0.85 * m, 0.55 * m, 0.75 * m, '#6f4518')
    fill_ellipse(ctx, x, y - 0.6 * m, 0.25 * m, 0.25 * m, '#d4af37'); fill_ellipse(ctx, x, y - 0.6 * m, 0.19 * m, 0.19 * m, '#5c3a21')
    _scales(ctx, x, y - 0.6 * m, 0.14 * m, '#d4af37')
    fill_rrect(ctx, x - 0.5 * m, y - 1.22 * m, 1.0 * m, 0.17 * m, 2, '#111')
    text(ctx, name or 'THE HONORABLE', x, y - 1.135 * m, max(9, int(0.1 * m)), '#ffd166')


def _desk_witness(ctx, x, y, m, t, name):
    rect(ctx, x - 0.55 * m, y - 1.05 * m, 1.1 * m, 0.08 * m, '#8b5a2b'); rect(ctx, x - 0.5 * m, y - 0.97 * m, 1.0 * m, 0.97 * m, '#5c3a21')
    line(ctx, x + 0.2 * m, y - 1.05 * m, x + 0.12 * m, y - 1.35 * m, 2, '#222'); fill_ellipse(ctx, x + 0.12 * m, y - 1.38 * m, 0.04 * m, 0.05 * m, '#9aa0a6')
    text(ctx, name or 'WITNESS', x, y - 0.5 * m, max(9, int(0.11 * m)), '#d4b483')


def _desk_table(ctx, x, y, m, t, name):      # counsel / interrogation / boardroom table
    rect(ctx, x - 0.95 * m, y - 0.76 * m, 1.9 * m, 0.06 * m, '#adb5bd' if name == 'METAL' else '#6f4518')
    for sx in (-0.85, 0.85):
        rect(ctx, x + sx * m - 0.03 * m, y - 0.7 * m, 0.06 * m, 0.7 * m, '#495057')
    fill_rrect(ctx, x - 0.3 * m, y - 0.82 * m, 0.4 * m, 0.06 * m, 1, '#f8f9fa')


def _desk_anchor(ctx, x, y, m, t, name):     # news desk
    fill_rrect(ctx, x - 1.1 * m, y - 0.8 * m, 2.2 * m, 0.8 * m, 6, '#1d3557')
    rect(ctx, x - 1.1 * m, y - 0.5 * m, 2.2 * m, 0.12 * m, '#e63946')
    text(ctx, name or 'BREAKING NEWS', x, y - 0.44 * m, max(9, int(0.09 * m)), '#ffffff')


def _desk_console(ctx, x, y, m, t, name):    # studio mixing console
    poly(ctx, [(x - 1.1 * m, y - 0.95 * m), (x + 1.1 * m, y - 0.95 * m), (x + 1.2 * m, y - 0.75 * m), (x - 1.2 * m, y - 0.75 * m)], '#343a40')
    rect(ctx, x - 1.2 * m, y - 0.75 * m, 2.4 * m, 0.75 * m, '#212529')
    for k in range(18):
        lv = 0.5 + 0.5 * math.sin(t * 6 + k)
        rect(ctx, x - 1.0 * m + k * 0.11 * m, y - 0.93 * m, 0.04 * m, 0.12 * m * lv, '#52b788' if lv < 0.8 else '#e63946')


def _scales(ctx, x, y, s, c):
    line(ctx, x, y - s, x, y + s * 0.8, max(1, s * 0.12), c); line(ctx, x - s, y - s * 0.7, x + s, y - s * 0.7, max(1, s * 0.1), c)
    for sx in (-1, 1):
        line(ctx, x + sx * s, y - s * 0.7, x + sx * s, y, 1, c); fill_ellipse(ctx, x + sx * s, y, s * 0.35, s * 0.12, c)


DESKS = dict(office=_desk_office, judge=_desk_judge, witness=_desk_witness, table=_desk_table, anchor=_desk_anchor, console=_desk_console)


# ------------------------------------------------------------------ rides: motorcycle, bicycle, skateboard, cars, boat
def _wheel(ctx, x, y, r, t, spd, rim='#adb5bd', tyre='#111'):
    fill_ellipse(ctx, x, y, r, r, tyre); fill_ellipse(ctx, x, y, r * 0.68, r * 0.68, '#2b2b2b')
    a0 = -t * spd / max(r, 1) * 60
    for k in range(8):
        a = a0 + k * PI / 4
        line(ctx, x, y, x + math.cos(a) * r * 0.66, y + math.sin(a) * r * 0.66, max(1, r * 0.06), rim)
    fill_ellipse(ctx, x, y, r * 0.18, r * 0.18, rim)


def _leg(ctx, O, hip, knee, foot, m):
    """Seated rider leg: tapered thigh + shin in the pants colour with outline, rolled cuff, chunky sneaker on the peg."""
    pc = O.get('pants') or '#1f2a44'
    ol = '#2b2118'
    for a, b, w0, w1 in ((hip, knee, 0.19 * m, 0.15 * m), (knee, foot, 0.15 * m, 0.12 * m)):
        dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
        pts = [(a[0] + nx * w0 / 2, a[1] + ny * w0 / 2), (b[0] + nx * w1 / 2, b[1] + ny * w1 / 2),
               (b[0] - nx * w1 / 2, b[1] - ny * w1 / 2), (a[0] - nx * w0 / 2, a[1] - ny * w0 / 2)]
        poly(ctx, pts, pc); ctx.move_to(*pts[0])
        for q in pts[1:]:
            ctx.line_to(*q)
        ctx.close_path(); ctx.set_line_width(max(1.5, 0.018 * m)); col(ctx, ol); ctx.stroke()
    fill_ellipse(ctx, knee[0], knee[1], 0.085 * m, 0.085 * m, pc)                     # knee joint
    line(ctx, knee[0] - 0.05 * m, knee[1] + 0.02 * m, knee[0] + 0.03 * m, knee[1] + 0.05 * m, max(1, 0.01 * m), '#000000', 0.25)
    sd = 1 if foot[0] >= knee[0] else -1
    sh = O.get('shoes') or '#111'
    fill_rrect(ctx, foot[0] - 0.08 * m, foot[1] - 0.03 * m, 0.16 * m, 0.04 * m, 0.01 * m, E.shade(pc, 0.8))   # cuff
    fill_rrect(ctx, foot[0] - 0.09 * m + sd * 0.03 * m, foot[1], 0.3 * m, 0.11 * m, 0.05 * m, sh)          # sneaker
    rect(ctx, foot[0] - 0.09 * m + sd * 0.03 * m, foot[1] + 0.09 * m, 0.3 * m, 0.03 * m, '#ffffff')         # sole
    line(ctx, foot[0] + sd * 0.0 * m, foot[1] + 0.03 * m, foot[0] + sd * 0.1 * m, foot[1] + 0.03 * m, max(1, 0.012 * m), '#ffffff', 0.8)  # laces


def grip(ctx, near=None, far=None):
    """Set the points the hands hold (scene coords) for the next draw_person; near = hand on the viewer's side."""
    E.REACH.clear()
    if near:
        E.REACH[1] = ctx.user_to_device(*near)
    if far:
        E.REACH[-1] = ctx.user_to_device(*far)


def _rider(ctx, P, O, x, y, h, face, t, ex, phase, seat_y, act='steer', grips=None, lean=0.0):
    """Upper body sitting on seat_y (screen y), leaning toward the bars, both hands on the grips; returns hip point.
    The real hip height is measured first (chibi legs are short), so the hips sit exactly on the seat."""
    d = 1 if face != 'l' else -1
    probe = _cairo.Context(_cairo.RecordingSurface(_cairo.CONTENT_COLOR_ALPHA, None))
    probe.set_matrix(ctx.get_matrix())
    E.HIPPT.clear()
    draw_person(probe, P, O, x, y, h, face, t, act, ex, phase=phase)
    hy = probe.device_to_user(*E.HIPPT['p'])[1] if 'p' in E.HIPPT else y - 0.47 * h
    drop = seat_y - hy
    ctx.save(); ctx.rectangle(0, 0, W, seat_y + 0.012 * h); ctx.clip()
    ctx.translate(x, seat_y); ctx.rotate(d * lean); ctx.translate(-x, -seat_y)
    if grips:
        grip(ctx, *grips)
    draw_person(ctx, P, O, x, y + drop, h, face, t, act, ex, phase=phase)
    E.REACH.clear()
    ctx.restore()
    return (x, seat_y)


def ride(ctx, kind, P, O, x, y, h, face, t, ex, phase=0.0, color='#e63946', moving=True):
    m = h / 1.8; d = 1 if face != 'l' else -1
    spd = 9.0 if moving else 0.0
    bob = (0.012 * m * math.sin(t * 20)) if moving else 0
    if kind == 'moto':
        r = 0.33 * m; rx, fx = x - d * 0.72 * m, x + d * 0.75 * m
        if moving:
            for k in range(3):                                             # exhaust puffs
                p = (t * 2 + k / 3) % 1
                fill_ellipse(ctx, rx - d * (0.3 + p * 0.8) * m, y - 0.35 * m - p * 0.2 * m, (0.05 + p * 0.12) * m, (0.04 + p * 0.1) * m, '#adb5bd', 0.4 * (1 - p))
        _wheel(ctx, rx, y - r, r, t, spd * m); _wheel(ctx, fx, y - r, r, t, spd * m)
        seat_y = y - 0.82 * m + bob
        bar = (x + d * float(os.environ.get('MOTO_BX', 0.6)) * m, y - float(os.environ.get('MOTO_BY', 1.1)) * m + bob)
        poly(ctx, [(rx, y - r), (x - d * 0.1 * m, y - 0.38 * m), (fx, y - r)], None)
        line(ctx, rx, y - r, x + d * 0.1 * m, y - 0.4 * m, 0.06 * m, '#495057'); line(ctx, x + d * 0.1 * m, y - 0.4 * m, fx, y - r, 0.06 * m, '#495057')
        line(ctx, fx, y - r, x + d * 0.55 * m, y - 1.0 * m + bob, 0.05 * m, '#adb5bd')            # fork
        line(ctx, x + d * 0.52 * m, y - 1.0 * m + bob, bar[0] - d * 0.08 * m, bar[1], 0.04 * m, '#111')   # bars
        fill_rrect(ctx, bar[0] - 0.05 * m, bar[1] - 0.025 * m, 0.1 * m, 0.05 * m, 0.02 * m, '#111')      # grip
        fill_rrect(ctx, x - 0.35 * m, y - 0.55 * m + bob, 0.7 * m, 0.25 * m, 0.08 * m, '#343a40')   # engine
        line(ctx, x - d * 0.2 * m, y - 0.35 * m, rx - d * 0.25 * m, y - 0.42 * m, 0.07 * m, '#ced4da')    # pipe
        ctx.save(); ctx.translate(x + d * 0.15 * m, y - 0.85 * m + bob); ctx.scale(d, 1)
        poly(ctx, [(-0.25 * m, 0), (0.35 * m, -0.05 * m), (0.42 * m, 0.12 * m), (-0.2 * m, 0.16 * m)], color)   # tank
        rect(ctx, -0.15 * m, 0.02 * m, 0.4 * m, 0.03 * m, '#ffffff', 0.5)
        ctx.restore()
        hip = _rider(ctx, P, O, x - d * 0.2 * m, y + bob, h, 'r' if d > 0 else 'l', t, ex, phase, seat_y,
                     grips=((bar[0] + d * 0.02 * m, bar[1] + 0.02 * m), (bar[0] - d * 0.06 * m, bar[1])), lean=0.22)
        fill_ellipse(ctx, x + d * 0.78 * m, y - 0.76 * m + bob, 0.08 * m, 0.07 * m, '#fff3b0')
        _leg(ctx, O, (hip[0] - d * 0.02 * m, seat_y - 0.06 * m), (x + d * 0.34 * m, y - 0.74 * m + bob), (x + d * 0.2 * m, y - 0.42 * m), m)
    elif kind == 'bicycle':
        r = 0.32 * m; rx, fx = x - d * 0.55 * m, x + d * 0.55 * m
        _wheel(ctx, rx, y - r, r, t, spd * 0.6 * m, rim='#ced4da'); _wheel(ctx, fx, y - r, r, t, spd * 0.6 * m, rim='#ced4da')
        seat_y = y - 0.95 * m
        bar = (x + d * 0.42 * m, y - 1.05 * m)
        hip = _rider(ctx, P, O, x - d * 0.18 * m, y, h, 'r' if d > 0 else 'l', t, ex, phase, seat_y,
                     grips=((bar[0] + d * 0.03 * m, bar[1] + 0.02 * m), (bar[0] - d * 0.05 * m, bar[1])), lean=0.3)
        for a_, b_ in (((rx, y - r), (x, y - 0.35 * m)), ((x, y - 0.35 * m), (fx, y - r)), ((x, y - 0.35 * m), (x - d * 0.18 * m, seat_y)),
                       ((x - d * 0.18 * m, seat_y), (x + d * 0.42 * m, y - 0.92 * m)), ((fx, y - r), bar)):
            line(ctx, a_[0], a_[1], b_[0], b_[1], 0.04 * m, color)
        pa = t * 6
        line(ctx, bar[0] - d * 0.08 * m, bar[1], bar[0] + d * 0.06 * m, bar[1] + 0.02 * m, 0.05 * m, '#111')       # handlebar
        for s_ in (PI, 0):
            fx_, fy_ = x + math.cos(pa + s_) * 0.17 * m, y - 0.35 * m + math.sin(pa + s_) * 0.17 * m
            _leg(ctx, O, (hip[0], seat_y), ((hip[0] + fx_) / 2 + d * 0.22 * m, (seat_y + fy_) / 2 - 0.05 * m), (fx_, fy_), m)
    elif kind == 'skateboard':
        sw = 0.05 * math.sin(t * 2)
        fill_rrect(ctx, x - 0.42 * m, y - 0.14 * m, 0.84 * m, 0.05 * m, 0.03 * m, color)
        for sx in (-0.28, 0.28):
            _wheel(ctx, x + sx * m, y - 0.04 * m, 0.04 * m, t, spd * m, rim='#ffd166', tyre='#f8f9fa')
        ctx.save(); ctx.translate(x, y - 0.14 * m); ctx.rotate(sw)
        draw_person(ctx, P, O, 0, 0, h, 'r' if d > 0 else 'l', t, 'shrug', ex, phase=phase)
        ctx.restore()
    elif kind == 'boat':
        wy = y - 0.15 * m
        seat_y = wy - 0.75 * m + 0.03 * m * math.sin(t * 3)
        bob_ = 0.03 * m * math.sin(t * 3)
        wh = (x + d * 0.1 * m, wy - 1.0 * m + bob_)
        _rider(ctx, P, O, x - d * 0.4 * m, y + bob_, h, 'r' if d > 0 else 'l', t, ex, phase, seat_y,
               grips=((wh[0], wh[1] + 0.08 * m), (wh[0] - d * 0.05 * m, wh[1] - 0.08 * m)), lean=0.08)
        ctx.arc(wh[0], wh[1], 0.14 * m, 0, 2 * PI); ctx.set_line_width(0.035 * m); col(ctx, '#111'); ctx.stroke()
        ctx.save(); ctx.translate(x, wy + 0.03 * m * math.sin(t * 3)); ctx.rotate(-d * 0.03); ctx.scale(d, 1)
        poly(ctx, [(-2.4 * m, -0.7 * m), (2.2 * m, -0.7 * m), (3.0 * m, -0.9 * m), (1.8 * m, 0.1 * m), (-2.3 * m, 0.1 * m)], '#f8f9fa')
        rect(ctx, -2.3 * m, -0.4 * m, 4.3 * m, 0.12 * m, color)
        poly(ctx, [(0.3 * m, -0.7 * m), (0.9 * m, -0.7 * m), (0.6 * m, -1.15 * m), (0.35 * m, -1.15 * m)], '#a8dadc', 0.7)
        ctx.restore()
        for k in range(10):
            p = (t * 1.5 + k / 10) % 1
            fill_ellipse(ctx, x - d * (2.4 + p * 2.5) * m, wy + 0.05 * m, (0.1 + p * 0.3) * m, 0.05 * m, '#ffffff', 0.6 * (1 - p))


CAR_STYLES = ('lowrider', 'sports', 'sedan', 'convertible', 'limo', 'police', 'suv', 'classic')


def drive(ctx, style, P, O, x, y, h, face, t, ex, phase=0.0, color='#7b2cbf', moving=True, passenger=None, hop=False):
    """Side view car at real size (4.8 m long) with the driver visible in the window, hands on the wheel."""
    m = h / 1.8; d = 1 if face != 'l' else -1
    L = {'limo': 7.5, 'sports': 4.4, 'suv': 4.9}.get(style, 4.8)
    roof = {'sports': 1.15, 'suv': 1.75, 'convertible': 0.0}.get(style, 1.38)
    belt = {'sports': 0.78, 'suv': 1.05}.get(style, 0.88)
    bounce = (0.18 * m * abs(math.sin(t * 3.2)) if hop else 0.01 * m * math.sin(t * 15) if moving else 0)
    by = y - bounce
    r = 0.36 * m if style != 'suv' else 0.42 * m
    xs = lambda X: x + d * X * m
    # cabin interior
    if roof:
        poly(ctx, [(xs(-0.9), by - belt * m), (xs(-0.55), by - roof * m), (xs(0.75), by - roof * m), (xs(1.25), by - belt * m)], '#1a1a1a')
    drv_x = xs(0.35)
    seat_y = by - 0.35 * m
    ctx.save(); ctx.rectangle(0, 0, W, by - belt * m + 1); ctx.clip()
    if passenger:
        P2, O2, ex2 = passenger
        draw_person(ctx, P2, O2, xs(-0.35), seat_y + 0.47 * h, h, 'r' if d > 0 else 'l', t, 'stand', ex2, phase=phase + 0.4)
    wc = (xs(0.72), by - 1.0 * m)
    grip(ctx, (wc[0] - d * 0.02 * m, wc[1] + 0.13 * m), (wc[0] + d * 0.13 * m, wc[1] + 0.03 * m))
    draw_person(ctx, P, O, drv_x, seat_y + 0.47 * h, h, 'r' if d > 0 else 'l', t, 'steer', ex, phase=phase)
    E.REACH.clear()
    ctx.restore()
    if roof:     # glass tint + pillars
        poly(ctx, [(xs(-0.9), by - belt * m), (xs(-0.55), by - roof * m), (xs(0.75), by - roof * m), (xs(1.25), by - belt * m)], '#a8dadc', 0.12)
        for X0, X1 in ((-0.9, -0.55), (1.25, 0.75), (0.2, 0.2)):
            line(ctx, xs(X0), by - belt * m, xs(X1), by - roof * m, 0.07 * m, color if style != 'police' else '#111')
        line(ctx, xs(-0.55), by - roof * m, xs(0.75), by - roof * m, 0.08 * m, color if style != 'police' else '#111')
    else:        # convertible windshield
        line(ctx, xs(1.25), by - belt * m, xs(0.9), by - 1.2 * m, 0.05 * m, '#adb5bd')
    ctx.arc(xs(0.72), by - 1.0 * m, 0.18 * m, 0, 2 * PI); ctx.set_line_width(0.04 * m); col(ctx, '#111'); ctx.stroke()   # wheel
    # body
    body = [(xs(-L / 2), by - 0.35 * m), (xs(-L / 2 + 0.1), by - belt * m - 0.05 * m), (xs(L / 2 - 1.0), by - belt * m),
            (xs(L / 2 - 0.05), by - 0.72 * m), (xs(L / 2), by - 0.35 * m)]
    if style == 'sports':
        body = [(xs(-L / 2), by - 0.32 * m), (xs(-L / 2 + 0.1), by - belt * m), (xs(1.3), by - belt * m), (xs(L / 2), by - 0.5 * m), (xs(L / 2), by - 0.3 * m)]
    fill = _lgrad(0, by - belt * m, 0, by - 0.2 * m, [(0, _mix(color, '#ffffff', 0.35)), (0.5, color), (1, _mix(color, '#000000', 0.45))])
    ctx.move_to(*body[0])
    for p in body[1:]:
        ctx.line_to(*p)
    ctx.line_to(xs(L / 2), by - 0.22 * m); ctx.line_to(xs(-L / 2), by - 0.22 * m); ctx.close_path()
    ctx.set_source(fill); ctx.fill_preserve(); ctx.set_line_width(2.5); col(ctx, '#111'); ctx.stroke()
    if style == 'police':
        rect(ctx, min(xs(-1.2), xs(1.2)), by - 0.68 * m, 2.4 * m, 0.3 * m, '#f8f9fa')
        text(ctx, 'POLICE', x, by - 0.53 * m, max(10, int(0.2 * m)), '#1d3557', family='Anton')
        on = int(t * 6) % 2
        fill_rrect(ctx, xs(-0.2) - 0.25 * m, by - roof * m - 0.12 * m, 0.25 * m, 0.1 * m, 2, '#e63946' if on else '#5c0a0f')
        fill_rrect(ctx, xs(-0.2), by - roof * m - 0.12 * m, 0.25 * m, 0.1 * m, 2, '#1d4ed8' if not on else '#0b1d4f')
    else:
        line(ctx, xs(-L / 2 + 0.3), by - 0.6 * m, xs(L / 2 - 0.3), by - 0.62 * m, 0.03 * m, '#ffffff', 0.6)    # chrome trim
    fill_ellipse(ctx, xs(L / 2 - 0.08), by - 0.5 * m, 0.08 * m, 0.06 * m, '#fff3b0')
    fill_ellipse(ctx, xs(-L / 2 + 0.06), by - 0.5 * m, 0.06 * m, 0.06 * m, '#e63946')
    for X in (-L / 2 + 0.95, L / 2 - 0.95):
        _wheel(ctx, xs(X), y - r, r, t, (9.0 if moving else 0) * m, rim='#ffd166' if style in ('lowrider', 'classic') else '#ced4da')
    if moving:
        for k in range(4):
            p = (t * 1.8 + k / 4) % 1
            line(ctx, xs(-L / 2 - 0.3 - p * 2.0), by - (0.4 + k * 0.25) * m, xs(-L / 2 - 0.8 - p * 2.0), by - (0.4 + k * 0.25) * m, 3, '#ffffff', 0.4 * (1 - p))


# ------------------------------------------------------------------ sets (real scale; weather shows in windows / sky)
def office_set(ctx, t):
    _setk(1215)
    m = ppm(KW); top = KW - 3.0 * m
    wall(ctx, top, '#d8e2dc', '#c5d1cc', trim='#adb5bd', ceil_c='#f1f3f5')
    sky_window(ctx, t, floor_x(-2.6, KW) - 1.6 * m, KW - 2.6 * m, 3.2 * m, 1.9 * m, blinds=False)
    for X in (3.2,):                                       # bookshelf 1.2 x 2.1 m
        bx = floor_x(X, KW) - 0.6 * m; rect(ctx, bx, KW - 2.1 * m, 1.2 * m, 2.1 * m, '#6f4518')
        for k in range(4):
            rect(ctx, bx, KW - 2.1 * m + (k + 1) * 0.5 * m, 1.2 * m, 0.04 * m, '#3e2614')
            for j in range(7):
                rect(ctx, bx + 0.05 * m + j * 0.16 * m, KW - 2.1 * m + k * 0.5 * m + 0.2 * m, 0.1 * m, 0.3 * m, ('#9b2226', '#005f73', '#ee9b00', '#3a5a40')[(j + k) % 4])
    plaque_award(ctx, floor_x(1.4, KW), KW - 1.8 * m, 0.7 * m, 'PLATINUM', 'platinum', t)
    plaque_award(ctx, floor_x(5.2, KW), KW - 1.8 * m, 0.7 * m, 'GOLD', 'gold', t)
    door(ctx, -5.6, label='CEO')
    plant(ctx, 5.6)
    floor_carpet(ctx, '#5c677d')


def courtroom_set(ctx, t):
    _setk(1150)
    m = ppm(KW); top = KW - 5.5 * m
    wall(ctx, top, '#6f4518', '#5c3a21', trim='#d4af37', ceil_c='#2b1a10')
    for k in range(-6, 7):
        cx = floor_x(k * 1.0, KW); rect(ctx, cx - 0.42 * m, top + 0.4 * m, 0.84 * m, KW - top - 0.6 * m, '#7a4f2a' if k % 2 else '#6b4423')
    for X in (-4.4, 4.4):
        sky_window(ctx, t, floor_x(X, KW) - 0.7 * m, KW - 4.6 * m, 1.4 * m, 2.8 * m, frame='#d4af37', city=False)
    sx_, sy_ = 540, KW - 4.3 * m                      # court seal 1.1 m (generic scales of justice)
    fill_ellipse(ctx, sx_, sy_, 0.55 * m, 0.55 * m, '#d4af37'); fill_ellipse(ctx, sx_, sy_, 0.45 * m, 0.45 * m, '#5c3a21')
    _scales(ctx, sx_, sy_, 0.25 * m, '#d4af37')
    text(ctx, 'HALL OF JUSTICE', 540, KW - 3.55 * m, max(10, int(0.22 * m)), '#d4af37', family='Bebas Neue')
    rect(ctx, 540 - 2.0 * m, KW - 0.6 * m, 4.0 * m, 0.6 * m, '#4a2e1c')          # raised judge platform
    floor_planks(ctx, '#3b2a20', '#1f140d')
    jy = KW + 120; jm = ppm(jy)                                                   # jury box (left) with silhouettes
    jx = floor_x(-4.2, jy)
    for k in range(4):
        fill_ellipse(ctx, jx - 0.9 * jm + k * 0.6 * jm, jy - 1.25 * jm, 0.13 * jm, 0.16 * jm, '#2b1a10')
        fill_rrect(ctx, jx - 1.1 * jm + k * 0.6 * jm, jy - 1.1 * jm, 0.4 * jm, 0.4 * jm, 0.1 * jm, '#2b1a10')
    rect(ctx, jx - 1.3 * jm, jy - 0.85 * jm, 2.6 * jm, 0.85 * jm, '#5c3a21'); rect(ctx, jx - 1.3 * jm, jy - 0.9 * jm, 2.6 * jm, 0.07 * jm, '#8b5a2b')
    text(ctx, 'JURY', jx, jy - 0.45 * jm, max(9, int(0.16 * jm)), '#d4b483')
    ry = 1430; rm = ppm(ry)                                                        # bar rail
    rect(ctx, 0, ry - 0.9 * rm, W, 0.07 * rm, '#8b5a2b')
    for k in range(-14, 15):
        rect(ctx, floor_x(k * 0.35, ry) - 0.02 * rm, ry - 0.85 * rm, 0.04 * rm, 0.85 * rm, '#6f4518')


def interrogation_set(ctx, t):
    _setk(1230)
    m = ppm(KW); top = KW - 2.8 * m
    wall(ctx, top, '#6c757d', '#495057', trim='#343a40', ceil_c='#343a40', lights='bulb')
    rect(ctx, floor_x(-1.5, KW), KW - 2.1 * m, 3.0 * m, 1.2 * m, '#11151a')           # one-way mirror
    rect(ctx, floor_x(-1.5, KW), KW - 2.1 * m, 3.0 * m, 1.2 * m, '#a8dadc', 0.08)
    poly(ctx, [(540, top + 0.2 * m), (540 - 0.35 * m, top + 0.6 * m), (540 + 0.35 * m, top + 0.6 * m)], '#212529')
    radial_glow(ctx, 540, top + 0.62 * m, 3.2 * m, '#fff3b0', 0.22 + 0.03 * math.sin(t * 40))
    door(ctx, 4.6, color='#495057', label='INTERVIEW 2', frame='#343a40')
    floor_tiles(ctx, '#495057', '#3d444b', 1.2)


def cell_set(ctx, t):
    _setk(1240)
    m = ppm(KW); top = KW - 3.0 * m
    wall(ctx, top, '#adb5bd', '#868e96', trim='#6c757d', lights='bulb')
    sky_window(ctx, t, 540 - 0.35 * m, KW - 2.5 * m, 0.7 * m, 0.4 * m, city=False, frame='#495057')
    rect(ctx, floor_x(-3.5, KW), KW - 0.55 * m, 2.0 * m, 0.12 * m, '#6c757d')               # bunk
    rect(ctx, floor_x(-3.5, KW), KW - 0.5 * m, 2.0 * m, 0.08 * m, '#f8f9fa')
    floor_tiles(ctx, '#6c757d', '#5c636a', 1.0)


def cell_bars(ctx, t, tg=0, li=0, pos=None):        # use as G['front'] to put everyone behind bars
    for k in range(18):
        x = 175 + k * 43
        rect(ctx, x - 5, 380, 10, 1450, '#495057'); rect(ctx, x - 5, 380, 3, 1450, '#ced4da', 0.6)
    rect(ctx, 160, 900, 760, 14, '#495057')


def studio_set(ctx, t):
    _setk(1210)
    m = ppm(KW); top = KW - 3.2 * m
    wall(ctx, top, '#2b2d42', '#1d1e30', trim='#8d99ae')
    for X in range(-6, 7):                                    # acoustic foam
        for r in range(4):
            fill_rrect(ctx, floor_x(X * 0.9, KW) - 0.38 * m, top + 0.3 * m + r * 0.65 * m, 0.76 * m, 0.55 * m, 4, '#3a3d55' if (X + r) % 2 else '#33354a')
    rect(ctx, floor_x(-1.6, KW), KW - 2.3 * m, 3.2 * m, 1.3 * m, '#0b0c10')                 # booth glass
    rect(ctx, floor_x(-1.6, KW), KW - 2.3 * m, 3.2 * m, 1.3 * m, '#a8dadc', 0.08)
    neon_sign(ctx, 'ON AIR', 540, KW - 2.65 * m, max(14, int(0.28 * m)), '#ff006e', t)
    album_wall(ctx, floor_x(3.0, KW), KW - 2.6 * m, 2, 2, 0.6 * m, DEMO_COVERS[:4], t)
    floor_planks(ctx, '#2b2b2b', '#111111')


def barbershop_set(ctx, t):
    _setk(1210)
    m = ppm(KW); top = KW - 3.0 * m
    wall(ctx, top, '#f8f9fa', '#e9ecef', trim='#e63946')
    rect(ctx, 0, KW - 1.0 * m, W, 1.0 * m, '#1d3557')
    for X in (-3.0, 0.0, 3.0):                                # mirrors 1 x 1.2 m
        cx = floor_x(X, KW); fill_rrect(ctx, cx - 0.5 * m, KW - 2.4 * m, 1.0 * m, 1.2 * m, 6, '#a8dadc')
        poly(ctx, [(cx - 0.4 * m, KW - 2.3 * m), (cx - 0.1 * m, KW - 2.3 * m), (cx - 0.45 * m, KW - 1.4 * m)], '#ffffff', 0.35)
    px = floor_x(5.6, KW)                                     # spinning pole
    fill_rrect(ctx, px - 0.12 * m, KW - 2.6 * m, 0.24 * m, 1.0 * m, 6, '#f8f9fa')
    ctx.save(); ctx.rectangle(px - 0.12 * m, KW - 2.6 * m, 0.24 * m, 1.0 * m); ctx.clip()
    for k in range(-4, 8):
        yy = KW - 2.6 * m + ((k * 0.25 + t * 0.3) % 2.5) * m * 0.6
        line(ctx, px - 0.2 * m, yy, px + 0.2 * m, yy - 0.15 * m, 0.06 * m, '#e63946' if k % 2 else '#1d4ed8')
    ctx.restore()
    neon_sign(ctx, 'FRESH CUTS', floor_x(-5.0, KW), KW - 2.5 * m, max(12, int(0.22 * m)), '#00f5d4', t)
    floor_tiles(ctx, '#111111', '#f8f9fa', 0.6)


def club_set(ctx, t):
    _setk(1170)
    vgrad(ctx, 0, 0, W, KW, [(0, '#10002b'), (1, '#3c096c')])
    for k in range(6):
        a = math.sin(t * 0.9 + k) * 0.5
        poly(ctx, [(180 + k * 145, 380), (180 + k * 145 + math.sin(a) * 900 - 60, KW), (180 + k * 145 + math.sin(a) * 900 + 60, KW)],
             ('#f72585', '#4cc9f0', '#ffd60a')[k % 3], 0.12)
    m = ppm(KW)
    rect(ctx, 0, KW - 1.1 * m, W, 1.1 * m, '#240046'); rect(ctx, 0, KW - 1.1 * m, W, 0.06 * m, '#c77dff')
    for k in range(9):                                        # bottles on the back bar
        bx = floor_x(-5 + k * 1.25, KW); fill_rrect(ctx, bx - 0.05 * m, KW - 1.45 * m, 0.1 * m, 0.33 * m, 2, ('#2d6a4f', '#ffd166', '#e63946')[k % 3])
    neon_sign(ctx, 'VIP', floor_x(-3.5, KW), KW - 3.4 * m, max(30, int(1.0 * m)), '#ffd60a', t)
    neon_sign(ctx, 'AFTER DARK', floor_x(3.4, KW), KW - 3.4 * m, max(26, int(0.7 * m)), '#4cc9f0', t)
    ball = (540, 430); fill_ellipse(ctx, *ball, 0.35 * m, 0.35 * m, '#ced4da')
    for k in range(10):
        a = t + k; fill_ellipse(ctx, ball[0] + math.cos(a) * 0.2 * m, ball[1] + math.sin(a * 1.3) * 0.2 * m, 3, 3, '#ffffff')
    floor_tiles(ctx, '#3c096c', '#5a189a', 1.0)
    for k in range(12):
        fill_ellipse(ctx, 180 + (k * 97 + t * 60) % 720, 1250 + (k * 53) % 500, 18, 6, ('#f72585', '#4cc9f0', '#ffd60a')[k % 3], 0.25)


def hospital_set(ctx, t):
    _setk(1220)
    m = ppm(KW); top = KW - 2.9 * m
    wall(ctx, top, '#e9f5f2', '#d8eee9', trim='#74c69d', ceil_c='#f8f9fa')
    sky_window(ctx, t, floor_x(-3.3, KW) - 0.8 * m, KW - 2.3 * m, 1.6 * m, 1.2 * m, blinds=True)
    mx = floor_x(2.6, KW)                                      # heart monitor
    fill_rrect(ctx, mx - 0.35 * m, KW - 2.0 * m, 0.7 * m, 0.5 * m, 4, '#111')
    pts = [(mx - 0.3 * m + k * 0.6 * m / 40, KW - 1.75 * m - (0.15 * m if (k + int(t * 20)) % 13 == 0 else 0)) for k in range(40)]
    for a_, b_ in zip(pts, pts[1:]):
        line(ctx, a_[0], a_[1], b_[0], b_[1], 2, '#52b788')
    rect(ctx, floor_x(4.4, KW), KW - 2.0 * m, 0.04 * m + 1, 2.0 * m, '#adb5bd'); fill_rrect(ctx, floor_x(4.4, KW) - 0.12 * m, KW - 1.9 * m, 0.24 * m, 0.32 * m, 4, '#caf0f8', 0.8)
    door(ctx, -5.8, color='#adb5bd', label='ICU', frame='#74c69d')
    floor_tiles(ctx, '#e9ecef', '#dee2e6', 0.8)


def street_night(ctx, t, speed=0.0):
    _setk(1150)
    """City street at night (for driving / walking). speed > 0 scrolls the buildings past (camera follows a car)."""
    vgrad(ctx, 0, 0, W, 1000, [(0, '#03045e'), (1, '#1b263b')])
    m = ppm(KW); off = (t * speed * m) % (12 * m)
    rr = random.Random(5)
    for k in range(-2, 8):
        bw = 6 * m; bx = k * bw - off * 0.5; bh = rr.uniform(9, 16) * m
        rect(ctx, bx, KW - bh, bw - 4, bh, '#0d1b2a')
        for wy in range(int(KW - bh + 10), int(KW - 30), int(1.2 * m) or 10):
            for wxp in range(int(bx + 0.5 * m), int(bx + bw - 0.5 * m), int(1.1 * m) or 10):
                if rr.random() < 0.4:
                    rect(ctx, wxp, wy, 0.5 * m, 0.6 * m, '#ffd166', 0.7)
    for k in range(-1, 6):                                       # street lamps every 12 m
        lx = k * 12 * m * 0.5 - off * 0.5 + 3 * m
        rect(ctx, lx, KW - 5 * m, 0.12 * m, 5 * m, '#495057'); fill_ellipse(ctx, lx + 0.4 * m, KW - 5 * m, 0.25 * m, 0.1 * m, '#fff3b0')
        poly(ctx, [(lx + 0.3 * m, KW - 5 * m), (lx - 1.0 * m, KW), (lx + 1.6 * m, KW)], '#fff3b0', 0.07)
    rect(ctx, 0, KW, W, 0.5 * m, '#6c757d')                          # sidewalk
    rect(ctx, 0, KW + 0.5 * m, W, H - KW, '#212529')                   # road
    ry = 1500
    for k in range(-2, 12):
        dx = (k * 3 * ppm(ry) - t * speed * ppm(ry) * 2) % (W + 6 * ppm(ry)) - 3 * ppm(ry)
        rect(ctx, dx, ry, 1.5 * ppm(ry), 0.12 * ppm(ry), '#ffd166')
    puddle_fx(ctx, t, NOW['tg'], 1300, 1800) if WX['w'] in ('rain', 'storm') else None


def highway(ctx, t):
    _setk(1150)
    """Open highway at dusk with mountains; the ground scrolls (for motorcycles / cars on the move)."""
    vgrad(ctx, 0, 0, W, 1000, [(0, '#3a0ca3'), (0.6, '#f72585'), (1, '#ffb703')] if WX['w'] not in ('rain', 'storm', 'snow', 'fog')
          else [(0, '#212529'), (1, '#495057')])
    poly(ctx, [(0, 960), (200, 820), (380, 930), (600, 780), (820, 920), (1080, 840), (1080, 1000), (0, 1000)], '#240046', 0.9)
    rect(ctx, 0, 1000, W, H - 1000, '#2b2d42')
    for k in range(-1, 14):                                       # scrolling dashes in perspective
        z = ((k * 2.0 - t * 14) % 26) + 2.2
        y_ = HORIZON + 2500 / z
        if y_ > 1000:
            line(ctx, floor_x(0, y_) - 0.0, y_, floor_x(0, y_), y_ + 12 * 3 / z * 3, max(2, 30 / z), '#ffd166')
    for k in range(8):                                            # roadside poles whizzing past
        z = ((k * 3.0 - t * 14) % 24) + 2.2
        y_ = HORIZON + 2500 / z
        if y_ > 1000:
            px = floor_x(-7, y_); rect(ctx, px, y_ - 2.0 * ppm(y_), max(2, 0.12 * ppm(y_)), 2.0 * ppm(y_), '#adb5bd')


def marina(ctx, t):
    _setk(1150)
    vgrad(ctx, 0, 0, W, 1060, [(0, '#48cae4'), (1, '#caf0f8')] if WX['w'] in ('sunny', 'clear') else [(0, '#343a40'), (1, '#6c757d')])
    if WX['w'] in ('sunny', 'clear'):
        fill_ellipse(ctx, 820, 520, 70, 70, '#ffd166'); radial_glow(ctx, 820, 520, 220, '#ffd166', 0.4)
    poly(ctx, [(0, 1000), (300, 960), (650, 990), (1080, 950), (1080, 1060), (0, 1060)], '#2d6a4f')
    vgrad(ctx, 0, 1060, W, H - 1060, [(0, '#0096c7'), (1, '#023e8a')])
    for k in range(40):
        yy = 1080 + (k * 37) % 800; xx = (k * 131 + t * 30 * (1 + k % 3)) % (W + 100) - 50
        line(ctx, xx, yy, xx + 30, yy, 2, '#caf0f8', 0.5)


def jet_cabin(ctx, t):
    _setk(1230)
    vgrad(ctx, 0, 0, W, H, [(0, '#f1e9da'), (1, '#e3d5b8')])
    m = ppm(KW)
    ctx.save(); ctx.translate(540, KW - 1.6 * m)
    for X in (-2.2, 0.0, 2.2):                                    # oval windows 0.35 x 0.5 m with clouds passing
        cx = X * m; fill_ellipse(ctx, cx, 0, 0.22 * m, 0.3 * m, '#ced4da')
        ctx.save(); ellipse(ctx, cx, 0, 0.18 * m, 0.26 * m); ctx.clip()
        vgrad(ctx, cx - 0.2 * m, -0.3 * m, 0.4 * m, 0.6 * m, [(0, '#48cae4'), (1, '#caf0f8')])
        for k in range(3):
            fill_ellipse(ctx, cx + ((k * 0.3 - t * 0.4) % 0.9 - 0.45) * m, 0.05 * m * k, 0.15 * m, 0.06 * m, '#ffffff', 0.9)
        ctx.restore()
    ctx.restore()
    rect(ctx, 0, KW - 3.0 * m, W, 0.3 * m, '#d4c4a8')
    floor_carpet(ctx, '#495057')
    text(ctx, 'PRIVATE', 540, KW - 2.8 * m, max(10, int(0.16 * m)), '#8d6e3f', family='Bebas Neue')


def record_store(ctx, t):
    _setk(1200)
    m = ppm(KW); top = KW - 3.2 * m
    wall(ctx, top, '#ffe8d6', '#ffd7ba', trim='#e63946')
    album_wall(ctx, 175, KW - 3.0 * m, 7, 3, 0.75 * m, (DEMO_COVERS * 3)[:21], t, gap=0.16 * m)
    neon_sign(ctx, 'NEW RELEASES', 540, top + 0.05 * m, max(12, int(0.25 * m)), '#ff006e', t)
    for X in (-3.0, 0.0, 3.0):                                     # crates 1.2 x 0.8 m
        cx = floor_x(X, KW + 60); mm = ppm(KW + 60)
        rect(ctx, cx - 0.6 * mm, KW + 60 - 0.8 * mm, 1.2 * mm, 0.8 * mm, '#9c6644')
        for k in range(6):
            rect(ctx, cx - 0.55 * mm + k * 0.18 * mm, KW + 60 - 1.0 * mm, 0.14 * mm, 0.3 * mm, ('#111', '#e63946', '#ffd166')[k % 3])
    floor_planks(ctx, '#bc8a5f', '#8b5e34', KW)


def church_set(ctx, t):
    _setk(1150)
    m = ppm(KW); top = KW - 7.0 * m
    wall(ctx, max(380, top), '#e9d8a6', '#d4b483', trim='#b08968')
    for X in (-3.6, 3.6):                                          # stained glass 1.2 x 3.6 m
        cx = floor_x(X, KW); x0, y0, w_, h_ = cx - 0.6 * m, KW - 4.6 * m, 1.2 * m, 3.6 * m
        ctx.save(); ctx.move_to(x0, y0 + h_); ctx.line_to(x0, y0 + 0.6 * m); ctx.arc(cx, y0 + 0.6 * m, 0.6 * m, PI, 0); ctx.line_to(x0 + w_, y0 + h_); ctx.close_path(); ctx.clip()
        for r in range(8):
            for c in range(3):
                rect(ctx, x0 + c * w_ / 3, y0 + r * h_ / 8, w_ / 3, h_ / 8, ('#e63946', '#3a86ff', '#ffbe0b', '#2a9d8f')[(r + c) % 4], 0.85)
        ctx.restore()
    cx = 540; rect(ctx, cx - 0.06 * m, KW - 3.6 * m, 0.12 * m, 1.3 * m, '#b08968'); rect(ctx, cx - 0.4 * m, KW - 3.2 * m, 0.8 * m, 0.12 * m, '#b08968')
    rect(ctx, cx - 0.9 * m, KW - 1.1 * m, 1.8 * m, 1.1 * m, '#6f4518')                     # pulpit
    floor_carpet(ctx, '#7b2c3b')


def rooftop(ctx, t):
    _setk(1150)
    vgrad(ctx, 0, 0, W, 1050, [(0, '#03045e'), (1, '#3a0ca3')] if WX['w'] != 'sunny' else [(0, '#48cae4'), (1, '#caf0f8')])
    rr = random.Random(11); bx = -20
    while bx < W:
        bw = rr.uniform(40, 110); bh = rr.uniform(120, 420)
        rect(ctx, bx, 1050 - bh, bw, bh, '#10002b')
        for wy in range(int(1050 - bh + 8), 1045, 14):
            for wxp in range(int(bx + 5), int(bx + bw - 5), 12):
                if rr.random() < 0.3:
                    rect(ctx, wxp, wy, 4, 6, '#ffd166', 0.8)
        bx += bw + 4
    helicopter(ctx, 300 + 80 * math.sin(t * 0.3), 560, 0.9, t)
    rect(ctx, 0, 1050, W, H - 1050, '#495057')
    m = ppm(1300); fill_ellipse(ctx, 540, 1300, 3.0 * m, 0.7 * m, '#343a40'); text(ctx, 'H', 540, 1300, int(0.9 * m), '#ffd166', family='Anton')
    rect(ctx, 0, 1050, W, 0.08 * ppm(1050) + 6, '#adb5bd')


def helicopter(ctx, x, y, s, t, c='#111111'):
    fill_rrect(ctx, x - 70 * s, y - 25 * s, 120 * s, 50 * s, 25 * s, c)
    fill_rrect(ctx, x + 10 * s, y - 18 * s, 35 * s, 25 * s, 10 * s, '#a8dadc', 0.8)
    rect(ctx, x - 170 * s, y - 8 * s, 110 * s, 10 * s, c); rect(ctx, x - 175 * s, y - 26 * s, 12 * s, 30 * s, c)
    rect(ctx, x - 50 * s, y + 30 * s, 100 * s, 5 * s, c)
    L = 150 * s * abs(math.cos(t * 25)); line(ctx, x - L, y - 32 * s, x + L, y - 32 * s, 4 * s, '#495057')
    fill_ellipse(ctx, x + 40 * s, y + 10 * s, 5 * s, 5 * s, '#e63946' if int(t * 3) % 2 else '#5c0a0f')


DEMO_COVERS = [
    dict(title='The Come Up', artist='Shaolin Kings', style='portrait', pal=('#e63946', '#ffd166', '#111111')),
    dict(title='Concrete Rain', artist='Rozay Way', style='chrome', pal=('#1b263b', '#4cc9f0', '#111111')),
    dict(title='Back Alley Gospel', artist='Bricks', style='graffiti', pal=('#ff006e', '#ffbe0b', '#111111')),
    dict(title='Gold Teeth', artist='Hov City', style='gold', pal=('#111111', '#d4af37', '#ffffff')),
    dict(title='Midnight Drive', artist='Neon Saints', style='neon', pal=('#f72585', '#4cc9f0', '#111111')),
    dict(title='Summer 94', artist='Boogie Down', style='retro', pal=('#fb5607', '#ffbe0b', '#3a0ca3')),
    dict(title='Stay Hungry', artist='Lex Ave', style='minimal', pal=('#ffd60a', '#111111', '#111111')),
    dict(title='No Sleep', artist='Corner Boys', style='street', pal=('#495057', '#ffd166', '#111111')),
    dict(title='Two Faces', artist='Mirror Man', style='split', pal=('#7209b7', '#f72585', '#111111')),
]

BG.update(office=office_set, courtroom=courtroom_set, interrogation=interrogation_set, cell=cell_set, studio=studio_set,
          barbershop=barbershop_set, club=club_set, hospital=hospital_set, street_night=street_night, highway=highway,
          marina=marina, jet_cabin=jet_cabin, record_store=record_store, church=church_set, rooftop=rooftop)
SET_WEATHER = dict(office='rain', courtroom='indoor_storm', interrogation=None, cell='rain', studio=None, barbershop='rain',
                   club=None, hospital='rain', street_night='rain', highway='clear_night', marina='sunny', jet_cabin='sunny',
                   record_store='snow', church='rain', rooftop='fog', mansion='indoor_storm', study='indoor_storm', pool='storm')
SET_SFX = dict(courtroom='murmur', club='crowd', street_night='car_pass', highway='car_pass', marina='boat', rooftop='heli',
               hospital='beep', studio='vinyl', record_store='vinyl', barbershop='murmur', interrogation='radio')


# ------------------------------------------------------------------ pose dispatch (called from the group loop)
def pose_draw(ctx, spec, P, O, x, y, h, face, t, act, ex, phase):
    kind = spec[0]
    if kind == 'seat':
        seated(ctx, P, O, x, y, h, face, t, 'desk' if (len(spec) > 2 and spec[2]) else act, ex, phase, seat=spec[1],
               desk=spec[2] if len(spec) > 2 else None, nameplate=spec[3] if len(spec) > 3 else None)
    elif kind == 'judge':
        seated(ctx, P, O, x, y, h, 'front', t, 'gavel' if len(spec) > 1 and spec[1] else 'desk', ex, phase, seat='judge',
               desk='judge', lift=0.6, nameplate=spec[2] if len(spec) > 2 else None)
    elif kind == 'witness':
        seated(ctx, P, O, x, y, h, face, t, act, ex, phase, seat='witness', desk='witness', lift=0.3)
    elif kind == 'ride':
        ride(ctx, spec[1], P, O, x, y, h, face if face != 'front' else 'r', t, ex, phase, color=spec[2] if len(spec) > 2 else '#e63946',
             moving=spec[3] if len(spec) > 3 else True)
    elif kind == 'drive':
        drive(ctx, spec[1], P, O, x, y, h, face if face != 'front' else 'r', t, ex, phase, color=spec[2] if len(spec) > 2 else '#7b2cbf',
              moving=spec[3] if len(spec) > 3 else True, hop=spec[1] == 'lowrider' and len(spec) > 4 and spec[4])
    elif kind in ('hold', 'hold_up', 'hold_low', 'hold_out'):
        draw_person(ctx, P, O, x, y, h, face if face != 'front' else 'r', t, kind, ex, phase=phase, prop=spec[1])
    elif kind in ('gun', 'gun_aim'):
        old = dict(E.GUN_COLOR)
        if len(spec) > 1 and spec[1] == 'gold':
            E.GUN_COLOR.update(c='#d4af37', grip='#f8f9fa')
        draw_person(ctx, P, O, x, y, h, face if face != 'front' else 'r', t, kind, ex, phase=phase)
        E.GUN_COLOR.clear(); E.GUN_COLOR.update(old)


# ------------------------------------------------------------------ outfits for the new roles
def lawyer_suit(c='#1d3557', tie='#c1121f', tag='COUNSEL'):
    return outfit(shirt='#f8f9fa', jacket=c, pants=c, shoes='#111', tie=tie, collar=True, sleeves='long', tag=tag)


def prison_jumpsuit(tag='INMATE'):
    return outfit(shirt='#fb8500', pants='#fb8500', shoes='#f8f9fa', sleeves='short', tag=tag)


def doctor_coat(tag='DR.'):
    return outfit(shirt='#a8dadc', jacket='#f8f9fa', pants='#a8dadc', shoes='#f8f9fa', sleeves='long', tag=tag)


def biker_leather(tag=None):
    return outfit(shirt='#212529', jacket='#111111', pants='#343a40', shoes='#111', sleeves='long', tag=tag, chain='#adb5bd')


def anchor_suit(tag='NEWS'):
    return outfit(shirt='#f8f9fa', jacket='#6a040f', pants='#212529', shoes='#111', tie='#1d3557', collar=True, sleeves='long', tag=tag)


def preacher_robe(tag='REVEREND'):
    return outfit(shirt='#f8f9fa', jacket='#3c096c', pants='#3c096c', shoes='#111', collar=True, sleeves='long', tag=tag)


def bailiff_uniform(tag='BAILIFF'):
    return outfit(shirt='#adb5bd', pants='#212529', shoes='#111', collar=True, sleeves='short', tag=tag)


# ------------------------------------------------------------------ automatic sound-effect cues
def sfx_cues(groups=None, lines=None):
    """Cue list [[t, kind, (db)], ...] built from the scene setup: weather (rain bed + thunder on every lightning
    flash), set ambience, rides / cars (engines), held props, guns (slide rack), gavels, plus G['sfx'] and SFX."""
    groups = groups if groups is not None else GROUPS
    lines = lines if lines is not None else LINES
    cues = []
    spans = []
    if HOOK_LN:
        spans.append((0.0, HOOK_LN['end'], HOOK))
    for G in groups:
        a, b = G['lines'][0], G['lines'][-1]
        spans.append((lines[a]['start'] - 0.2, lines[b]['end'] + 0.2, G))
    for g0, g1, G in spans:
        wx = G.get('weather') or SET_WEATHER.get(G.get('bg'))
        if wx in ('rain', 'storm', 'indoor_storm'):
            tt = g0
            while tt < g1 - 0.5:
                cues.append([round(tt, 2), 'rain', -26 if wx != 'indoor_storm' else -31]); tt += 5.4
            if wx in ('storm', 'indoor_storm'):
                k0, k1 = int(g0 // 7.0), int(g1 // 7.0)
                for k in range(k0, k1 + 1):
                    off = random.Random(k * 31 + 3).uniform(1.0, 6.0)
                    ts = k * 7.0 + off
                    if g0 <= ts < g1 - 0.3:
                        cues.append([round(ts + 0.15, 2), 'thunder', -14 if wx == 'storm' else -17])
        amb = SET_SFX.get(G.get('bg'))
        if amb:
            cues.append([round(max(0, g0 + 0.1), 2), amb, -27 if amb in ('murmur', 'vinyl', 'crowd') else -23])
        first = {}
        for li in G.get('lines', []):
            first.setdefault(lines[li]['who'], lines[li]['start'])
        for n, spec in G.get('pose', {}).items():
            ts = max(g0 + 0.15, first.get(n, g0 + 0.4) - 0.35)
            kind = spec[0]
            if kind == 'ride':
                cues.append([round(g0 + 0.1, 2), {'moto': 'moto_rev', 'bicycle': 'bike_bell', 'skateboard': 'skate', 'boat': 'boat'}[spec[1]]])
                if spec[1] == 'moto':
                    tt = g0 + 1.4
                    while tt < g1 - 1:
                        cues.append([round(tt, 2), 'moto', -26]); tt += 2.4
            elif kind == 'drive':
                cues.append([round(g0 + 0.1, 2), 'car', -24])
                if len(spec) > 4 and spec[4]:
                    cues.append([round(g0 + 0.6, 2), 'hydraulic'])
                if spec[1] == 'police':
                    cues.append([round(g0 + 0.2, 2), 'siren'])
            elif kind in ('gun', 'gun_aim'):
                cues.append([round(ts, 2), 'gun_cock'])
            elif kind == 'judge' and len(spec) > 1 and spec[1]:
                cues.append([round(ts, 2), 'gavel'])
            elif kind.startswith('hold') and spec[1] in PROP_SFX:
                cues.append([round(ts, 2), PROP_SFX[spec[1]]])
        for li, off, kind in G.get('sfx', []):
            cues.append([round(lines[li]['start'] + off, 2), kind])
    for c in globals().get('SFX', []):
        li, off, kind = c[:3]
        cues.append([round(lines[li]['start'] + off, 2), kind] + list(c[3:]))
    return sorted(cues)

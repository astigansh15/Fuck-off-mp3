# DETAILED + CORRECT STREET ANIMALS (user 2026-12-11: "make those animals detailed and correct").
# exec'd at the end of andingtv_env.py; replaces the simple av_aspin / av_pigeon / av_chicken and adds av_cat.
# Side views with true anatomy: jointed legs (dog/cat: shoulder-elbow-wrist-paw, hip-stifle-hock-paw; birds:
# backward-bending ankle, scaly shanks, three forward toes), real proportions, layered fur/feather detail, slit-pupil
# cat eyes, wet dog nose, pigeon cere + iridescent neck + wing bars + tail band, chicken comb/wattles/earlobe/spur.
# Local units: feet at (0, 0), facing +x; s scales units -> px. Thin clean outline (ANDINGTV clean lines).

_AO = '#2a2226'


def _aol(k=1.0):
    return 1.5 * k * globals().get('INK_K', 1.0) / max(0.6, globals().get('INK_K', 1.0)) * 0.8


def _bz(ctx, pts, fill, lw=1.3, a=1.0, ol=True):
    """pts: [p0, (c1, c2, p1), (c1, c2, p2), ...] cubic path, closed, filled, thin outline."""
    ctx.new_path(); ctx.move_to(*pts[0])
    for seg in pts[1:]:
        if len(seg) == 3 and isinstance(seg[0], tuple):
            ctx.curve_to(seg[0][0], seg[0][1], seg[1][0], seg[1][1], seg[2][0], seg[2][1])
        else:
            ctx.line_to(*seg)
    ctx.close_path(); col(ctx, fill, a); ctx.fill_preserve()
    if ol:
        ctx.set_line_width(lw); col(ctx, _AO, 0.9); ctx.stroke()
    else:
        ctx.new_path()


def _limb(ctx, pts, w0, w1, c, lw=1.3):
    """Tapered jointed limb through pts (outline then fill), rounded joints."""
    n = len(pts)
    for pass_ in (0, 1):
        for i in range(n - 1):
            wa = w0 + (w1 - w0) * i / (n - 1); wb = w0 + (w1 - w0) * (i + 1) / (n - 1)
            (x0, y0), (x1, y1) = pts[i], pts[i + 1]
            dx, dy = x1 - x0, y1 - y0; L = math.hypot(dx, dy) or 1; nx, ny = -dy / L, dx / L
            e = lw if pass_ == 0 else 0
            ctx.new_path()
            ctx.move_to(x0 + nx * (wa / 2 + e), y0 + ny * (wa / 2 + e)); ctx.line_to(x1 + nx * (wb / 2 + e), y1 + ny * (wb / 2 + e))
            ctx.line_to(x1 - nx * (wb / 2 + e), y1 - ny * (wb / 2 + e)); ctx.line_to(x0 - nx * (wa / 2 + e), y0 - ny * (wa / 2 + e))
            ctx.close_path(); col(ctx, _AO if pass_ == 0 else c, 0.9 if pass_ == 0 else 1.0); ctx.fill()
            ctx.new_path(); ctx.arc(x1, y1, wb / 2 + e, 0, 2 * PI); ctx.fill()
            if i == 0:
                ctx.new_path(); ctx.arc(x0, y0, wa / 2 + e, 0, 2 * PI); ctx.fill()


def _fur(ctx, pts, c, w=0.9, a=0.55):
    ctx.set_line_width(w); col(ctx, c, a)
    for (x0, y0, x1, y1) in pts:
        ctx.move_to(x0, y0); ctx.line_to(x1, y1)
    ctx.stroke()


def _eye(ctx, x, y, r, iris, slit=False, look=0.0):
    fill_ellipse(ctx, x, y, r * 1.12, r * 1.12, _AO, 0.9)
    fill_ellipse(ctx, x, y, r, r, iris)
    if slit:
        fill_ellipse(ctx, x + look * r * 0.2, y, r * 0.22, r * 0.85, '#111111')
    else:
        fill_ellipse(ctx, x + look * r * 0.2, y, r * 0.55, r * 0.55, '#111111')
    fill_ellipse(ctx, x - r * 0.3, y - r * 0.35, r * 0.28, r * 0.28, '#ffffff', 0.95)


# =============================================================== ASPIN (Filipino street dog)
def _dog_leg_pts(base_x, top_y, sw, lift, hind):
    if hind:      # hip -> stifle (knee, forward) -> hock (back) -> paw
        return [(base_x, top_y), (base_x + 7 + 3 * sw, -30), (base_x - 5 + 6 * sw, -12 + lift), (base_x + 1 + 8 * sw, -2 + lift)]
    return [(base_x, top_y), (base_x + 1 + 2 * sw, -32), (base_x + 1 + 7 * sw, -9 + lift), (base_x + 4 + 8 * sw, -2 + lift)]


def _dog_paw(ctx, x, y, c):
    _bz(ctx, [(x - 5, y + 2), ((x - 5, y - 3), (x + 4, y - 4), (x + 7, y + 1)), ((x + 7, y + 3), (x - 5, y + 3), (x - 5, y + 2))], c, 1.1)
    for k in (0, 1, 2):
        line(ctx, x - 1 + k * 2.6, y + 2, x - 0.5 + k * 2.6, y - 0.5, 0.6, _AO)


def _dog_head(ctx, D, hx, hy, tilt, mode, t):
    f, dk, bl = D['fur'], D['dark'], D['belly']
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(tilt)
    # far ear (behind)
    _bz(ctx, [(-6, -9), ((-9, -18), (-10, -26), (-8, -30)), ((-3, -26), (2, -18), (1, -10))], shade(dk, 0.85), 1.1)
    # skull + cheek
    _bz(ctx, [(-14, 2), ((-16, -10), (-6, -16), (4, -14)), ((10, -13), (13, -9), (15, -6)),
              ((18, -5), (26, -4), (30, -1)), ((32, 1), (32, 5), (29, 7)),
              ((22, 9), (14, 10), (8, 11)), ((0, 13), (-12, 12), (-14, 2))], f, 1.3)
    _bz(ctx, [(14, -5), ((20, -4), (27, -3), (30, -1)), ((32, 1), (32, 5), (29, 7)), ((22, 9), (15, 9), (10, 8)), ((10, 3), (11, -2), (14, -5))], bl, 1.0, ol=False)
    _bz(ctx, [(-6, -14), ((0, -16), (4, -14), (6, -12)), ((2, -9), (-4, -8), (-8, -9))], dk, 0.8, ol=False)    # darker crown
    # nose (wet, with nostril + highlight), mouth line, jowl
    _bz(ctx, [(27, -4), ((30, -6), (34, -4), (34, -1)), ((34, 2), (30, 2), (27, 0))], '#1b1b1b', 0.9)
    fill_ellipse(ctx, 31.5, -3.4, 1.4, 0.8, '#ffffff', 0.6); fill_ellipse(ctx, 32.3, -0.6, 0.9, 0.6, '#000000')
    ctx.new_path(); ctx.move_to(29, 4); ctx.curve_to(24, 7, 17, 7, 12, 5); ctx.set_line_width(1.0); col(ctx, _AO, 0.85); ctx.stroke()
    if mode in ('beg', 'trot'):          # panting: open mouth + tongue
        _bz(ctx, [(14, 5), ((18, 9), (24, 9), (27, 6)), ((25, 11), (18, 13), (14, 5))], '#5a1e24', 0.9)
        _bz(ctx, [(17, 8), ((19, 13 + abs(math.sin(t * 7))), (24, 13 + abs(math.sin(t * 7))), (24, 8))], '#ff7b9c', 0.9)
    # eye (almond, brow ridge), whisker dots
    _eye(ctx, 6, -6, 2.6, '#5b3a1e', look=1.0)
    ctx.new_path(); ctx.move_to(2, -10); ctx.curve_to(5, -12, 8, -12, 10, -10); ctx.set_line_width(0.9); col(ctx, _AO, 0.7); ctx.stroke()
    for k in range(3):
        fill_ellipse(ctx, 20 + k * 2.4, 2.2 - k * 0.4, 0.5, 0.5, _AO, 0.6)
    # near ear: semi-erect, tip folded forward, pink inner
    _bz(ctx, [(-6, -10), ((-7, -20), (-4, -28), (-1, -33)), ((3, -29), (6, -21), (5, -11))], f, 1.2)
    _bz(ctx, [(-4, -12), ((-4, -19), (-2, -25), (0, -28)), ((2, -24), (3, -18), (3, -12))], '#e8a8a0', 0.6, ol=False)
    _bz(ctx, [(-1, -33), ((2, -33), (6, -31), (7, -27)), ((4, -28), (1, -29), (-1, -31))], dk, 0.9)
    _fur(ctx, [(-12, 4, -15, 7), (-10, 8, -12, 11)], dk)
    ctx.restore()


def av_aspin(ctx, D, x, y, s, face, t, mode='walk'):
    """Aspin, ~0.55 m at the shoulder (~100 units long). mode: walk / trot / sit / beg / sniff / sleep."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 if face > 0 else -1), s)
    f, dk, bl = D['fur'], D['dark'], D['belly']
    if mode == 'sleep':
        br = 1 + 0.025 * math.sin(t * 2.0)
        ctx.save(); ctx.translate(0, -2); ctx.scale(1, br)
        _limb(ctx, [(-30, -4), (-40, -6), (-44, -14), (-36, -22)], 7, 3.5, f)                 # tail wrapped round
        _bz(ctx, [(-40, -2), ((-44, -18), (-24, -30), (0, -30)), ((22, -30), (38, -20), (38, -8)),
                  ((38, -2), (20, 0), (0, 0)), ((-20, 0), (-36, 0), (-40, -2))], f, 1.3)          # curled body
        _bz(ctx, [(-28, -24), ((-16, -30), (6, -31), (22, -26)), ((8, -24), (-12, -22), (-28, -24))], dk, 1, ol=False)
        _fur(ctx, [(-20, -26, -18, -22), (-8, -28, -6, -24), (4, -28, 6, -24)], shade(dk, 0.8))
        _limb(ctx, [(20, -6), (36, -4), (46, -3)], 6, 5, f); _dog_paw(ctx, 47, -4, f)          # front leg stretched
        ctx.restore()
        ctx.save(); ctx.translate(36, -10); ctx.scale(0.95, 0.95)                              # head resting on paws
        _bz(ctx, [(-10, 2), ((-12, -8), (-4, -14), (6, -12)), ((14, -10), (24, -6), (28, -2)),
                  ((30, 2), (24, 6), (14, 6)), ((2, 8), (-8, 8), (-10, 2))], f, 1.3)
        _bz(ctx, [(25, -4), ((28, -5), (31, -3), (30, 0)), ((28, 1), (25, 1), (25, -4))], '#1b1b1b', 0.8)
        ctx.new_path(); ctx.move_to(4, -5); ctx.curve_to(6, -3, 9, -3, 11, -5); ctx.set_line_width(1.1); col(ctx, _AO); ctx.stroke()   # closed eye
        _bz(ctx, [(-4, -10), ((-10, -6), (-12, 2), (-8, 6)), ((-4, 2), (-2, -4), (-4, -10))], dk, 1.1)                                # floppy ear down
        ctx.restore()
        for k in range(3):
            ph = (t * 0.4 + k / 3) % 1
            text(ctx, 'z', 70 + 16 * ph, -30 - 30 * ph, 11 + 4 * ph, '#ffffff' if f in ('#2b2b2b',) else '#3a3a3a', a=1 - ph)
        ctx.restore(); return
    wag = math.sin(t * (13 if mode in ('beg', 'sit') else 7))
    if mode in ('sit', 'beg'):
        # tail sweeping the ground behind
        _limb(ctx, [(-16, -6), (-28, -4), (-38, -8 + 5 * wag), (-44, -16 + 9 * wag)], 6, 2.5, f)
        # haunch + folded hind leg (hock flat on the ground)
        _bz(ctx, [(-24, -2), ((-30, -20), (-18, -40), (-2, -40)), ((10, -40), (12, -20), (8, -4)), ((0, 0), (-16, 0), (-24, -2))], f, 1.3)
        _limb(ctx, [(-14, -8), (-2, -4), (6, -3)], 7, 5, dk); _dog_paw(ctx, 8, -3, f)
        # torso rising to the chest
        _bz(ctx, [(-6, -34), ((-6, -52), (2, -68), (14, -76)), ((24, -76), (28, -64), (26, -48)),
                  ((24, -36), (16, -26), (6, -24)), ((0, -24), (-6, -28), (-6, -34))], f, 1.3)
        _bz(ctx, [(16, -70), ((24, -70), (26, -58), (24, -46)), ((22, -38), (16, -32), (12, -32)), ((14, -44), (14, -60), (16, -70))], bl, 1, ol=False)
        _fur(ctx, [(18, -60, 20, -56), (20, -52, 22, -48), (17, -46, 19, -42)], shade(bl, 0.75))
        for k, bx in enumerate((12, 21)):                                                   # straight front legs
            _limb(ctx, [(bx, -46), (bx + 1, -24), (bx + 2, -4)], 7.5 - k * 0.5, 5.5, f if k else shade(f, 0.9))
            _dog_paw(ctx, bx + 4, -3, f)
        hx, hy = 22, -82 - (2.5 * abs(math.sin(t * 3)) if mode == 'beg' else 0)
        tilt = -0.32 if mode == 'beg' else -0.05
        _dog_head(ctx, D, hx, hy, tilt, mode, t)
        ctx.restore(); return
    trot = mode == 'trot'
    sniff = mode == 'sniff'
    sp = 10 if trot else 6.5
    st = 0 if sniff else 1
    bob = abs(math.sin(t * sp)) * (2.2 if trot else 1.0) * st
    legs = []
    for k, (bx, hind) in enumerate(((-26, True), (24, False), (-20, True), (30, False))):
        ph = t * sp + (0 if k in (0, 3) else PI)
        sw = math.sin(ph) * (1.3 if trot else 0.9) * st
        lift = max(0.0, -math.cos(ph)) * (5 if trot else 3) * st
        legs.append((k, _dog_leg_pts(bx, -44 + bob, sw, -lift, hind), hind))
    for k, pts, hind in legs[:2]:                                                             # far-side legs (darker)
        _limb(ctx, pts, 9 if hind else 7.5, 4.5, shade(f, 0.78)); _dog_paw(ctx, pts[-1][0] + 2, pts[-1][1] - 1, shade(f, 0.78))
    ctx.save(); ctx.translate(0, -bob)
    # sickle tail curled up over the back, wagging
    _limb(ctx, [(-40, -54), (-48, -66), (-44 + 4 * wag, -80), (-34 + 6 * wag, -82)], 7, 2.6, f)
    _limb(ctx, [(-44 + 4 * wag, -79), (-34 + 6 * wag, -82)], 2.5, 1.5, bl)
    # body: deep chest, tucked-up waist, sloping croup, neck rising to the head
    neck = ([((34, -66), (44, -60), (52, -52)), ((58, -46), (54, -40), (46, -40))] if sniff else
            [((32, -74), (38, -84), (42, -90)), ((50, -88), (52, -74), (46, -60))])
    _bz(ctx, [(-44, -50), ((-46, -60), (-38, -66), (-26, -66)), ((-6, -66), (14, -66), (26, -70))] + neck + [
              ((44, -50), (40, -40), (32, -36)), ((22, -33), (10, -40), (-4, -42)),
              ((-16, -42), (-26, -36), (-34, -38)), ((-42, -40), (-44, -46), (-44, -50))], f, 1.4)
    _bz(ctx, [(-30, -64), ((-12, -68), (8, -68), (24, -70)), ((14, -64), (-8, -62), (-30, -60))], dk, 1, ol=False)   # darker saddle
    _bz(ctx, [(44, -66), ((48, -58), (46, -48), (38, -40)), ((32, -38), (26, -40), (28, -44)), ((36, -50), (40, -58), (44, -66))], bl, 1, ol=False)
    _fur(ctx, [(-36, -46, -40, -42), (-30, -44, -33, -40), (30, -40, 30, -36), (36, -44, 37, -40), (-20, -64, -18, -60), (0, -66, 2, -62)], shade(f, 0.7))
    line(ctx, -6, -48, 14, -46, 0.8, shade(f, 0.75))                                          # rib hint
    ctx.restore()
    for k, pts, hind in legs[2:]:                                                             # near-side legs
        _limb(ctx, pts, 10 if hind else 8, 5, f); _dog_paw(ctx, pts[-1][0] + 2, pts[-1][1] - 1, f)
        if hind:
            _fur(ctx, [(pts[0][0] - 4, pts[0][1] + 6, pts[0][0] - 8, pts[0][1] + 12)], shade(f, 0.7))
    if sniff:
        _dog_head(ctx, D, 54, -46 + 1.5 * math.sin(t * 11), 0.75, mode, t)
    else:
        _dog_head(ctx, D, 48, -94 - bob, -0.1, mode, t)
    ctx.restore()


# =============================================================== DOMESTIC CAT (street cat)
def av_cat(ctx, D, x, y, s, face, t, mode='walk'):
    """Street cat, ~0.25 m at the shoulder (~70 units long). mode: walk / sit / stalk / sleep. D: fur/belly/eye/stripes."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 if face > 0 else -1), s)
    f, bl, ey, sp_ = D['fur'], D['belly'], D['eye'], D.get('stripes')
    patch = D.get('patch')

    def head(hx, hy, tilt=0.0, closed=False, look=1.0):
        ctx.save(); ctx.translate(hx, hy); ctx.rotate(tilt)
        _bz(ctx, [(-6, -8), ((-8, -14), (-7, -20), (-5, -23)), ((-1, -19), (2, -15), (3, -11))], f, 1.1)          # far ear
        _bz(ctx, [(-12, 0), ((-12, -10), (-4, -14), (4, -13)), ((12, -12), (16, -6), (16, 0)),
                  ((16, 6), (10, 9), (2, 9)), ((-6, 9), (-12, 6), (-12, 0))], f, 1.3)
        _bz(ctx, [(4, 2), ((8, 1), (14, 2), (16, 1)), ((16, 6), (10, 9), (4, 8))], bl, 1, ol=False)                # muzzle
        _bz(ctx, [(2, -10), ((3, -17), (6, -22), (8, -25)), ((11, -20), (12, -15), (11, -9))], f, 1.2)            # near ear
        _bz(ctx, [(4, -11), ((5, -16), (7, -19), (8, -21)), ((10, -17), (10, -13), (9, -10))], '#f4a7b9', 0.6, ol=False)
        line(ctx, 7.5, -20, 8, -16, 0.6, '#ffffff')                                                               # ear tuft
        if sp_:
            for k in (-1, 0, 1):
                line(ctx, 2 + k * 3, -12, 2.5 + k * 2.5, -7, 1.3, sp_)                                            # tabby "M"
            line(ctx, -10, -2, -6, -1, 1.2, sp_); line(ctx, -10, 2, -6, 2, 1.2, sp_)
        if closed:
            ctx.new_path(); ctx.move_to(5, -3); ctx.curve_to(7, -1.5, 9, -1.5, 11, -3); ctx.set_line_width(1.0); col(ctx, _AO); ctx.stroke()
        else:
            ctx.save(); ctx.translate(8, -3); ctx.scale(1, 0.85); _eye(ctx, 0, 0, 2.8, ey, slit=True, look=look); ctx.restore()
        poly(ctx, [(14.2, 1.2), (16.6, 1.2), (15.4, 2.8)], '#f4848f')                                             # nose
        ctx.new_path(); ctx.move_to(15.4, 2.8); ctx.line_to(15.4, 4); ctx.curve_to(14.5, 5, 13.5, 5, 13, 4.2)
        ctx.set_line_width(0.7); col(ctx, _AO, 0.8); ctx.stroke()
        wc = '#f8f9fa' if f in ('#3a3a3a', '#161616') else '#4a4a4a'
        for dy in (-1.2, 0.4, 2.0):
            line(ctx, 13, 3.5, 24, 3.5 + dy * 1.8, 0.45, wc)
        ctx.restore()

    if mode == 'sleep':
        _bz(ctx, [(-24, -2), ((-28, -14), (-12, -22), (4, -22)), ((18, -22), (26, -12), (24, -3)), ((20, 0), (-20, 0), (-24, -2))], f, 1.3)
        _limb(ctx, [(-20, -4), (-6, 0), (12, 0), (22, -4)], 4.5, 3, f)                                           # tail around the paws
        if sp_:
            for k in range(5):
                line(ctx, -16 + k * 7, -20, -14 + k * 7, -14, 1.4, sp_)
        head(20, -10, 0.35, closed=True)
        for k in range(3):
            ph = (t * 0.45 + k / 3) % 1
            text(ctx, 'z', 34 + 12 * ph, -24 - 24 * ph, 9 + 3 * ph, '#3a3a3a', a=1 - ph)
        ctx.restore(); return
    if mode == 'sit':
        sw = math.sin(t * 1.6)
        _limb(ctx, [(-8, -3), (-20, -2), (-26, -8 + 3 * sw), (-24, -16 + 5 * sw)], 4.5, 2.5, f)                   # tail curling
        _bz(ctx, [(-14, -2), ((-18, -14), (-12, -28), (-2, -34)), ((6, -40), (14, -40), (16, -32)),
                  ((18, -22), (16, -8), (12, -2)), ((4, 0), (-10, 0), (-14, -2))], f, 1.3)
        _bz(ctx, [(9, -34), ((14, -34), (15, -24), (14, -12)), ((12, -6), (8, -6), (7, -12)), ((6, -22), (6, -30), (9, -34))], bl, 1, ol=False)
        if sp_:
            for k in range(4):
                line(ctx, -10 + k * 4, -24 + k * 2, -6 + k * 4, -20 + k * 2, 1.4, sp_)
        if patch:
            fill_ellipse(ctx, -6, -18, 6, 5, patch, 0.95)
        for bx in (8, 13):
            _limb(ctx, [(bx, -18), (bx + 0.5, -2)], 4, 3.5, f)
            fill_ellipse(ctx, bx + 1.5, -1.5, 3, 1.8, f)
        head(10, -44, -0.05)
        ctx.restore(); return
    stalk = mode == 'stalk'
    spd = 3.5 if stalk else 7.5
    low = 6 if stalk else 0
    st = 0.5 if stalk else 1.0
    legs = []
    for k, (bx, hind) in enumerate(((-18, True), (16, False), (-14, True), (20, False))):
        ph = t * spd + (0 if k in (0, 3) else PI)
        sw = math.sin(ph) * st; lift = max(0.0, -math.cos(ph)) * 2.5 * st
        if hind:
            pts = [(bx, -24 + low), (bx + 5 + 2 * sw, -15 + low * 0.5), (bx - 3 + 4 * sw, -7 - lift), (bx + 1 + 5 * sw, -1 - lift)]
        else:
            pts = [(bx, -24 + low), (bx + 1 + sw, -14 + low * 0.6), (bx + 1 + 4 * sw, -1 - lift)]
        legs.append((pts, hind))
    for pts, hind in legs[:2]:
        _limb(ctx, pts, 5.5 if hind else 4.5, 3, shade(f, 0.8)); fill_ellipse(ctx, pts[-1][0] + 1.5, pts[-1][1], 2.8, 1.6, shade(f, 0.8))
    tw = math.sin(t * (6 if stalk else 2.5))
    if stalk:
        _limb(ctx, [(-28, -24 + low), (-40, -22 + low), (-50, -20 + low + 2 * tw)], 4.5, 2.6, f)                 # low twitching tail
    else:
        _limb(ctx, [(-28, -26), (-36, -36), (-34 + 2 * tw, -48), (-28 + 3 * tw, -52)], 4.5, 2.6, f)              # raised tail, tip hooked
    if sp_:
        q = [(-40, -22 + low), (-46, -21 + low)] if stalk else [(-35, -38), (-34, -45)]
        for (qx, qy) in q:
            fill_ellipse(ctx, qx, qy, 2.2, 2.2, sp_, 0.9)
    _bz(ctx, [(-30, -22 + low), ((-32, -30 + low), (-24, -34 + low), (-12, -33 + low)), ((2, -32 + low), (14, -34 + low), (22, -32 + low)),
              ((28, -30 + low), (28, -22 + low), (24, -18 + low)), ((14, -14 + low), (-6, -16 + low), (-18, -16 + low)),
              ((-26, -16 + low), (-30, -18 + low), (-30, -22 + low))], f, 1.3)
    _bz(ctx, [(-14, -17 + low), ((0, -16 + low), (14, -16 + low), (22, -20 + low)), ((14, -18 + low), (-2, -19 + low), (-14, -19 + low))], bl, 1, ol=False)
    if sp_:
        for k in range(6):
            line(ctx, -22 + k * 7, -33 + low, -20 + k * 7, -25 + low, 1.6, sp_)
    if patch:
        fill_ellipse(ctx, -12, -26 + low, 8, 5, patch, 0.95); fill_ellipse(ctx, 8, -28 + low, 6, 4, patch, 0.95)
    for pts, hind in legs[2:]:
        _limb(ctx, pts, 6 if hind else 5, 3.2, f); fill_ellipse(ctx, pts[-1][0] + 1.5, pts[-1][1], 3, 1.7, f)
        if sp_:
            line(ctx, pts[1][0] - 2, pts[1][1], pts[1][0] + 2, pts[1][1], 1.1, sp_)
    head(26, -36 + low * 1.2, 0.08 if stalk else -0.05)
    ctx.restore()


# =============================================================== ROCK PIGEON
def av_pigeon(ctx, x, y, s, face, t, ph=0.0, c=('#8d99ae', '#5c677d')):
    """Rock pigeon (~0.32 m long, ~34 units). Plump breast, small round head, short pink legs, wedge tail with a
    dark terminal band, two black wing bars, white cere, orange eye, iridescent green/purple neck. Head-bob strut + pecking."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 if face > 0 else -1), s)
    body, dark = c
    cyc = (t * 0.85 + ph) % 1.0
    peck = (math.sin((cyc - 0.05) / 0.4 * PI) if 0.05 < cyc < 0.45 else 0.0)
    walking = cyc >= 0.55
    step = math.sin(t * 9 + ph * 7) if walking else 0.0
    bob = (math.sin(t * 9 + ph * 7) * 1.8) if walking else 0.0
    for k, dx in enumerate((-1.0, 2.5)):                                   # short pink legs, 3 toes forward + 1 back
        sx = dx + step * (1.6 if k else -1.6)
        line(ctx, dx, -6, sx, -0.8, 1.6, '#e05d6f')
        for tx, ty in ((2.6, 0.3), (2.0, 0.9), (1.2, -0.3)):
            line(ctx, sx, -0.6, sx + tx, ty, 0.8, '#e05d6f')
        line(ctx, sx, -0.6, sx - 1.6, -0.1, 0.8, '#e05d6f')
    # wedge tail (dark band at the tip)
    _bz(ctx, [(-8, -11), ((-12, -11), (-17, -10), (-20, -9.5)), ((-21, -11), (-21, -13), (-20, -14)),
              ((-16, -14.5), (-11, -15), (-8, -15))], body, 1.0)
    _bz(ctx, [(-18.2, -9.6), ((-19.5, -9.5), (-20.4, -9.5), (-20.3, -10)), ((-20.8, -11.5), (-20.8, -13), (-20, -14)),
              ((-19.4, -14.1), (-18.8, -14.2), (-18.2, -14.2))], '#2b2d42', 0.6)
    # plump body: deep round breast in front, back sloping to the tail
    _bz(ctx, [(-10, -15), ((-6, -19), (2, -20), (7, -18)), ((12, -16), (13, -10), (10, -6)),
              ((6, -3), (-2, -3), (-7, -6)), ((-10, -8), (-11, -12), (-10, -15))], body, 1.2)
    fill_ellipse(ctx, 6, -10, 5, 6, shade(body, 1.06), 0.6)                # lighter breast
    # folded wing with two black bars and dark primaries over the tail
    _bz(ctx, [(-9, -14), ((-6, -18), (1, -18), (5, -16)), ((4, -12), (-2, -9.5), (-8, -10)), ((-13, -10.5), (-15, -11.5), (-15, -12.5))],
        shade(body, 0.93), 0.8)
    for k in range(2):
        line(ctx, -5 + k * 3.6, -15.2 + k * 0.6, -0.5 + k * 3.6, -14.0 + k * 0.6, 1.3, '#1f1f24')
    _bz(ctx, [(-8, -10.5), ((-11, -10.6), (-14, -11.2), (-15, -12.5)), ((-12, -12.4), (-9, -12), (-8, -10.5))], dark, 0.6)
    # neck + head (head-bob forward, peck down)
    hx, hy = 10 + 5 * peck + bob, -21 + 13 * peck
    _bz(ctx, [(4, -17), ((6, -20), (hx - 4, hy + 1), (hx - 2, hy + 3)), ((hx + 2, hy + 4.5), (11, -14), (10, -11))], shade(body, 0.92), 1.0)
    fill_ellipse(ctx, (6 + hx) / 2 + 1, (hy - 17) / 2 + 1.5, 3.0, 3.3, '#4f9d69', 0.75)                # green sheen
    fill_ellipse(ctx, (6 + hx) / 2 + 2, (hy - 17) / 2 + 3.5, 2.6, 2.4, '#9d4edd', 0.55)                # purple sheen
    fill_ellipse(ctx, hx, hy, 4.4, 4.0, _AO, 0.9); fill_ellipse(ctx, hx, hy, 3.9, 3.5, shade(body, 0.85))
    poly(ctx, [(hx + 3.3, hy - 0.2), (hx + 7, hy + 0.8), (hx + 3.3, hy + 1.5)], '#3a3a3a')              # beak
    fill_ellipse(ctx, hx + 3.9, hy, 1.1, 0.75, '#f1f1f1')                                               # white cere
    fill_ellipse(ctx, hx + 0.9, hy - 0.8, 1.25, 1.25, '#e85d04'); fill_ellipse(ctx, hx + 0.9, hy - 0.8, 0.5, 0.5, '#111111')
    ctx.restore()


# =============================================================== NATIVE CHICKEN (manok) + ROOSTER
def av_chicken(ctx, x, y, s, face, t, ph=0.0, rooster=False, c=None):
    """Native Filipino chicken (~60 units tall). Hen: brown, small comb. Rooster: big serrated single comb, long
    wattles, white earlobe, flowing orange hackles and saddle, iridescent green-black sickle tail, spurs; crows."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 if face > 0 else -1), s)
    body = c or ('#9c3d12' if rooster else '#a0522d')
    _crow = None
    cyc = (t * 0.5 + ph) % 1.0
    crow = rooster and 0.70 < cyc < 0.86
    peck = 0.0 if crow else (max(0.0, math.sin((cyc / 0.5) * 2 * PI)) if cyc < 0.5 else 0.0)
    scr = math.sin(t * 11 + ph) if 0.5 <= cyc < 0.68 else 0.0
    lg = '#e9b949' if not rooster else '#d9a441'
    for k, dx in enumerate((-3, 5)):                                       # scaly shanks, backward ankle, 3 toes + hind toe
        sx = dx + scr * (3 if k else -3)
        _limb(ctx, [(dx, -20), (dx - 1.5, -12), (sx, -1)], 3.2, 2.4, lg, 0.9)
        for j in range(3):
            line(ctx, sx - 1.2, -10 + j * 3, sx + 1.2, -10.5 + j * 3, 0.5, shade(lg, 0.7))
        for tx, ty in ((6, 0.5), (4, 1.2), (2.5, -0.2)):
            line(ctx, sx, -1, sx + tx, ty, 1.1, lg)
        line(ctx, sx, -1, sx - 3, -0.5, 1.0, lg)
        if rooster:
            poly(ctx, [(sx - 0.5, -6), (sx - 4, -5.5), (sx - 0.5, -4.5)], '#e9d8a6')                        # spur
    if rooster:                                                            # sickle tail feathers arching
        for k, cc in enumerate(('#0b3d2e', '#121212', '#1a5c3a', '#0b3d2e', '#181818')):
            sw = math.sin(t * 2 + k) * 1.5
            ctx.new_path(); ctx.move_to(-14, -30)
            ctx.curve_to(-24, -54 - k * 5, -42, -56 - k * 3 + sw, -48 + k * 2, -30 + k * 4 + sw)
            ctx.curve_to(-44 + k * 2, -40 - k * 3, -26, -46 - k * 4, -12, -26)
            ctx.close_path(); col(ctx, cc); ctx.fill_preserve(); ctx.set_line_width(0.8); col(ctx, _AO, 0.7); ctx.stroke()
            ctx.new_path(); ctx.move_to(-18, -36 - k * 3); ctx.curve_to(-28, -50 - k * 4, -40, -50 - k * 3, -44 + k * 2, -34 + k * 3)
            ctx.set_line_width(0.6); col(ctx, '#3ddc84', 0.35); ctx.stroke()
    else:                                                                  # hen's short upright tail
        _bz(ctx, [(-14, -28), ((-20, -38), (-26, -44), (-28, -40)), ((-26, -34), (-22, -28), (-16, -24))], shade(body, 0.75), 1.0)
    # body: round breast, back sloping to tail
    _bz(ctx, [(-18, -28), ((-18, -36), (-6, -38), (6, -36)), ((14, -34), (18, -28), (17, -20)),
              ((15, -14), (6, -12), (-4, -13)), ((-12, -14), (-18, -20), (-18, -28))], body, 1.3)
    # wing with layered feather scallops
    _bz(ctx, [(-12, -27), ((-8, -33), (4, -33), (8, -28)), ((6, -22), (-4, -19), (-12, -22))], shade(body, 0.85), 1.0)
    for r_ in range(2):
        for k in range(4):
            ctx.new_path(); ctx.arc(-8 + k * 4, -26 + r_ * 3.5, 2.2, 0, PI); ctx.set_line_width(0.6); col(ctx, shade(body, 0.6), 0.8); ctx.stroke()
    for k in range(3):
        line(ctx, -12 + k * 2, -21.5, -15 + k * 2, -18, 0.8, shade(body, 0.55))                               # primaries
    nx, ny = (16 + 9 * peck, -42 + 24 * peck) if not crow else (19, -52)
    # neck (rooster: flowing orange hackles)
    _bz(ctx, [(8, -34), ((10, -40), (nx - 5, ny + 2), (nx - 3, ny + 5)), ((nx + 3, ny + 6), (16, -32), (15, -26))],
        '#e07a1f' if rooster else shade(body, 1.05), 1.1)
    if rooster:                                                            # hackle cape: pointed gold-orange feathers
        cape = [(nx - 4, ny + 2)]
        for k in range(6):
            q = k / 5.0
            bx_, by_ = (nx - 4) + (4 - (nx - 4)) * q, (ny + 2) + (-28 - (ny + 2)) * q
            cape += [(bx_ - 3, by_ + 3), (bx_ - 0.5, by_ + 1)]
        cape += [(14, -26), (nx + 3, ny + 5)]
        poly(ctx, cape, '#f4a259')
        for k in range(4):
            q = (k + 0.5) / 4.0
            line(ctx, nx - 1 + (8 - nx) * q, ny + 4 + (-30 - ny) * q, nx + 1 + (11 - nx) * q, ny + 5 + (-27 - ny) * q, 0.6, '#c8691c')
    # head
    fill_ellipse(ctx, nx, ny, 6.2, 5.6, _AO, 0.9); fill_ellipse(ctx, nx, ny, 5.6, 5.0, '#d9732a' if rooster else body)
    # comb: serrated single comb
    nk = 5 if rooster else 3; ch = 6 if rooster else 2.8
    pts = [(nx - 5, ny - 3.5)]
    for k in range(nk):
        x0 = nx - 4.5 + k * (9.5 / nk)
        pts += [(x0 + 0.9, ny - 4 - ch * (0.8 + 0.2 * math.sin(k))), (x0 + 1.9, ny - 4.5)]
    pts += [(nx + 5, ny - 3.5), (nx, ny - 2.5)]
    poly(ctx, pts, '#d00000'); ctx.new_path(); ctx.move_to(*pts[0])
    for p_ in pts[1:]:
        ctx.line_to(*p_)
    ctx.close_path(); ctx.set_line_width(0.7); col(ctx, _AO, 0.8); ctx.stroke()
    wl = 1.6 if rooster else 1.0
    _bz(ctx, [(nx + 3, ny + 3), ((nx + 6, ny + 5 * wl), (nx + 4, ny + 8 * wl), (nx + 2, ny + 8 * wl)), ((nx + 1, ny + 6), (nx + 2, ny + 4), (nx + 3, ny + 3))], '#d00000', 0.7)
    fill_ellipse(ctx, nx - 2.5, ny + 1.5, 1.4, 1.8, '#f8f9fa' if rooster else '#ff9b85')                    # earlobe
    if crow:
        poly(ctx, [(nx + 4.5, ny - 1.5), (nx + 11, ny - 4), (nx + 5, ny)], '#f2c14e')
        poly(ctx, [(nx + 4.5, ny + 0.8), (nx + 10, ny + 3.6), (nx + 5, ny - 0.2)], '#e0a930')
        q = (cyc - 0.70) / 0.16
        _crow = (ctx.user_to_device(nx + 12, ny - 16 - 6 * q), min(1, 3 * (1 - q)))
    else:
        poly(ctx, [(nx + 4.5, ny - 1.5), (nx + 10, ny + 0.5), (nx + 4.5, ny + 1.6)], '#f2c14e')
        line(ctx, nx + 4.8, ny + 0.1, nx + 9.5, ny + 0.6, 0.5, '#b8860b')
    fill_ellipse(ctx, nx + 1.6, ny - 1.2, 1.5, 1.5, '#e85d04'); fill_ellipse(ctx, nx + 1.6, ny - 1.2, 0.7, 0.7, '#111111')
    ctx.restore()
    if _crow:                                                              # speech text never mirrored
        (dx_, dy_), a_ = _crow
        ux, uy = ctx.device_to_user(dx_, dy_)
        text(ctx, 'KUKUTILAOK!', ux + face * 40 * s, uy, max(12, 15 * s), '#ffffff', outline='#7f1d1d', ow=3, a=a_)


# =============================================================== BIRDS IN FLIGHT (user 2026-12-11: "add birds flying in the sky")
# Correct flight per species: pigeon (fast powerful flaps, gray, dark wing tips, tail band), barn swallow (blue-black,
# rust throat, white belly, deep forked tail, swooping glides), egret (white, S-folded neck, yellow bill, black legs
# trailing, slow deep beats, V formation), maya / Eurasian tree sparrow (small brown, black bib, bounding flight),
# bat (night only: membrane wings with finger bones, erratic flutter). Wing pose follows the flap phase.
FLY = {
    'pigeon':  dict(body='#8d99ae', wing='#7d8796', tip='#2b2d42', belly='#b8c0cc', flap=9.0, span=26, L=16),
    'swallow': dict(body='#1d2b5a', wing='#14203f', tip='#0d1326', belly='#f8f9fa', flap=11.0, span=24, L=15),
    'egret':   dict(body='#fbfbf8', wing='#f4f4ef', tip='#e9e9e2', belly='#ffffff', flap=3.2, span=44, L=26),
    'maya':    dict(body='#8b5e3c', wing='#6f4a2f', tip='#3b2a1c', belly='#d9c7a8', flap=14.0, span=14, L=9),
    'bat':     dict(body='#2b2024', wing='#3a2c31', tip='#1c1416', belly='#4a3a3f', flap=12.0, span=22, L=8),
}


def av_flyer(ctx, kind, x, y, s, face, t, ph=0.0):
    F = FLY[kind]
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 if face > 0 else -1), s)
    fl = math.sin(t * F['flap'] + ph * 6.3)
    if kind == 'swallow' and math.sin(t * 1.3 + ph * 4) > 0.3:
        fl = 0.15                                         # swallow glide
    if kind == 'maya' and math.sin(t * 3.0 + ph * 5) > 0.2:
        fl = -0.9                                         # bounding flight: wings tucked between bursts
    L, sp = F['L'], F['span']

    def wing(near):
        # broad wing with a curved leading edge and a fingered trailing edge; raised (a>0) or lowered (a<0);
        # never collapses flat, the far wing sits a touch higher so both read.
        a = (fl if near else fl * 0.85 + 0.25)
        a = 0.28 + 0.72 * max(-1.0, min(1.0, a))
        spn = sp * 1.55 * (1.0 if near else 0.82)
        h = -spn * a
        r0, r1 = (L * 0.30, -1.0), (-L * 0.32, 0.5)
        wrist = (L * 0.06, h * 0.52 - 1.5)
        tip = (-L * 0.62, h * (1.0 if kind != 'egret' else 0.96))
        base = F['wing'] if near else shade(F['wing'], 0.84)
        if kind == 'bat':
            fingers = [(-L * 0.1, h * 1.0), (-L * 0.5, h * 0.9), (-L * 0.85, h * 0.6)]
            pts = [r0, wrist] + [fingers[0]]
            for i in range(1, 3):
                mx_ = (fingers[i - 1][0] + fingers[i][0]) / 2; my_ = (fingers[i - 1][1] + fingers[i][1]) / 2 * 0.72
                pts += [(mx_, my_), fingers[i]]
            pts += [(-L * 0.6, h * 0.25), r1]
            poly(ctx, pts, base)
            for f_ in fingers:
                line(ctx, wrist[0], wrist[1], f_[0], f_[1], 0.7, F['tip'])
            return
        pts = [r0, ((r0[0] + wrist[0]) / 2 + 1, (r0[1] + wrist[1]) / 2 - abs(h) * 0.06), wrist,
               ((wrist[0] + tip[0]) / 2, (wrist[1] + tip[1]) / 2 - abs(h) * 0.04 * (1 if a > 0 else -1)), tip]
        n = 5                                                         # fingered trailing edge back to the body
        for i in range(1, n + 1):
            q = i / n
            px = tip[0] + (r1[0] - tip[0]) * q
            py = tip[1] + (r1[1] - tip[1]) * q
            inset = (0.18 * L) * (1 - q) * (1 if a > 0 else -1) * -0.0
            pts.append((px + (L * 0.06 if i % 2 else 0), py + (abs(h) * 0.1 if i % 2 else 0) * (1 if a > 0 else -1) + inset))
        ctx.new_path(); ctx.move_to(*pts[0])
        for p_ in pts[1:]:
            ctx.line_to(*p_)
        ctx.close_path(); col(ctx, base); ctx.fill_preserve(); ctx.set_line_width(0.8); col(ctx, _AO, 0.6); ctx.stroke()
        # dark primaries on the outer third + covert line
        pq = [wrist, ((wrist[0] + tip[0]) / 2, (wrist[1] + tip[1]) / 2), tip, pts[6], pts[7]]
        poly(ctx, [pq[1], tip, pts[6], ((pq[1][0] + pts[7][0]) / 2, (pq[1][1] + pts[7][1]) / 2)], F['tip'], 0.95)
        line(ctx, r0[0] - 2, r0[1] + h * 0.18, wrist[0] - 2, wrist[1] + h * 0.12, 0.6, shade(base, 0.7))
        if kind == 'pigeon':
            line(ctx, r0[0] - 4, h * 0.3, r1[0] + 4, h * 0.22, 1.2, '#2b2d42')                                  # wing bar

    wing(False)
    # tail
    if kind == 'swallow':
        poly(ctx, [(-L * 0.6, -1), (-L * 1.5, -4), (-L * 1.05, 0), (-L * 1.55, 3), (-L * 0.6, 1)], F['body'])          # deep fork
    elif kind == 'egret':
        line(ctx, -L * 0.5, 1, -L * 1.45, 3, 1.0, '#111111'); line(ctx, -L * 0.5, 2, -L * 1.4, 4.5, 1.0, '#111111')     # legs trailing
        fill_ellipse(ctx, -L * 1.45, 3.5, 2.2, 1.4, '#2b2b2b')
        poly(ctx, [(-L * 0.55, -2), (-L * 0.95, -3), (-L * 0.95, 2), (-L * 0.55, 2)], F['body'])
    elif kind != 'bat':
        poly(ctx, [(-L * 0.55, -2), (-L * 1.05, -3.5), (-L * 1.1, 3), (-L * 0.55, 2)], F['body'])
        if kind == 'pigeon':
            line(ctx, -L * 1.05, -3, -L * 1.08, 2.8, 1.6, '#2b2d42')
    # body
    by_ = L * (0.15 if kind == 'egret' else 0.2)
    fill_ellipse(ctx, 0, 0, L * 0.6 + 0.9, by_ + 0.9, _AO, 0.7)
    fill_ellipse(ctx, 0, 0, L * 0.6, by_, F['body'])
    fill_ellipse(ctx, 1, by_ * 0.35, L * 0.44, by_ * 0.5, F['belly'], 0.9)
    # head
    if kind == 'egret':        # neck folded in an S, head pulled back, long yellow dagger bill
        ctx.set_line_width(4.2); col(ctx, _AO, 0.6); ctx.move_to(L * 0.5, -1); ctx.curve_to(L * 0.8, -4, L * 0.55, -8, L * 0.8, -9); ctx.stroke()
        ctx.set_line_width(3.4); col(ctx, F['body']); ctx.move_to(L * 0.5, -1); ctx.curve_to(L * 0.8, -4, L * 0.55, -8, L * 0.8, -9); ctx.stroke()
        hx, hy = L * 0.82, -9.5
        fill_ellipse(ctx, hx, hy, 3.0, 2.4, F['body'])
        poly(ctx, [(hx + 2, hy - 0.8), (hx + 11, hy + 0.2), (hx + 2, hy + 1)], '#f2c14e')
        fill_ellipse(ctx, hx + 0.8, hy - 0.6, 0.7, 0.7, '#111111')
    elif kind == 'bat':
        hx, hy = L * 0.62, -0.5
        fill_ellipse(ctx, hx, hy, 2.8, 2.5, F['body'])
        poly(ctx, [(hx - 1.5, hy - 1.8), (hx - 1, hy - 4.5), (hx + 0.3, hy - 2)], F['body'])
        poly(ctx, [(hx + 0.5, hy - 2), (hx + 1.5, hy - 4.5), (hx + 2, hy - 1.5)], F['body'])
        fill_ellipse(ctx, hx + 1.2, hy - 0.6, 0.45, 0.45, '#ffd166')
    else:
        hx, hy = L * 0.68, -1.5
        fill_ellipse(ctx, hx, hy, L * 0.2 + 0.8, L * 0.19 + 0.8, _AO, 0.7)
        fill_ellipse(ctx, hx, hy, L * 0.2, L * 0.19, F['body'] if kind != 'maya' else '#7a4a2a')
        if kind == 'swallow':
            fill_ellipse(ctx, hx + 0.5, hy + 1.6, 1.8, 1.2, '#b5541c')                                        # rust throat
        if kind == 'maya':
            fill_ellipse(ctx, hx + 0.3, hy + 1.4, 1.0, 0.9, '#111111'); fill_ellipse(ctx, hx - 0.6, hy + 0.2, 1.0, 0.7, '#f5efe0')   # black bib, white cheek
        if kind == 'pigeon':
            fill_ellipse(ctx, hx - 1.5, hy + 1.5, 2.2, 1.6, '#4f9d69', 0.6)
        poly(ctx, [(hx + L * 0.18, hy - 0.5), (hx + L * 0.18 + (3.5 if kind == 'pigeon' else 2.5), hy + 0.2), (hx + L * 0.18, hy + 0.8)],
             '#3a3a3a' if kind != 'maya' else '#2b2b2b')
        fill_ellipse(ctx, hx + 0.8, hy - 0.6, 0.6, 0.6, '#e85d04' if kind == 'pigeon' else '#111111')
    wing(True)
    ctx.restore()


def av_flock(ctx, t, kind, n, y0, speed, d=1, seed=1, s=1.0, spread=(260, 70), form='loose', period=None):
    """A flock crossing the frame. form: 'loose' (scattered, each bird its own bob), 'v' (V formation, egrets),
    'circle' (pigeons wheeling round in a wide loop), 'erratic' (bats). Depth: nearer birds bigger and lower."""
    rnd = random.Random(seed)
    span = W + 500
    for k in range(n):
        dep = rnd.uniform(0.7, 1.25)
        if form == 'v':
            row = (k + 1) // 2; side = 1 if k % 2 else -1
            ox, oy = -row * 34, side * row * 18
            dep = 1.0 - row * 0.04
        else:
            ox, oy = rnd.uniform(-spread[0] / 2, spread[0] / 2), rnd.uniform(-spread[1] / 2, spread[1] / 2)
        if form == 'circle':
            T = period or 14.0
            a = 2 * PI * ((t / T) + k * 0.025) + seed
            bx = 540 + math.cos(a) * 520 + ox * 0.4
            by = y0 + math.sin(a) * 60 + oy
            face = -1 if math.sin(a) > 0 else 1
        else:
            bx = ((t * speed * dep + ox + seed * 137) % span) - 250
            bx = bx if d > 0 else W - bx
            by = y0 + oy + 6 * math.sin(t * 1.7 + k)
            face = d
            if form == 'erratic':
                bx += 30 * math.sin(t * 3.1 + k * 2.3); by += 22 * math.sin(t * 4.3 + k * 1.1)
                face = 1 if math.cos(t * 3.1 + k * 2.3) * 30 * 3.1 + speed * d > 0 else -1
        if kind == 'maya':
            by += -10 * abs(math.sin(t * 3.0 + k))                                                     # bounding
        av_flyer(ctx, kind, bx, by, s * dep, face, t, ph=k * 0.37)

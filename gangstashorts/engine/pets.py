# ANDINGTV pets (user's own, 2026-12-05): 3 Shih Tzu dogs + 3 cats who wander into scenes at random
# and sometimes play with the characters. exec'd inside a spec (uses the engine drawing helpers).
#   Dogs (Shih Tzu, light tricolor): DONG, JURIES, POMPOM
#   Cats: ACE (black), GINGER (orange tiger), ALFIE (white)
PET_CAST = {
    'DONG':   dict(kind='dog', base='#fbf7ef', p1='#c99a5b', p2='#e8c9a0', bow='#3a86ff'),
    'JURIES': dict(kind='dog', base='#fffaf2', p1='#d8b68a', p2='#8a6a4d', bow='#ff70a6'),
    'POMPOM': dict(kind='dog', base='#fffdf8', p1='#ecd29c', p2='#d9c7b0', bow='#ffd60a'),
    'ACE':    dict(kind='cat', fur='#161616', belly='#2a2a2a', eye='#ffd60a', stripes=None),
    'GINGER': dict(kind='cat', fur='#f28c28', belly='#ffd8a8', eye='#7cb518', stripes='#c2560c'),
    'ALFIE':  dict(kind='cat', fur='#f8f9fa', belly='#ffffff', eye='#4dabf7', stripes=None),
}
PET_SEED = globals().get('PET_SEED', 1)
_PO = '#2b2b2b'   # outline


def _oe(ctx, x, y, rx, ry, c, lw=1.6):
    fill_ellipse(ctx, x, y, rx + lw, ry + lw, _PO)
    fill_ellipse(ctx, x, y, rx, ry, c)


def _heart(ctx, x, y, r, a=1.0, c='#ff4d6d'):
    fill_ellipse(ctx, x - r * 0.5, y, r * 0.6, r * 0.6, c, a)
    fill_ellipse(ctx, x + r * 0.5, y, r * 0.6, r * 0.6, c, a)
    poly(ctx, [(x - r * 1.05, y + r * 0.2), (x + r * 1.05, y + r * 0.2), (x, y + r * 1.25)], c, a)


def draw_shihtzu(ctx, P, x, y, s, face, t, mode='walk'):
    """Fluffy Shih Tzu, side view. y = ground. mode: walk / run / sit / jump."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 if face > 0 else -1), s)
    b, p1, p2 = P['base'], P['p1'], P['p2']
    sp = 16 if mode == 'run' else 10
    if mode == 'jump':          # up on hind legs, pawing at the character
        hop = -abs(math.sin(t * 7)) * 10
        ctx.translate(0, hop); ctx.rotate(-0.85)
    wag = math.sin(t * (18 if mode != 'sit' else 12)) * 5
    if mode == 'sit':
        _oe(ctx, -16, -48 + wag * 0.3, 9, 12, b); fill_ellipse(ctx, -16, -55 + wag * 0.3, 6, 6, p1)        # tail plume
        _oe(ctx, 0, -28, 22, 22, b)
        fill_ellipse(ctx, -6, -36, 13, 10, p1)
        _oe(ctx, -10, -7, 15, 8, b)                                                                     # folded hind leg
        for dx in (8, 15):
            _oe(ctx, dx, -10, 5, 11, b); _oe(ctx, dx + 2, -2, 6, 4, b)
        hx, hy = 14, -56
    else:
        _oe(ctx, -30, -40, 10, 14, b); fill_ellipse(ctx, -31 + wag * 0.4, -50, 8, 7, p1)                  # plumed tail over the back
        for k, dx in enumerate((-20, -10, 12, 22)):
            sw = math.sin(t * sp + k * PI) * (5 if mode != 'jump' else 2)
            _oe(ctx, dx + sw, -7, 5, 9, b); _oe(ctx, dx + sw + 2, -1, 6, 4, b)
        _oe(ctx, 0, -24, 32, 17, b)
        fill_ellipse(ctx, -6, -31, 19, 9, p1); fill_ellipse(ctx, -20, -24, 9, 8, p2)
        for k in range(6):                                                                              # long silky fur fringe
            fill_ellipse(ctx, -24 + k * 9, -10, 6, 6, b)
        hx, hy = 30, -40 + math.sin(t * sp * 0.5) * 1.5
    # head
    _oe(ctx, hx, hy, 18, 16, b)
    fill_ellipse(ctx, hx - 2, hy - 8, 11, 7, p2)
    _oe(ctx, hx - 9, hy + 6, 7, 15, p1)                                                                 # long hanging ear
    fill_ellipse(ctx, hx + 9, hy + 10, 12, 8, b)                                                        # beard / mustache fluff
    fill_ellipse(ctx, hx + 6, hy - 3, 3.4, 3.4, '#111111'); fill_ellipse(ctx, hx + 7, hy - 4, 1.1, 1.1, '#ffffff')
    fill_ellipse(ctx, hx + 16, hy + 2, 3.2, 2.6, '#111111')
    if mode in ('jump', 'sit', 'run'):
        fill_ellipse(ctx, hx + 13, hy + 10, 2.6, 3.4, '#ff8fab')                                         # happy tongue
    fill_ellipse(ctx, hx + 1, hy - 18, 6, 6, p1)                                                        # topknot with a bow
    poly(ctx, [(hx + 1, hy - 23), (hx - 8, hy - 28), (hx - 8, hy - 18)], P['bow'])
    poly(ctx, [(hx + 1, hy - 23), (hx + 10, hy - 28), (hx + 10, hy - 18)], P['bow'])
    fill_ellipse(ctx, hx + 1, hy - 23, 2.5, 2.5, '#ffffff')
    ctx.restore()


def draw_cat(ctx, P, x, y, s, face, t, mode='walk'):
    """Cartoon cat, side view. y = ground. mode: walk / sit / rub / sleep."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s * (1 if face > 0 else -1), s)
    f, e = P['fur'], P['eye']
    if mode == 'sleep':
        _oe(ctx, 0, -12, 26, 13, f)
        for k in range(8):
            a = PI * 0.9 + k * 0.17
            fill_ellipse(ctx, 26 * math.cos(a) * 1.05, -10 + 13 * math.sin(a) * 1.05, 5, 5, f)
        _oe(ctx, 18, -14, 11, 10, f)
        poly(ctx, [(12, -20), (14, -31), (20, -22)], f); poly(ctx, [(20, -22), (26, -31), (27, -18)], f)
        line(ctx, 17, -14, 22, -14, 1.6, '#111111' if f != '#161616' else '#888888')
        for k in range(3):
            ph = (t * 0.5 + k / 3) % 1
            text(ctx, 'z', 30 + 14 * ph, -34 - 30 * ph, 12, '#ffffff' if f == '#161616' else '#333333')
        ctx.restore(); return
    if mode == 'sit':
        sw = math.sin(t * 2) * 6
        ctx.set_line_width(7); col(ctx, f); ctx.move_to(-8, -3); ctx.curve_to(-28, -2, -32 + sw, -14, -22 + sw, -20); ctx.stroke()
        _oe(ctx, 0, -24, 15, 22, f)
        fill_ellipse(ctx, 5, -22, 7, 14, P['belly'])
        for dx in (4, 11):
            _oe(ctx, dx, -6, 3.5, 8, f)
        hx, hy = 6, -52
    else:
        rub = mode == 'rub'
        if rub:
            ctx.rotate(0.06 * math.sin(t * 5))
        tail_up = rub or True
        ctx.set_line_width(7); col(ctx, _PO)
        ctx.move_to(-24, -24); ctx.curve_to(-38, -40, -30, -62, -40 + 6 * math.sin(t * 3), -66); ctx.stroke()
        ctx.set_line_width(5); col(ctx, f)
        ctx.move_to(-24, -24); ctx.curve_to(-38, -40, -30, -62, -40 + 6 * math.sin(t * 3), -66); ctx.stroke()
        for k, dx in enumerate((-17, -9, 13, 21)):
            swg = math.sin(t * (9 if not rub else 4) + k * PI) * 5
            line(ctx, dx, -16, dx + swg, 0, 7, _PO); line(ctx, dx, -16, dx + swg, -1, 5, f)
        _oe(ctx, 0, -22, 28, 12, f)
        fill_ellipse(ctx, 4, -15, 18, 5, P['belly'])
        if P['stripes']:
            for k in range(5):
                line(ctx, -18 + k * 8, -33, -16 + k * 8, -24, 3, P['stripes'])
        hx, hy = 30, -34
    _oe(ctx, hx, hy, 12, 11, f)
    poly(ctx, [(hx - 9, hy - 6), (hx - 7, hy - 21), (hx - 1, hy - 10)], f)
    poly(ctx, [(hx + 1, hy - 10), (hx + 7, hy - 21), (hx + 10, hy - 5)], f)
    poly(ctx, [(hx - 7, hy - 8), (hx - 6, hy - 17), (hx - 3, hy - 10)], '#ffadc0')
    if P['stripes']:
        line(ctx, hx - 2, hy - 10, hx - 2, hy - 5, 2.4, P['stripes']); line(ctx, hx + 3, hy - 10, hx + 3, hy - 5, 2.4, P['stripes'])
    fill_ellipse(ctx, hx + 4, hy - 2, 2.8, 3.4, e); fill_ellipse(ctx, hx + 4, hy - 2, 0.9, 2.8, '#111111')
    fill_ellipse(ctx, hx + 11, hy + 3, 1.8, 1.4, '#ff8fab')
    wc = '#dddddd' if f == '#161616' else '#555555'
    for dy in (-1, 2):
        line(ctx, hx + 9, hy + 4, hx + 20, hy + 4 + dy * 2, 0.9, wc)
    ctx.restore()


def draw_pet(ctx, name, x, y, s, face, t, mode):
    P = PET_CAST[name]
    if P['kind'] == 'dog':
        draw_shihtzu(ctx, P, x, y, s, face, t, mode)
    else:
        draw_cat(ctx, P, x, y, s, face, t, mode)


def _pet_tag(ctx, name, x, y, k):
    w = max(70, len(name) * 14 * k + 22)
    fill_rrect(ctx, x - w / 2, y + 8, w, 28 * k, 8, '#111111', 0.8)
    text(ctx, name, x, y + 8 + 14 * k, max(14, int(20 * k)), '#ffd60a')


_PET_PLANS = {}
_PET_ORDER = []


def _pet_plans(gi, g0, g1, G, pos):
    if gi in _PET_PLANS:
        return _PET_PLANS[gi]
    rnd = random.Random(PET_SEED * 1000 + gi * 7)
    if not _PET_ORDER:
        o = list(PET_CAST); random.Random(PET_SEED).shuffle(o); _PET_ORDER.extend(o * 6)
    dur = g1 - g0
    if G.get('pets') is not None:
        n = len(G['pets'])
    else:
        n = rnd.choice((0, 1, 1, 2)) if dur > 7 else rnd.choice((0, 1))
    front = [c for c in G['cast'] if c in pos and pos[c][1] >= 1600] or [c for c in G['cast'] if c in pos]
    plans = []
    for k in range(n):
        name = G['pets'][k] if G.get('pets') else _PET_ORDER.pop(0)
        kind = PET_CAST[name]['kind']
        tgt = rnd.choice(front)
        tx, ty, th = pos[tgt]
        side = rnd.choice((-1, 1))
        act = rnd.choice(('sit', 'jump', 'jump', 'run')) if kind == 'dog' else rnd.choice(('sit', 'rub', 'rub', 'sleep'))
        t0 = g0 + rnd.uniform(0.3, max(0.4, dur * 0.45)) + k * 1.8
        stay = min(max(2.5, dur * 0.4), rnd.uniform(3.5, 6.5))
        sx = min(max(tx + side * 0.3 * th, 80), W - 80)
        plans.append(dict(name=name, kind=kind, tgt=tgt, x=sx, tx=tx, y=ty + 10, h=th, act=act, t0=t0, stay=stay,
                          enter=(-90 if sx < 540 else W + 90), exit=(W + 90 if sx < 540 else -90)))
    _PET_PLANS[gi] = plans
    if os.environ.get('PET_DBG'):
        print('PETS', gi, [(q['name'], q['act'], q['tgt'], round(q['t0'], 1)) for q in plans], flush=True)
    return plans


def PET_LAYER(ctx, t, tg, gi, g0, g1, pos, G):
    for p in _pet_plans(gi, g0, g1, G, pos):
        k = p['h'] / H_FRONT
        s = (0.42 if p['kind'] == 'dog' else 0.38) * p['h'] / 60
        spd = 330 * k
        if p['act'] == 'run':         # zoomies straight across the stage
            dt = tg - p['t0']; L = abs(p['exit'] - p['enter'])
            if 0 <= dt <= L / (spd * 2.2):
                d = 1 if p['exit'] > p['enter'] else -1
                x = p['enter'] + d * spd * 2.2 * dt
                draw_pet(ctx, p['name'], x, p['y'] - abs(math.sin(dt * 14)) * 6 * k, s, d, tg, 'run')
                _pet_tag(ctx, p['name'], x, p['y'], k)
            continue
        t_in = abs(p['x'] - p['enter']) / spd
        t_out = abs(p['exit'] - p['x']) / spd
        dt = tg - p['t0']
        if dt < 0 or dt > t_in + p['stay'] + t_out:
            continue
        if dt < t_in:
            d = 1 if p['x'] > p['enter'] else -1
            x, mode, face = p['enter'] + d * spd * dt, 'walk', d
        elif dt < t_in + p['stay']:
            x = p['x']; face = 1 if p['tx'] > x else -1
            mode = p['act']
            if mode == 'jump':
                x = p['tx'] - face * 0.17 * p['h']
            elif mode == 'rub':
                x = p['tx'] - face * 0.12 * p['h'] + math.sin((dt - t_in) * 2.2) * 0.08 * p['h']
                mode = 'rub'
            if mode in ('jump', 'rub'):     # a little love for the character
                for j in range(3):
                    ph = ((dt - t_in) * 0.7 + j / 3) % 1
                    _heart(ctx, x + face * 20 * k + 12 * math.sin(ph * 6 + j), p['y'] - 0.32 * p['h'] - ph * 0.3 * p['h'], 9 * k, 1 - ph)
        else:
            d = 1 if p['exit'] > p['x'] else -1
            x, mode, face = p['x'] + d * spd * (dt - t_in - p['stay']), 'walk', d
        draw_pet(ctx, p['name'], x, p['y'], s, face, tg, mode)
        _pet_tag(ctx, p['name'], x, p['y'], k)

"""Packed concert crowd seen from behind (reference style: flat colours, clean dark outlines, raised hands,
phones, caps). Fills the whole visible width (engine.VIEW) with overlapping rows so there are no gaps."""
import math, random
import engine as E
from engine import fill_ellipse, col, line

INK = '#2a2226'
SKINS = ['#f1c27d', '#e0ac69', '#c68642', '#8d5524', '#a0673f', '#d9a07a', '#6b4226', '#f3d1b5']
HAIRS = ['#1a1110', '#2b1d14', '#3b2a1d', '#5a3825', '#0d0d0d', '#7a5230', '#b08a5a', '#262626']
SHIRTS = ['#e9ecef', '#1d3557', '#6c757d', '#9b2226', '#2a9d8f', '#e76f51', '#111111', '#457b9d', '#f4a261',
          '#6a4c93', '#3a5a40', '#ffffff', '#264653', '#bc4749']


def _view():
    return getattr(E, 'VIEW', (0, 1080))


def _blob(ctx, x, y, rx, ry, c, lw):
    E.ellipse(ctx, x, y, rx, ry); col(ctx, c); ctx.fill_preserve()
    ctx.set_line_width(lw); col(ctx, INK); ctx.stroke()


def _cap(ctx, x0, y0, x1, y1):
    ctx.move_to(x0, y0); ctx.line_to(x1, y1)


def hand(ctx, hx, hy, ang, w, skin, lw, mirror=1, gesture='open', wob=0.0):
    """Anatomical cartoon hand seen from behind (back of the hand): palm block, 4 fingers of real relative
    length (index .9, middle 1, ring .93, pinky .72) with knuckle creases, thumb on the body side.
    ang = direction from wrist to fingertips. gesture: open | together | peace | point | fist."""
    ctx.save()
    ctx.translate(hx, hy); ctx.rotate(ang + math.pi / 2 + wob)
    pw, ph = w * 1.28, w * 1.15                      # palm width / height (wrist at +ph/2)
    fw = pw / 4.1                                    # finger width
    L0 = ph * 1.0
    base_y = -ph / 2 + fw * 0.25
    xs = [mirror * pw * 0.37, mirror * pw * 0.125, -mirror * pw * 0.125, -mirror * pw * 0.37]   # index..pinky
    lens = [0.9, 1.0, 0.93, 0.72]
    spread = {'open': 0.17, 'together': 0.035, 'peace': 0.2, 'point': 0.05, 'fist': 0.0}[gesture]
    ext = {'open': (1, 1, 1, 1), 'together': (1, 1, 1, 1), 'peace': (1, 1, 0, 0), 'point': (1, 0, 0, 0), 'fist': (0, 0, 0, 0)}[gesture]
    segs = []                                        # (x0, y0, x1, y1, width)
    for k in range(4):
        a = (k - 1.5) * -mirror * spread if gesture != 'peace' else (0.18 * mirror if k == 0 else -0.14 * mirror if k == 1 else 0)
        if ext[k]:
            L = L0 * lens[k]
            segs.append((xs[k], base_y, xs[k] + math.sin(a) * L, base_y - math.cos(a) * L, fw * (0.92 if k == 3 else 1.0)))
        else:                                        # curled: short stub folded toward the palm
            segs.append((xs[k], base_y + fw * 0.15, xs[k], base_y - fw * 0.55, fw * 1.05))
    # thumb: from the lower body-side corner, angled out; folded across the palm for fist/peace/point
    if gesture in ('fist', 'peace', 'point'):
        th = (mirror * pw * 0.44, ph * 0.02, mirror * pw * 0.06, -ph * 0.2, fw * 1.08)
    else:
        ta = mirror * (0.72 if gesture == 'open' else 0.4)
        tl = L0 * 0.5
        th = (mirror * pw * 0.4, ph * 0.22, mirror * pw * 0.4 + math.sin(ta) * tl, ph * 0.22 - math.cos(ta) * tl, fw * 1.2)
    # pass 1: dark outline of the whole silhouette
    col(ctx, INK); ctx.set_line_cap(1); ctx.set_line_join(1)
    E.rrect(ctx, -pw / 2, -ph / 2, pw, ph * 1.05, pw * 0.3); ctx.set_line_width(2 * lw); ctx.fill_preserve(); ctx.stroke()
    for (x0, y0, x1, y1, fwk) in segs + [th]:
        _cap(ctx, x0, y0, x1, y1); ctx.set_line_width(fwk + 2 * lw); ctx.stroke()
    # pass 2: skin fill
    col(ctx, skin)
    E.rrect(ctx, -pw / 2, -ph / 2, pw, ph * 1.05, pw * 0.3); ctx.fill()
    for (x0, y0, x1, y1, fwk) in segs:
        _cap(ctx, x0, y0, x1, y1); ctx.set_line_width(fwk); ctx.stroke()
    # thumb over the palm keeps its own edge
    x0, y0, x1, y1, fwk = th
    if gesture in ('fist', 'peace', 'point'):
        _cap(ctx, x0, y0, x1, y1); ctx.set_line_width(fwk + 2 * lw * 0.7); col(ctx, INK); ctx.stroke()
    _cap(ctx, x0, y0, x1, y1); ctx.set_line_width(fwk); col(ctx, skin); ctx.stroke()
    if w > 9:                                        # details only when big enough to read
        dk = E.shade(skin, 0.72)
        ctx.set_line_width(max(0.8, lw * 0.55))
        for (x0, y0, x1, y1, fwk) in segs:
            dx, dy = x1 - x0, y1 - y0
            n = math.hypot(dx, dy) or 1
            if n > fw * 1.2:                         # knuckle creases at ~1/2 and ~3/4 of the finger
                for f_ in (0.5, 0.76):
                    cx, cy = x0 + dx * f_, y0 + dy * f_
                    px, py = -dy / n * fwk * 0.28, dx / n * fwk * 0.28
                    ctx.move_to(cx - px, cy - py); ctx.line_to(cx + px, cy + py); col(ctx, dk); ctx.stroke()
            # shadow side of each finger
            ox = -mirror * fwk * 0.28
            _cap(ctx, x0 + ox, y0, x1 + ox * 0.8, y1 + fwk * 0.25); ctx.set_line_width(fwk * 0.22); col(ctx, dk, 0.35); ctx.stroke()
        # knuckle bumps along the top of the back of the hand + tendons
        for k in range(4):
            E.ellipse(ctx, xs[k], -ph / 2 + fw * 0.55, fw * 0.32, fw * 0.18); col(ctx, dk, 0.45); ctx.fill()
            ctx.move_to(xs[k] * 0.6, ph * 0.35); ctx.line_to(xs[k] * 0.92, -ph / 2 + fw * 0.9)
            ctx.set_line_width(max(0.6, lw * 0.35)); col(ctx, dk, 0.3); ctx.stroke()
    ctx.restore()


def _arm(ctx, sx, sy, hx, hy, w, skin, lw, sleeve=None, mirror=1, gesture='open', wob=0.0):
    ctx.set_line_cap(1)
    ang = math.atan2(hy - sy, hx - sx)
    # forearm tapers to the wrist; stop just inside the palm so the hand sits on top
    wx, wy = hx - math.cos(ang) * w * 0.45, hy - math.sin(ang) * w * 0.45
    ctx.move_to(sx, sy); ctx.line_to(wx, wy)
    ctx.set_line_width(w + 2 * lw); col(ctx, INK); ctx.stroke()
    ctx.move_to(sx, sy); ctx.line_to(wx, wy)
    ctx.set_line_width(w * 0.92); col(ctx, skin); ctx.stroke()
    if sleeve:
        mx, my = sx + (hx - sx) * 0.3, sy + (hy - sy) * 0.3
        ctx.move_to(sx, sy); ctx.line_to(mx, my)
        ctx.set_line_width(w * 1.25 + 2 * lw); col(ctx, INK); ctx.stroke()
        ctx.move_to(sx, sy); ctx.line_to(mx, my)
        ctx.set_line_width(w * 1.25); col(ctx, sleeve); ctx.stroke()
    hand(ctx, hx, hy, ang, w, skin, lw * 0.8, mirror=mirror, gesture=gesture, wob=wob)


def crowd(ctx, t, seed=1, y_back=1380, y_front=1960, rows=6, size=1.0, dim_back=0.55, light=None):
    """y_back: shoulder line of the farthest row; y_front: shoulder line of the nearest row (can sit below frame).
    size: head radius of the front row in px / 60."""
    x0, x1 = _view()
    rng = random.Random(seed)
    # solid mass behind the rows so nothing shows through
    E.vgrad(ctx, x0 - 20, y_back - 60 * size * 0.45, x1 - x0 + 40, 2000, [(0, '#2b2124'), (1, '#120d0e')])
    for r in range(rows):
        f = r / max(1, rows - 1)                     # 0 back .. 1 front
        sc = size * (0.42 + 0.58 * f)
        hr = 60 * sc                                  # head radius
        y = y_back + (y_front - y_back) * (f ** 1.25)
        dim = dim_back + (1 - dim_back) * f
        lw = max(1.0, 3.2 * sc)
        step = hr * 2.05
        x = x0 - rng.uniform(0, step)
        people = []
        while x < x1 + step:
            people.append(x)
            x += step * rng.uniform(0.85, 1.05)
        for i, px in enumerate(people):
            ph = rng.random() * 6.283
            bounce = abs(math.sin(t * 4.0 + ph)) * 6 * sc
            cy = y - bounce
            skin = E.shade(rng.choice(SKINS), dim)
            hair = E.shade(rng.choice(HAIRS), dim)
            shirt = E.shade(rng.choice(SHIRTS), dim)
            pose = rng.random()
            sw = hr * 1.55
            # raised arms go behind the head of this person but in front of the row behind
            if pose < 0.55:
                k = rng.choice((-1, 1)) if pose < 0.3 else 0
                g = rng.choices(['open', 'together', 'peace', 'point', 'fist'], [0.42, 0.22, 0.12, 0.1, 0.14])[0]
                for side in ((k,) if k else (-1, 1)):
                    wav = math.sin(t * 5 + ph + side) * 0.12
                    hx = px + side * (hr * (0.9 + rng.random() * 0.5)) + math.sin(t * 3 + ph) * 6 * sc
                    hy = cy - hr * (3.2 + rng.random() * 0.9) + wav * hr
                    _arm(ctx, px + side * sw * 0.6, cy + hr * 0.2, hx, hy, hr * 0.38, skin, lw, sleeve=shirt, mirror=-side, gesture=g, wob=0.18 * math.sin(t * 6 + ph + side) if g in ('open', 'together') else 0.0)
                if rng.random() < 0.12:     # phone up
                    E.fill_rrect(ctx, hx - hr * 0.3, hy - hr * 0.9, hr * 0.6, hr * 1.0, hr * 0.1, '#111')
                    E.fill_rrect(ctx, hx - hr * 0.24, hy - hr * 0.84, hr * 0.48, hr * 0.85, hr * 0.06, '#7fb7d6', 0.9)
            # shoulders / torso
            E.rrect(ctx, px - sw, cy + hr * 0.55, sw * 2, hr * 3.2, hr * 0.7)
            col(ctx, shirt); ctx.fill_preserve(); ctx.set_line_width(lw); col(ctx, INK); ctx.stroke()
            # neck + head from behind (mostly hair)
            E.fill_rrect(ctx, px - hr * 0.38, cy + hr * 0.1, hr * 0.76, hr * 0.7, hr * 0.2, E.shade(skin, 0.9))
            _blob(ctx, px - hr * 0.98, cy - hr * 0.1, hr * 0.17, hr * 0.26, skin, lw * 0.8)   # ears
            _blob(ctx, px + hr * 0.98, cy - hr * 0.1, hr * 0.17, hr * 0.26, skin, lw * 0.8)
            hs = rng.random()
            if hs < 0.18:      # cap
                _blob(ctx, px, cy - hr * 0.2, hr, hr * 0.98, hair, lw)
                cap = E.shade(rng.choice(['#111111', '#1d3557', '#9b2226', '#e9ecef', '#3a5a40']), dim)
                E.ellipse(ctx, px, cy - hr * 0.45, hr * 1.02, hr * 0.78); col(ctx, cap); ctx.fill_preserve()
                ctx.set_line_width(lw); col(ctx, INK); ctx.stroke()
                line(ctx, px - hr * 0.6, cy - hr * 0.05, px + hr * 0.6, cy - hr * 0.05, lw * 1.4, E.shade(cap, 0.7))
            elif hs < 0.36:    # long hair
                E.rrect(ctx, px - hr * 1.02, cy - hr * 1.0, hr * 2.04, hr * 2.4, hr * 0.9)
                col(ctx, hair); ctx.fill_preserve(); ctx.set_line_width(lw); col(ctx, INK); ctx.stroke()
                for s_ in (-0.45, 0, 0.45):
                    line(ctx, px + s_ * hr, cy - hr * 0.6, px + s_ * hr * 1.1, cy + hr * 1.2, lw * 0.6, E.shade(hair, 0.7), 0.8)
            elif hs < 0.52:    # curly / afro
                _blob(ctx, px, cy - hr * 0.15, hr * 1.18, hr * 1.12, hair, lw)
                for _ in range(7):
                    a = rng.random() * 6.283
                    fill_ellipse(ctx, px + math.cos(a) * hr * 0.6, cy - hr * 0.15 + math.sin(a) * hr * 0.6, hr * 0.14, hr * 0.14, E.shade(hair, 1.25), 0.6)
            else:              # short hair
                _blob(ctx, px, cy - hr * 0.15, hr, hr * 1.02, hair, lw)
                ctx.move_to(px - hr * 0.7, cy + hr * 0.45)
                ctx.curve_to(px - hr * 0.3, cy + hr * 0.6, px + hr * 0.3, cy + hr * 0.6, px + hr * 0.7, cy + hr * 0.45)
                ctx.set_line_width(lw * 0.7); col(ctx, E.shade(hair, 0.6)); ctx.stroke()
        if light:
            E.rect(ctx, x0 - 20, y - hr * 1.2, x1 - x0 + 40, hr * 4, light, 0.05 * (1 - f))

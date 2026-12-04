"""Detailed props: championship trophy, basketball hoop, arena crowd.

Objects should look like the real thing (base, stem, handles, engraving, glass, net, people),
not a flat placeholder shape. Shapes stay generic (no league logos or trademarked designs).
"""
import engine as _engine_mod
import math
import random
import cairo
from engine import *

GOLD_D = '#9c6b12'
GOLD_M = '#d4a017'
GOLD_L = '#ffe27a'


def _metal_grad(x0, x1, base=GOLD_M, dark=GOLD_D, light=GOLD_L):
    g = cairo.LinearGradient(x0, 0, x1, 0)
    for st, c in ((0.0, dark), (0.18, base), (0.34, light), (0.5, base), (0.78, dark), (1.0, shade(dark, 0.8))):
        r, gg, b = hex2rgb(c)
        g.add_color_stop_rgb(st, r, gg, b)
    return g


def hex2rgb(c):
    if not isinstance(c, str):
        return tuple(c[:3])
    c = c.lstrip('#')
    return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))


def _fill_path(ctx, src, outline=OUTLINE, lw=3.0):
    col(ctx, src) if isinstance(src, (str, tuple)) else ctx.set_source(src)
    ctx.fill_preserve()
    ctx.set_line_width(lw)
    col(ctx, outline)
    ctx.stroke()


def trophy_cup(ctx, x, y, s, t, c=None, plate='CHAMPIONS'):
    """Championship cup standing on (x, y): wooden plinth with gold plate, stem with knot,
    bowl with rim and engraved band, two loop handles, reflections and a sparkle."""
    base = c or GOLD_M
    dark = shade(base, 0.62)
    light = '#fff3b0'
    lw = max(1.5, 3.2 * s)
    radial_glow(ctx, x, y - 230 * s, 260 * s, base, 0.22)
    # plinth: two tiers of dark wood with bevels
    for (w_, h_, y_) in ((150, 46, 0), (120, 40, -46)):
        g = cairo.LinearGradient(0, y + (y_ - h_) * s, 0, y + y_ * s)
        g.add_color_stop_rgb(0, *hex2rgb('#5a3a26')); g.add_color_stop_rgb(1, *hex2rgb('#2b1a10'))
        ctx.new_path(); ctx.rectangle(x - w_ * s, y + (y_ - h_) * s, 2 * w_ * s, h_ * s)
        _fill_path(ctx, g, lw=lw)
        rect(ctx, x - w_ * s + lw, y + (y_ - h_) * s + lw, 2 * w_ * s - 2 * lw, 4 * s, '#8a5a3c', 0.8)
    # engraved plate
    fill_rrect(ctx, x - 80 * s, y - 78 * s, 160 * s, 26 * s, 3 * s, OUTLINE)
    ctx.new_path(); ctx.rectangle(x - 77 * s, y - 75 * s, 154 * s, 20 * s)
    ctx.set_source(_metal_grad(x - 77 * s, x + 77 * s, base, dark, light)); ctx.fill()
    if s > 0.45:
        text(ctx, plate, x, y - 65 * s, max(8, 13 * s), '#4a3000')
    # foot of the cup (flared)
    ctx.new_path()
    ctx.move_to(x - 70 * s, y - 86 * s)
    ctx.curve_to(x - 64 * s, y - 112 * s, x - 26 * s, y - 116 * s, x - 18 * s, y - 140 * s)
    ctx.line_to(x + 18 * s, y - 140 * s)
    ctx.curve_to(x + 26 * s, y - 116 * s, x + 64 * s, y - 112 * s, x + 70 * s, y - 86 * s)
    ctx.close_path()
    _fill_path(ctx, _metal_grad(x - 70 * s, x + 70 * s, base, dark, light), lw=lw)
    # stem with a knot
    ctx.new_path(); ctx.rectangle(x - 13 * s, y - 196 * s, 26 * s, 58 * s)
    _fill_path(ctx, _metal_grad(x - 13 * s, x + 13 * s, base, dark, light), lw=lw)
    ctx.new_path(); ellipse(ctx, x, y - 170 * s, 26 * s, 13 * s)
    _fill_path(ctx, _metal_grad(x - 26 * s, x + 26 * s, base, dark, light), lw=lw)
    # handles (loops) behind the bowl
    for k in (-1, 1):
        ctx.new_path()
        ctx.move_to(x + k * 82 * s, y - 360 * s)
        ctx.curve_to(x + k * 150 * s, y - 370 * s, x + k * 150 * s, y - 250 * s, x + k * 52 * s, y - 240 * s)
        ctx.set_line_width(22 * s + 2 * lw); col(ctx, OUTLINE); ctx.stroke_preserve()
        ctx.set_line_width(22 * s); ctx.set_source(_metal_grad(x - 150 * s, x + 150 * s, base, dark, light)); ctx.stroke_preserve()
        ctx.set_line_width(5 * s); col(ctx, light, 0.55); ctx.stroke()
    # bowl
    ctx.new_path()
    ctx.move_to(x - 96 * s, y - 380 * s)
    ctx.curve_to(x - 96 * s, y - 270 * s, x - 50 * s, y - 212 * s, x - 16 * s, y - 196 * s)
    ctx.line_to(x + 16 * s, y - 196 * s)
    ctx.curve_to(x + 50 * s, y - 212 * s, x + 96 * s, y - 270 * s, x + 96 * s, y - 380 * s)
    ctx.close_path()
    _fill_path(ctx, _metal_grad(x - 96 * s, x + 96 * s, base, dark, light), lw=lw)
    # engraved band + laurel ticks
    ctx.save()
    ctx.new_path()
    ctx.move_to(x - 96 * s, y - 380 * s)
    ctx.curve_to(x - 96 * s, y - 270 * s, x - 50 * s, y - 212 * s, x - 16 * s, y - 196 * s)
    ctx.line_to(x + 16 * s, y - 196 * s)
    ctx.curve_to(x + 50 * s, y - 212 * s, x + 96 * s, y - 270 * s, x + 96 * s, y - 380 * s)
    ctx.close_path(); ctx.clip()
    rect(ctx, x - 100 * s, y - 330 * s, 200 * s, 30 * s, dark, 0.55)
    rect(ctx, x - 100 * s, y - 326 * s, 200 * s, 3 * s, light, 0.6)
    rect(ctx, x - 100 * s, y - 304 * s, 200 * s, 3 * s, light, 0.4)
    for k in range(-4, 5):
        line(ctx, x + k * 20 * s, y - 296 * s, x + k * 20 * s + 6 * s, y - 280 * s, 2.2 * s, dark, 0.6)
    # moving reflection streak
    rx_ = x - 70 * s + ((t * 0.35) % 1.0) * 140 * s
    poly(ctx, [(rx_, y - 380 * s), (rx_ + 18 * s, y - 380 * s), (rx_ - 10 * s, y - 196 * s), (rx_ - 28 * s, y - 196 * s)], '#ffffff', 0.25)
    ctx.restore()
    # star emblem
    star(ctx, x, y - 255 * s, 18 * s, '#fff7d1', 0.9)
    # rim (lip) of the bowl
    ctx.new_path(); ellipse(ctx, x, y - 380 * s, 98 * s, 16 * s)
    _fill_path(ctx, _metal_grad(x - 98 * s, x + 98 * s, base, dark, light), lw=lw)
    fill_ellipse(ctx, x, y - 381 * s, 84 * s, 10 * s, shade(base, 0.45))
    fill_ellipse(ctx, x - 30 * s, y - 384 * s, 26 * s, 3 * s, light, 0.5)
    sparkle(ctx, x + 70 * s, y - 360 * s + 8 * math.sin(t * 3), 14 * s, '#fff', 0.9)
    sparkle(ctx, x - 60 * s, y - 120 * s + 6 * math.sin(t * 2.3 + 1), 9 * s, '#fff', 0.7)


def star(ctx, x, y, r, c, a=1.0):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + rr * math.cos(ang), y + rr * math.sin(ang)))
    poly(ctx, pts, c, a)


def hoop(ctx, x, y, s, t, side=1, swish=0.0):
    """Basketball hoop with the base on the floor at (x, y). side=1 board faces left (hoop on the right side of the frame).
    Padded stanchion, arm, glass backboard with white border and target square, shot clock,
    orange ring with brackets, and a mesh net that sways (more when swish > 0)."""
    lw = max(1.5, 3 * s)
    # stanchion base (padded) and pole
    fill_rrect(ctx, x - 70 * s, y - 120 * s, 140 * s, 120 * s, 14 * s, OUTLINE)
    fill_rrect(ctx, x - 66 * s, y - 116 * s, 132 * s, 112 * s, 12 * s, '#1d3557')
    rect(ctx, x - 66 * s, y - 70 * s, 132 * s, 6 * s, '#14213d', 0.8)
    fill_rrect(ctx, x - 20 * s, y - 640 * s, 40 * s, 530 * s, 10 * s, OUTLINE)
    fill_rrect(ctx, x - 16 * s, y - 636 * s, 32 * s, 522 * s, 8 * s, '#2b4c7e')
    rect(ctx, x - 10 * s, y - 630 * s, 6 * s, 510 * s, '#ffffff', 0.18)
    # arm reaching toward the court
    ax = x - side * 150 * s
    poly(ctx, [(x, y - 640 * s), (x, y - 600 * s), (ax, y - 660 * s), (ax, y - 700 * s)], OUTLINE)
    poly(ctx, [(x, y - 634 * s), (x, y - 606 * s), (ax, y - 666 * s), (ax, y - 694 * s)], '#3d5a80')
    line(ctx, x, y - 560 * s, ax + side * 20 * s, y - 680 * s, 8 * s, '#3d5a80')
    # backboard (glass) — seen at an angle, so narrow-ish
    bw, bh = 250 * s, 170 * s
    bx = ax - bw / 2 - side * 6 * s
    by = y - 800 * s
    fill_rrect(ctx, bx - bw / 2 - lw, by - bh / 2 - lw, bw + 2 * lw, bh + 2 * lw, 6 * s, OUTLINE)
    g = cairo.LinearGradient(bx - bw / 2, by - bh / 2, bx + bw / 2, by + bh / 2)
    g.add_color_stop_rgba(0, 0.85, 0.95, 1.0, 0.55); g.add_color_stop_rgba(1, 0.6, 0.75, 0.9, 0.35)
    ctx.new_path(); ctx.rectangle(bx - bw / 2, by - bh / 2, bw, bh); ctx.set_source(g); ctx.fill()
    ctx.new_path(); ctx.rectangle(bx - bw / 2 + 4 * s, by - bh / 2 + 4 * s, bw - 8 * s, bh - 8 * s)
    ctx.set_line_width(8 * s); col(ctx, '#ffffff', 0.95); ctx.stroke()
    # glare streaks
    poly(ctx, [(bx - bw * 0.4, by - bh / 2 + 8 * s), (bx - bw * 0.3, by - bh / 2 + 8 * s), (bx - bw * 0.42, by + bh / 2 - 8 * s), (bx - bw * 0.48, by + bh / 2 - 8 * s)], '#ffffff', 0.35)
    # shooter's square
    sq_w, sq_h = 84 * s, 60 * s
    ctx.new_path(); ctx.rectangle(bx - sq_w / 2, by + bh / 2 - sq_h - 22 * s, sq_w, sq_h)
    ctx.set_line_width(6 * s); col(ctx, '#ffffff', 0.95); ctx.stroke()
    # shot clock on top
    fill_rrect(ctx, bx - 46 * s, by - bh / 2 - 46 * s, 92 * s, 40 * s, 5 * s, '#111')
    sc = 24 - int(t) % 25
    text(ctx, '%02d' % sc, bx, by - bh / 2 - 26 * s, max(10, 30 * s), '#ff3b30')
    # ring + brackets
    ry = by + bh / 2 - 10 * s
    fill_rrect(ctx, bx - 14 * s, ry - 18 * s, 28 * s, 22 * s, 3 * s, '#e85d04')
    rcx, rcy, rrx, rry = bx, ry + 6 * s, 56 * s, 13 * s
    # back half of the ring
    ctx.new_path(); ctx.save(); ctx.translate(rcx, rcy); ctx.scale(rrx, rry); ctx.arc(0, 0, 1, math.pi, 2 * math.pi); ctx.restore()
    ctx.set_line_width(9 * s); col(ctx, '#b24a00'); ctx.stroke()
    # net: diamond mesh tapering down, swaying
    sway = 4 * s * math.sin(t * 2.2) + swish * 14 * s * math.sin(t * 14)
    nh = 96 * s
    rows = 5
    pts_rows = []
    for r_ in range(rows + 1):
        f = r_ / rows
        wr = rrx * (1 - 0.42 * f)
        yy = rcy + f * nh
        dx = sway * f
        n_ = 8
        pts_rows.append([(rcx + dx + wr * math.cos(math.pi * (k + (0.5 if r_ % 2 else 0)) / n_), yy + rry * 0.6 * math.sin(math.pi * (k + (0.5 if r_ % 2 else 0)) / n_) * (1 - f))
                         for k in range(n_ + 1)])
    ctx.set_line_width(2.6 * s)
    col(ctx, '#ffffff', 0.92)
    for r_ in range(rows):
        a_, b_ = pts_rows[r_], pts_rows[r_ + 1]
        for k in range(len(a_) - 1):
            ctx.move_to(*a_[k]); ctx.line_to(*b_[k + 1 if r_ % 2 == 0 else k])
            ctx.move_to(*a_[k + 1]); ctx.line_to(*b_[k])
    ctx.stroke()
    # front half of the ring
    ctx.new_path(); ctx.save(); ctx.translate(rcx, rcy); ctx.scale(rrx, rry); ctx.arc(0, 0, 1, 0, math.pi); ctx.restore()
    ctx.set_line_width(11 * s + 2 * lw); col(ctx, OUTLINE); ctx.stroke_preserve()
    ctx.set_line_width(11 * s); col(ctx, '#ff6d00'); ctx.stroke()
    for k in range(-3, 4):
        fill_ellipse(ctx, rcx + k * rrx * 0.28, rcy + rry * math.sqrt(max(0, 1 - (k * 0.28) ** 2)), 2.2 * s, 2.2 * s, '#ffffff', 0.9)


_SKINS = ['#ffdbac', '#f1c27d', '#e0ac69', '#c68642', '#8d5524', '#5c3a21', '#3b2414']
_HAIR = ['#0d0907', '#2b1b0e', '#4a2c17', '#a0522d', '#d4a76a', '#111111']
_SHIRTS = ['#e63946', '#f1faee', '#1d3557', '#ffbe0b', '#3a86ff', '#111111', '#e85d04', '#2a9d8f', '#8338ec', '#ffffff']


def arena_crowd(ctx, t, y0, y1, seed=7, team=('#e63946', '#f1faee', '#1d3557'), density=1.0, signs=('LET\'S GO!', 'MVP', '#3'), light='#ffffff', board=('HOME OF THE ANSWER', 'DEFENSE!  DEFENSE!')):
    """Tiered arena stands from y0 (back) to y1 (front) full of individual fans:
    different skin tones, hair, caps, jerseys in team colours, some arms up, phone flashes, foam fingers and signs.
    Back rows are smaller and dimmer for depth; everyone bounces to the beat."""
    rng = random.Random(seed)
    rows = max(3, int((y1 - y0) / 52))
    # stand structure
    vgrad(ctx, 0, y0 - 40, W, y1 - y0 + 60, [(0, '#0d1b2a'), (1, '#1b263b')])
    for r in range(rows):
        f = r / max(1, rows - 1)                    # 0 = back, 1 = front
        yy = y0 + (y1 - y0) * (f ** 1.15)
        sc = 0.45 + 0.75 * f
        dim = 0.55 + 0.45 * f
        rect(ctx, 0, yy + 18 * sc, W, 6 * sc, '#0b132b', 0.9)           # row step
        rect(ctx, 0, yy + 24 * sc, W, 2 * sc, '#3a506b', 0.6)
        step = 34 * sc / density
        _vx0, _vx1 = getattr(_engine_mod, 'VIEW', (0, W))
        x = _vx0 - rng.random() * step
        while x < _vx1 + step:
            x += step * rng.uniform(0.85, 1.15)
            ph = rng.random() * 6.28
            bounce = abs(math.sin(t * 4.2 + ph)) * 5 * sc
            cx, cy = x, yy - bounce
            skin = rng.choice(_SKINS)
            shirt = rng.choice(team) if rng.random() < 0.6 else rng.choice(_SHIRTS)
            # torso
            fill_rrect(ctx, cx - 12 * sc, cy - 4 * sc, 24 * sc, 26 * sc, 7 * sc, shade(shirt, dim))
            if rng.random() < 0.35:   # jersey number
                text(ctx, str(rng.choice([3, 1, 23, 30, 6])), cx, cy + 8 * sc, max(6, 10 * sc), shade('#ffffff' if shirt not in ('#f1faee', '#ffffff', '#ffbe0b') else '#111111', dim))
            # arms
            pose = rng.random()
            if pose < 0.3:     # both arms up, waving
                w_ = math.sin(t * 5 + ph) * 0.3
                for k in (-1, 1):
                    line(ctx, cx + k * 10 * sc, cy, cx + k * (16 + 6 * w_) * sc, cy - 26 * sc, 6 * sc, shade(skin, dim))
                    fill_ellipse(ctx, cx + k * (16 + 6 * w_) * sc, cy - 28 * sc, 4 * sc, 4 * sc, shade(skin, dim))
            elif pose < 0.45:  # phone up with flash
                line(ctx, cx + 10 * sc, cy, cx + 16 * sc, cy - 22 * sc, 6 * sc, shade(skin, dim))
                fill_rrect(ctx, cx + 11 * sc, cy - 36 * sc, 10 * sc, 15 * sc, 2 * sc, '#222')
                if (int(t * 3 + ph * 7) % 9) == 0:
                    radial_glow(ctx, cx + 16 * sc, cy - 30 * sc, 18 * sc, light, 0.8)
                    fill_ellipse(ctx, cx + 16 * sc, cy - 30 * sc, 3 * sc, 3 * sc, '#ffffff')
            elif pose < 0.52:  # foam finger
                line(ctx, cx - 10 * sc, cy, cx - 18 * sc, cy - 24 * sc, 6 * sc, shade(skin, dim))
                fill_rrect(ctx, cx - 26 * sc, cy - 48 * sc, 16 * sc, 26 * sc, 4 * sc, shade(team[0], dim))
                fill_rrect(ctx, cx - 22 * sc, cy - 62 * sc, 7 * sc, 16 * sc, 3 * sc, shade(team[0], dim))
            elif pose < 0.57 and signs and sc > 0.8:  # sign held up
                sw = 70 * sc
                line(ctx, cx - 10 * sc, cy, cx - 14 * sc, cy - 22 * sc, 6 * sc, shade(skin, dim))
                line(ctx, cx + 10 * sc, cy, cx + 14 * sc, cy - 22 * sc, 6 * sc, shade(skin, dim))
                fill_rrect(ctx, cx - sw / 2, cy - 58 * sc, sw, 36 * sc, 3 * sc, '#fdfaf2')
                text(ctx, rng.choice(signs), cx, cy - 40 * sc, max(7, 14 * sc), team[0])
            else:              # clapping / arms down
                cl = abs(math.sin(t * 6 + ph))
                line(ctx, cx - 10 * sc, cy + 2 * sc, cx - 4 * sc * cl, cy - 6 * sc, 5 * sc, shade(skin, dim))
                line(ctx, cx + 10 * sc, cy + 2 * sc, cx + 4 * sc * cl, cy - 6 * sc, 5 * sc, shade(skin, dim))
            # head + hair / cap
            hr = 9 * sc
            fill_ellipse(ctx, cx, cy - 13 * sc, hr, hr * 1.08, shade(skin, dim))
            hs = rng.random()
            hc = shade(rng.choice(_HAIR), dim)
            if hs < 0.25:
                ctx.new_path(); ctx.arc(cx, cy - 15 * sc, hr * 1.02, math.pi, 2 * math.pi); col(ctx, shade(rng.choice(team + ('#111111',)), dim)); ctx.fill()
                rect(ctx, cx - (hr if rng.random() < 0.5 else 0), cy - 16 * sc, hr * 1.1, 3 * sc, shade('#111111', dim))   # cap brim
            elif hs < 0.5:
                ctx.new_path(); ctx.arc(cx, cy - 14 * sc, hr * 1.05, math.pi * 1.05, math.pi * 1.95); col(ctx, hc); ctx.fill()
            elif hs < 0.62:
                fill_ellipse(ctx, cx, cy - 18 * sc, hr * 1.35, hr * 1.0, hc)   # afro / puff
                fill_ellipse(ctx, cx, cy - 12 * sc, hr * 0.9, hr * 0.85, shade(skin, dim))
            elif hs < 0.75:
                fill_ellipse(ctx, cx, cy - 15 * sc, hr * 1.05, hr * 0.8, hc)    # long hair
                rect(ctx, cx - hr * 1.05, cy - 15 * sc, hr * 0.45, hr * 1.6, hc)
                rect(ctx, cx + hr * 0.6, cy - 15 * sc, hr * 0.45, hr * 1.6, hc)
                fill_ellipse(ctx, cx, cy - 12 * sc, hr * 0.78, hr * 0.85, shade(skin, dim))
            # faces only on the closer rows
            if sc > 0.75:
                fill_ellipse(ctx, cx - 3 * sc, cy - 13 * sc, 1.3 * sc, 1.5 * sc, '#111')
                fill_ellipse(ctx, cx + 3 * sc, cy - 13 * sc, 1.3 * sc, 1.5 * sc, '#111')
                ctx.new_path(); ctx.arc(cx, cy - 10 * sc, 3 * sc, 0.15 * math.pi, 0.85 * math.pi)
                ctx.set_line_width(1.2 * sc); col(ctx, '#3b1f1f'); ctx.stroke()
        # seat-back row in front of this row
        rect(ctx, 0, yy + 20 * sc, W, 10 * sc, shade(team[2], 0.55 + 0.3 * f), 0.95)
    # front rail with LED ad board
    fill_rrect(ctx, -10, y1 + 26, W + 20, 46, 4, '#0b0b0b')
    off = (t * 120) % 360
    for k in range(-1, 5):
        xx = k * 360 - off
        text(ctx, board[0] if k % 2 else board[1], xx + 180, y1 + 50, 26, team[0] if k % 2 else '#ffbe0b')
    rect(ctx, -10, y1 + 70, W + 20, 6, '#adb5bd')


# =============================================================== world globe with topography
_LAND = {
    'na': [(-166, 68), (-156, 71), (-140, 70), (-125, 72), (-110, 73), (-95, 72), (-82, 73), (-75, 68), (-64, 60), (-58, 53), (-66, 45), (-70, 42), (-76, 38), (-80, 32), (-81, 26), (-84, 30), (-90, 29), (-97, 27), (-97, 22), (-92, 18), (-87, 21), (-88, 15), (-83, 9), (-78, 8), (-80, 9), (-86, 12), (-92, 15), (-100, 17), (-106, 23), (-110, 24), (-112, 30), (-115, 30), (-117, 33), (-122, 37), (-124, 42), (-124, 48), (-130, 54), (-138, 59), (-150, 60), (-158, 57), (-165, 60)],
    'gl': [(-55, 60), (-44, 60), (-30, 68), (-20, 75), (-20, 82), (-40, 84), (-60, 82), (-70, 77), (-58, 70)],
    'sa': [(-80, 8), (-72, 12), (-62, 10), (-52, 5), (-44, -2), (-35, -6), (-38, -14), (-41, -22), (-48, -26), (-53, -34), (-58, -38), (-65, -41), (-66, -48), (-69, -52), (-74, -53), (-73, -44), (-72, -30), (-71, -18), (-76, -14), (-81, -6), (-80, 0), (-77, 4)],
    'eu': [(-10, 36), (-9, 43), (-2, 44), (-5, 48), (2, 51), (5, 53), (8, 55), (10, 57), (5, 61), (10, 63), (15, 68), (25, 71), (30, 70), (40, 68), (42, 66), (30, 60), (28, 56), (22, 55), (20, 54), (14, 54), (18, 50), (28, 46), (30, 45), (28, 41), (24, 38), (22, 40), (19, 42), (16, 38), (13, 42), (12, 44), (8, 44), (3, 43), (0, 39), (-6, 36)],
    'af': [(-17, 21), (-16, 15), (-12, 8), (-8, 5), (-3, 5), (5, 4), (9, 4), (10, 0), (13, -6), (12, -12), (13, -18), (15, -24), (18, -33), (20, -35), (26, -34), (32, -29), (35, -24), (36, -18), (40, -15), (40, -8), (39, -4), (43, 2), (51, 11), (44, 11), (39, 17), (33, 28), (32, 31), (25, 32), (20, 31), (11, 33), (10, 37), (3, 37), (-6, 36), (-10, 30), (-13, 27)],
    'as': [(28, 41), (36, 36), (35, 32), (39, 22), (43, 13), (52, 16), (57, 22), (60, 25), (67, 25), (72, 20), (77, 8), (80, 13), (80, 16), (87, 22), (91, 22), (94, 17), (98, 9), (100, 3), (103, 1), (104, 10), (109, 12), (108, 21), (112, 22), (118, 25), (122, 31), (121, 37), (126, 38), (129, 42), (135, 44), (141, 52), (140, 60), (150, 59), (163, 61), (170, 66), (180, 68), (180, 71), (160, 71), (140, 73), (120, 73), (110, 77), (100, 78), (85, 75), (70, 73), (60, 70), (50, 68), (42, 66), (40, 68), (30, 70), (30, 60), (42, 55), (48, 48), (52, 42), (50, 37), (42, 42), (36, 42)],
    'au': [(114, -22), (114, -34), (118, -35), (124, -33), (131, -31), (137, -35), (140, -38), (146, -39), (150, -37), (153, -31), (153, -25), (146, -19), (142, -11), (141, -17), (136, -12), (130, -12), (126, -14), (122, -18)],
    'uk': [(-5, 50), (1, 51), (2, 53), (-1, 55), (-2, 57), (-5, 58), (-6, 56), (-3, 54), (-5, 52)],
    'jp': [(130, 31), (135, 34), (140, 36), (142, 40), (141, 45), (139, 41), (136, 36), (131, 34)],
    'bo': [(109, 2), (117, 7), (119, 1), (116, -4), (110, -3)],
    'su': [(95, 5), (98, 4), (106, -6), (102, -4)],
    'mg': [(44, -25), (47, -25), (50, -15), (49, -12), (44, -17)],
    'nz': [(172, -34), (178, -38), (174, -41), (167, -46), (170, -45)],
    'is': [(-24, 64), (-14, 64), (-14, 66), (-22, 66)],
}
_DESERT = [(-2, 24, 14, 7), (18, 22, 10, 6), (46, 23, 8, 6), (130, -25, 12, 7), (105, 43, 10, 4), (-113, 36, 5, 4), (-70, -24, 3, 6), (20, -24, 5, 5)]   # lon, lat, rlon, rlat
_FOREST = [(-62, -5, 14, 9), (22, 0, 9, 6), (100, 62, 35, 7), (-100, 55, 25, 7), (110, 2, 8, 6), (15, 58, 10, 5)]
_MOUNTAINS = [
    [(-150, 62), (-135, 58), (-125, 52), (-117, 46), (-111, 40), (-107, 33)],          # Rockies
    [(-78, 6), (-77, -2), (-75, -12), (-70, -20), (-69, -32), (-71, -42), (-72, -50)],    # Andes
    [(70, 37), (77, 34), (83, 30), (88, 28), (95, 28)],                                  # Himalaya
    [(78, 38), (88, 35), (98, 33)],                                                      # Kunlun / Tibet edge
    [(5, 45), (10, 46.5), (15, 47)],                                                     # Alps
    [(60, 50), (60, 58), (62, 66)],                                                      # Urals
    [(-8, 31), (0, 33), (8, 35)],                                                        # Atlas
    [(36, -6), (38, 2), (39, 9), (40, 13)],                                              # East African highlands
    [(146, -18), (148, -26), (150, -34), (147, -37)],                                    # Great Dividing Range
    [(44, 40), (48, 38), (56, 36)],                                                      # Caucasus / Zagros
    [(-82, 35), (-78, 39), (-74, 42)],                                                   # Appalachians
]
_ICE = [(-40, 75, 18, 8), (0, 88, 180, 5)]


def _sph(lon, lat, lon0, tilt):
    la, lo = math.radians(lat), math.radians(lon - lon0)
    x = math.cos(la) * math.sin(lo)
    y = math.sin(la)
    z = math.cos(la) * math.cos(lo)
    ct, st = math.cos(tilt), math.sin(tilt)
    y2 = y * ct - z * st
    z2 = y * st + z * ct
    return x, y2, z2


def _proj(cx, cy, r, lon, lat, lon0, tilt):
    x, y, z = _sph(lon, lat, lon0, tilt)
    if z < 0:                       # behind the globe: pin to the limb
        n = max(1e-6, math.hypot(x, y))
        x, y = x / n, y / n
    return cx + x * r, cy - y * r, z


def _dense(poly_, step=4):
    out = []
    for i in range(len(poly_)):
        a, b = poly_[i], poly_[(i + 1) % len(poly_)]
        n = max(1, int(max(abs(b[0] - a[0]), abs(b[1] - a[1])) / step))
        for k in range(n):
            out.append((a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n))
    return out


_DENSE = {k: _dense(v) for k, v in _LAND.items()}


def _land_path(ctx, cx, cy, r, lon0, tilt):
    for pts in _DENSE.values():
        pr = [_proj(cx, cy, r, lo, la, lon0, tilt) for lo, la in pts]
        if all(p[2] < 0 for p in pr):
            continue
        ctx.move_to(pr[0][0], pr[0][1])
        for p in pr[1:]:
            ctx.line_to(p[0], p[1])
        ctx.close_path()


def _blob_geo(ctx, cx, cy, r, lon, lat, rlo, rla, lon0, tilt, c, a):
    pts = [(lon + rlo * math.cos(k * math.pi / 8), lat + rla * math.sin(k * math.pi / 8)) for k in range(16)]
    pr = [_proj(cx, cy, r, lo, la, lon0, tilt) for lo, la in pts]
    if all(p[2] < 0 for p in pr):
        return
    poly(ctx, [(p[0], p[1]) for p in pr], c, a)


def globe_map(ctx, x, y, r, t, spin=14.0, lon_start=-80.0, stand=True):
    """Desk globe with a real world map and topography: ocean depth shading and continental shelves,
    green lowlands, dark forests, tan deserts, brown mountain ranges with snowy ridges, ice caps,
    graticule, spinning slowly on a tilted axis, with metal meridian arc and wooden stand."""
    lon0 = lon_start + t * spin
    tilt = math.radians(22)
    if stand:
        fill_rrect(ctx, x - r * 0.6, y + r * 1.28, r * 1.2, r * 0.18, 8, '#4e342e')
        fill_rrect(ctx, x - r * 0.6, y + r * 1.28, r * 1.2, r * 0.05, 8, '#8d6e63')
        poly(ctx, [(x - r * 0.08, y + r * 1.29), (x + r * 0.08, y + r * 1.29), (x + r * 0.05, y + r * 1.02), (x - r * 0.05, y + r * 1.02)], '#9e9e9e')
        ctx.new_path(); ctx.arc(x, y, r * 1.1, math.radians(110), math.radians(340))
        ctx.set_line_width(r * 0.07 + 4); col(ctx, OUTLINE); ctx.stroke_preserve()
        ctx.set_line_width(r * 0.07); col(ctx, '#c0c4c8'); ctx.stroke()
    ctx.save()
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.clip()
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.35, r * 0.05, x, y, r)
    g.add_color_stop_rgb(0, 0.30, 0.62, 0.92); g.add_color_stop_rgb(0.7, 0.08, 0.32, 0.62); g.add_color_stop_rgb(1, 0.03, 0.14, 0.34)
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    # continental shelf (shallow water)
    ctx.new_path(); _land_path(ctx, x, y, r, lon0, tilt)
    ctx.set_line_width(max(3, r * 0.06)); col(ctx, '#7fd1f0', 0.45); ctx.set_line_join(cairo.LINE_JOIN_ROUND); ctx.stroke()
    # land
    ctx.new_path(); _land_path(ctx, x, y, r, lon0, tilt)
    col(ctx, '#74b65a'); ctx.fill_preserve()
    ctx.save(); ctx.clip()
    for b in _FOREST:
        _blob_geo(ctx, x, y, r, b[0], b[1], b[2], b[3], lon0, tilt, '#3f7d3a', 0.85)
    for b in _DESERT:
        _blob_geo(ctx, x, y, r, b[0], b[1], b[2], b[3], lon0, tilt, '#d9b26f', 0.92)
    for rng_ in _MOUNTAINS:
        pr = [_proj(x, y, r, lo, la, lon0, tilt) for lo, la in _dense(rng_ + rng_[::-1][1:-1], 2)[:len(_dense(rng_ + rng_[::-1][1:-1], 2)) // 2 + 1]]
        vis = [p for p in pr if p[2] > 0.05]
        if len(vis) < 2:
            continue
        for w_, c_, a_ in ((r * 0.10, '#a3845c', 0.55), (r * 0.065, '#8d6e4a', 0.95), (r * 0.035, '#6b4f35', 0.95), (r * 0.012, '#f8f9fa', 0.7)):
            ctx.new_path(); ctx.move_to(vis[0][0], vis[0][1])
            for p in vis[1:]:
                ctx.line_to(p[0], p[1])
            ctx.set_line_width(w_); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND); col(ctx, c_, a_); ctx.stroke()
    ctx.restore()
    for b in _ICE:
        _blob_geo(ctx, x, y, r, b[0], b[1], b[2], b[3], lon0, tilt, '#f1f5f9', 0.95)
    ctx.new_path(); _land_path(ctx, x, y, r, lon0, tilt)
    ctx.set_line_width(1.6); col(ctx, '#1f3b1a', 0.7); ctx.stroke()
    # graticule
    for la in range(-60, 61, 30):
        pr = [_proj(x, y, r, lo, la, lon0, tilt) for lo in range(-180, 181, 6)]
        ctx.new_path(); first = True
        for p in pr:
            if p[2] < 0:
                first = True; continue
            (ctx.move_to if first else ctx.line_to)(p[0], p[1]); first = False
        ctx.set_line_width(1.0); col(ctx, '#ffffff', 0.22); ctx.stroke()
    for lo in range(-180, 180, 30):
        pr = [_proj(x, y, r, lo, la, lon0, tilt) for la in range(-90, 91, 6)]
        ctx.new_path(); first = True
        for p in pr:
            if p[2] < 0:
                first = True; continue
            (ctx.move_to if first else ctx.line_to)(p[0], p[1]); first = False
        ctx.set_line_width(1.0); col(ctx, '#ffffff', 0.18); ctx.stroke()
    # sphere shading: terminator on the right, highlight upper left
    sh = cairo.RadialGradient(x - r * 0.4, y - r * 0.4, r * 0.2, x, y, r * 1.05)
    sh.add_color_stop_rgba(0, 1, 1, 1, 0.18); sh.add_color_stop_rgba(0.55, 0, 0, 0, 0.0); sh.add_color_stop_rgba(1, 0, 0, 0.1, 0.55)
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source(sh); ctx.fill()
    ctx.restore()
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_line_width(max(2.5, r * 0.025)); col(ctx, OUTLINE); ctx.stroke()
    fill_ellipse(ctx, x - r * 0.42, y - r * 0.48, r * 0.2, r * 0.1, '#ffffff', 0.3)

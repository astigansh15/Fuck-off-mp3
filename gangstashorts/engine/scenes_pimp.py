"""Scenes for: The rise and fall of Pimp My Ride (long-form A, ~2:19)."""
from batch2_common import *
import cairo
import random
import math
from scenes_nwa import label, stamp, night_city
from scenes_eminem import chip

PREFIX = 'gangstashorts_pimp_my_ride'
LOOP_BORDER = 'flush'
STYLE_25D = True
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffcc00', red='#e63946', black='#0b0b0b')
RED = '#e63946'
GOLD = '#ffcc00'
LY = 470

# approximate looks only, no real likeness, no logos
X2 = Person('#6b3e26', 'bald', '#0d0907', facial='goatee', build=1.3)
OWNER = Person('#f1c27d', 'curly', '#5a3825', build=0.95)
CREW = Person('#c68642', 'short', '#1a1a1a', facial='beard', build=1.1)
MECH = Person('#8d5524', 'short', '#0d0907', build=1.15)

O_X2 = O_(shirt='#111111', pants='#1f2a44', shoes='#fff', tag='XZIBIT', fit='baggy', chain='gold', hat=('cap', '#111'))
O_OWNER = O_(shirt='#2a9d8f', pants='#6c757d', shoes='#fff', tag='CAR OWNER', fit='baggy')
O_CREW = O_(shirt='#495057', pants='#111', shoes='#111', tag='CAMERA CREW', hat=('cap', '#e63946'))
O_MECH = O_(shirt='#1d3557', jacket='#1d3557', pants='#1d3557', shoes='#111', tag='CUSTOM SHOP', sleeves='long')


# ------------------------------------------------------------------ helpers
def big_text(ctx, s, x, y, size, tg, appear, c=None):
    if tg < appear:
        return
    p = ease_out_back(clamp((tg - appear) / 0.35))
    ctx.save(); ctx.identity_matrix(); ctx.translate(x, y); ctx.scale(p, p)
    text(ctx, s, 0, 0, size, c or GOLD, outline='#000', ow=10, shadow=True)
    ctx.restore()


def _blotch(ctx, x, y, r, c, a=1.0, seed=0):
    rng = random.Random(seed)
    pts = []
    for k in range(9):
        ang = k * 2 * math.pi / 9
        rr = r * rng.uniform(0.6, 1.15)
        pts.append((x + math.cos(ang) * rr, y + math.sin(ang) * rr * 0.65))
    poly(ctx, pts, c, a)


def rusty_car(ctx, x, y, L, t):
    """Beat-up sedan: rust patches with dark edges, primer-grey door, dents, cracked windshield,
    missing hubcap, bumper hanging on duct tape, puffs of exhaust smoke."""
    draw_car(ctx, x, y, L, '#8d6e63', 1, t, kind='sedan')
    # mismatched primer door
    poly(ctx, [(x - 0.02 * L, y - 0.222 * L), (x + 0.2 * L, y - 0.222 * L), (x + 0.2 * L, y - 0.08 * L), (x - 0.02 * L, y - 0.08 * L)], '#9aa0a6', 0.92)
    line(ctx, x + 0.17 * L, y - 0.18 * L, x + 0.19 * L, y - 0.18 * L, max(2, L * 0.008), '#495057')
    # rust patches
    for k, (dx, dy, rr) in enumerate(((-0.38, -0.12, 0.05), (-0.22, -0.17, 0.035), (0.3, -0.13, 0.045), (0.42, -0.17, 0.03), (-0.05, -0.3, 0.03))):
        _blotch(ctx, x + dx * L, y + dy * L, rr * L * 1.15, '#4e342e', 0.9, seed=k)
        _blotch(ctx, x + dx * L, y + dy * L, rr * L * 0.8, '#a0522d', 0.95, seed=k + 10)
        for j in range(3):
            fill_ellipse(ctx, x + (dx + 0.01 * (j - 1)) * L, y + (dy + 0.02) * L + j * 3, 2.5, 2.5, '#6d4c41', 0.8)
    # dents
    for dx in (-0.3, 0.1):
        ctx.new_path(); ctx.arc(x + dx * L, y - 0.15 * L, 0.03 * L, 0.2 * math.pi, 0.8 * math.pi)
        ctx.set_line_width(max(2, L * 0.006)); col(ctx, '#3e2723', 0.7); ctx.stroke()
    # cracked windshield
    cx_, cy_ = x + 0.2 * L, y - 0.3 * L
    for a in (-2.6, -1.9, -1.0, 0.3, 2.2):
        line(ctx, cx_, cy_, cx_ + math.cos(a) * 0.06 * L, cy_ + math.sin(a) * 0.05 * L, max(1.5, L * 0.004), '#ffffff', 0.85)
    # missing hubcap on the rear wheel
    r = L * 0.075
    fill_ellipse(ctx, x - 0.32 * L, y - r * 0.95, r * 0.6, r * 0.6, '#3a3a3a')
    for k in range(5):
        a_ = k * 2 * math.pi / 5
        fill_ellipse(ctx, x - 0.32 * L + math.cos(a_) * r * 0.35, y - r * 0.95 + math.sin(a_) * r * 0.35, r * 0.07, r * 0.07, '#8d8d8d')
    # bumper hanging, held by duct tape
    ang = 0.18 + 0.03 * math.sin(t * 3)
    ctx.save(); ctx.translate(x + 0.47 * L, y - 0.09 * L); ctx.rotate(ang)
    fill_rrect(ctx, -0.02 * L, -0.015 * L, 0.1 * L, 0.035 * L, 4, '#adb5bd')
    line(ctx, 0.0, -0.02 * L, 0.04 * L, 0.025 * L, max(3, L * 0.012), '#c0c0c0')
    line(ctx, 0.04 * L, -0.02 * L, 0.0, 0.025 * L, max(3, L * 0.012), '#c0c0c0')
    ctx.restore()
    # exhaust smoke
    for k in range(4):
        ph = (t * 0.7 + k * 0.25) % 1.0
        fill_ellipse(ctx, x - 0.52 * L - ph * 0.25 * L, y - 0.06 * L - ph * 0.12 * L, (0.02 + ph * 0.05) * L, (0.018 + ph * 0.04) * L, '#6c757d', 0.5 * (1 - ph))


def shiny_car(ctx, x, y, L, t):
    """Pimped ride: candy paint with a moving gloss streak, flame decals, pinstripe, chrome spinner rims,
    neon underglow and sparkles."""
    radial_glow(ctx, x, y - 0.02 * L, 0.55 * L, '#f15bb5', 0.35)            # underglow
    fill_ellipse(ctx, x, y - 0.01 * L, 0.46 * L, 0.03 * L, '#f15bb5', 0.55)
    draw_car(ctx, x, y, L, '#7b2cbf', 1, t, kind='cadillac')
    # flame decal from the front wheel arch
    for k, (c_, sc) in enumerate((('#ff6d00', 1.0), ('#ffbe0b', 0.65))):
        ctx.new_path()
        ctx.move_to(x + 0.48 * L, y - 0.16 * L)
        for j in range(5):
            tip = x + (0.3 - j * 0.12 * sc) * L
            ctx.line_to(tip, y - (0.19 - 0.012 * (j % 2)) * L)
            ctx.line_to(tip + 0.05 * L * sc, y - 0.155 * L)
        ctx.line_to(x - 0.2 * L * sc, y - 0.145 * L)
        for j in range(4, -1, -1):
            tip = x + (0.3 - j * 0.12 * sc) * L
            ctx.line_to(tip + 0.03 * L, y - 0.135 * L)
            ctx.line_to(tip, y - (0.11 + 0.01 * (j % 2)) * L)
        ctx.line_to(x + 0.48 * L, y - 0.12 * L)
        ctx.close_path(); col(ctx, c_, 0.95); ctx.fill()
    line(ctx, x - 0.48 * L, y - 0.2 * L, x + 0.46 * L, y - 0.2 * L, max(1.5, L * 0.004), '#ffd6ff', 0.9)   # pinstripe
    # gloss streak
    gx = x - 0.5 * L + ((t * 0.4) % 1.0) * L
    poly(ctx, [(gx, y - 0.35 * L), (gx + 0.05 * L, y - 0.35 * L), (gx - 0.04 * L, y - 0.07 * L), (gx - 0.09 * L, y - 0.07 * L)], '#ffffff', 0.18)
    # chrome spinner rims
    r = L * 0.075
    for wx in (-0.32, 0.32):
        cx_, cy_ = x + wx * L, y - r * 0.95
        g = cairo.RadialGradient(cx_ - r * 0.3, cy_ - r * 0.3, r * 0.1, cx_, cy_, r * 0.85)
        g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(0.6, 0.75, 0.78, 0.82); g.add_color_stop_rgb(1, 0.4, 0.42, 0.46)
        ctx.new_path(); ctx.arc(cx_, cy_, r * 0.82, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
        ang = t * 3.0
        for k in range(6):
            a_ = ang + k * math.pi / 3
            ctx.new_path(); ctx.move_to(cx_, cy_)
            ctx.arc(cx_, cy_, r * 0.72, a_, a_ + 0.28); ctx.close_path(); col(ctx, '#e9ecef'); ctx.fill()
            line(ctx, cx_, cy_, cx_ + math.cos(a_) * r * 0.72, cy_ + math.sin(a_) * r * 0.72, max(1.2, r * 0.05), '#6c757d')
        fill_ellipse(ctx, cx_, cy_, r * 0.16, r * 0.16, '#7b2cbf')
        ctx.new_path(); ctx.arc(cx_, cy_, r * 0.82, 0, 2 * math.pi); ctx.set_line_width(max(1.5, r * 0.06)); col(ctx, '#495057'); ctx.stroke()
    for k in range(5):
        sparkle(ctx, x - L * 0.3 + k * L * 0.15, y - L * 0.25 + 8 * math.sin(t * 4 + k), 12, '#fff', 0.9)


def house(ctx, x, y, s=1.0):
    fill_rrect(ctx, x - 200 * s, y - 300 * s, 400 * s, 300 * s, 6, '#f4a261')
    poly(ctx, [(x - 230 * s, y - 300 * s), (x, y - 450 * s), (x + 230 * s, y - 300 * s)], '#6d4c41')
    fill_rrect(ctx, x - 45 * s, y - 170 * s, 90 * s, 170 * s, 4, '#6d4c41')
    fill_ellipse(ctx, x + 25 * s, y - 85 * s, 6 * s, 6 * s, GOLD)


def garage(ctx, t):
    vgrad(ctx, 0, 0, W, H, [(0, '#495057'), (1, '#212529')])
    for k in range(5):
        rect(ctx, 150 + k * 170, 480, 130, 18, '#adb5bd')
    for k in range(3):
        fill_rrect(ctx, 180 + k * 250, 560, 200, 260, 6, '#343a40')
        for r in range(6):
            fill_rrect(ctx, 195 + k * 250, 580 + r * 40, 170, 24, 3, ['#e63946', '#ffbe0b', '#3a86ff'][(r + k) % 3], 0.8)
    rect(ctx, 0, 1150, W, H - 1150, '#6c757d')
    for k in range(10):
        if (int(t * 8) + k) % 6 == 0:
            star(ctx, 300 + k * 50, 1080, 12, 4, 6, t, '#ffbe0b', 0.9)   # welding sparks


def tv_box(ctx, x, y, w, h, t, inner='#1d3557'):
    """Flat-screen TV: bezel, screen with glare and scanlines, power LED, stand."""
    # stand
    poly(ctx, [(x + w * 0.42, y + h + 14), (x + w * 0.58, y + h + 14), (x + w * 0.62, y + h + 70), (x + w * 0.38, y + h + 70)], '#2b2b2b')
    fill_rrect(ctx, x + w * 0.25, y + h + 66, w * 0.5, 16, 6, '#1a1a1a')
    fill_rrect(ctx, x - 18, y - 18, w + 36, h + 36, 14, OUTLINE)
    fill_rrect(ctx, x - 14, y - 14, w + 28, h + 28, 12, '#2b2d31')
    rect(ctx, x - 14, y + h + 2, w + 28, 12, '#1c1d20')
    fill_ellipse(ctx, x + w - 10, y + h + 8, 4, 4, '#06d6a0')
    g = cairo.LinearGradient(0, y, 0, y + h)
    r0, g0, b0 = [int(inner.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    g.add_color_stop_rgb(0, min(1, r0 * 1.3), min(1, g0 * 1.3), min(1, b0 * 1.3)); g.add_color_stop_rgb(1, r0 * 0.6, g0 * 0.6, b0 * 0.6)
    ctx.new_path(); ctx.rectangle(x, y, w, h); ctx.set_source(g); ctx.fill()
    for k in range(int(h // 6)):
        rect(ctx, x, y + k * 6, w, 1, '#000', 0.12)
    for k in range(4):
        rect(ctx, x, y + ((t * 60 + k * h / 4) % h), w, 3, '#fff', 0.06)
    poly(ctx, [(x + w * 0.62, y), (x + w * 0.8, y), (x + w * 0.5, y + h), (x + w * 0.32, y + h)], '#ffffff', 0.07)


def fish_tank(ctx, x, y, s, t):
    """Aquarium: black frame and lid, water gradient, gravel, swaying plants, castle, rising bubbles, detailed fish."""
    w, h = 240 * s, 160 * s
    x0, y0 = x - w / 2, y - h / 2
    fill_rrect(ctx, x0 - 10 * s, y0 - 22 * s, w + 20 * s, h + 34 * s, 8 * s, OUTLINE)
    g = cairo.LinearGradient(0, y0, 0, y0 + h)
    g.add_color_stop_rgb(0, 0.55, 0.88, 0.97); g.add_color_stop_rgb(1, 0.10, 0.45, 0.70)
    ctx.new_path(); ctx.rectangle(x0, y0, w, h); ctx.set_source(g); ctx.fill()
    ctx.save(); ctx.rectangle(x0, y0, w, h); ctx.clip()
    rng = random.Random(4)
    for k in range(40):  # gravel
        fill_ellipse(ctx, x0 + rng.random() * w, y0 + h - rng.random() * 18 * s, 6 * s, 4 * s, rng.choice(['#e9c46a', '#f4a261', '#adb5bd', '#e76f51']))
    for k in range(4):   # plants
        px = x0 + (0.12 + k * 0.25) * w
        for j in range(3):
            ctx.new_path(); ctx.move_to(px + j * 8 * s, y0 + h)
            sw = 10 * s * math.sin(t * 2 + k + j)
            ctx.curve_to(px + j * 8 * s + sw, y0 + h - 40 * s, px + j * 8 * s - sw, y0 + h - 70 * s, px + j * 8 * s + sw, y0 + h - (80 + 15 * j) * s)
            ctx.set_line_width(6 * s); col(ctx, ['#2d6a4f', '#40916c', '#52b788'][j]); ctx.stroke()
    # castle
    cx_ = x0 + w * 0.72
    rect(ctx, cx_ - 22 * s, y0 + h - 60 * s, 44 * s, 50 * s, '#8d99ae')
    for k in range(3):
        rect(ctx, cx_ - 22 * s + k * 17 * s, y0 + h - 70 * s, 10 * s, 10 * s, '#8d99ae')
    fill_rrect(ctx, cx_ - 7 * s, y0 + h - 34 * s, 14 * s, 24 * s, 6 * s, '#2b2d42')
    # fish
    for k, (c_, st) in enumerate((('#f77f00', '#ffffff'), ('#ffd60a', '#3a86ff'), ('#e63946', '#ffffff'))):
        d = 1 if k % 2 == 0 else -1
        fx = x0 + ((t * (35 + k * 10) + k * 70) % (w + 60)) - 30 if d > 0 else x0 + w - ((t * (35 + k * 10) + k * 70) % (w + 60)) + 30
        fy = y0 + h * (0.25 + 0.2 * k) + 5 * s * math.sin(t * 3 + k)
        poly(ctx, [(fx - d * 18 * s, fy), (fx - d * 32 * s, fy - 11 * s * (1 + 0.2 * math.sin(t * 9))), (fx - d * 32 * s, fy + 11 * s)], c_)
        fill_ellipse(ctx, fx, fy, 20 * s, 11 * s, c_)
        rect(ctx, fx - 3 * s, fy - 10 * s, 5 * s, 20 * s, st, 0.8)
        poly(ctx, [(fx - 4 * s, fy - 10 * s), (fx + 6 * s, fy - 17 * s), (fx + 8 * s, fy - 9 * s)], c_)
        fill_ellipse(ctx, fx + d * 11 * s, fy - 3 * s, 3.5 * s, 3.5 * s, '#ffffff')
        fill_ellipse(ctx, fx + d * 12 * s, fy - 3 * s, 1.8 * s, 1.8 * s, '#111')
    for k in range(8):   # bubbles
        ph = (t * 0.5 + k * 0.13) % 1.0
        bx = x0 + w * (0.2 + 0.08 * (k % 3)) + 4 * s * math.sin(t * 4 + k)
        ctx.new_path(); ctx.arc(bx, y0 + h - ph * h, (2 + k % 3) * s, 0, 2 * math.pi)
        ctx.set_line_width(1.5 * s); col(ctx, '#ffffff', 0.8); ctx.stroke()
    poly(ctx, [(x0 + w * 0.05, y0), (x0 + w * 0.12, y0), (x0 + w * 0.02, y0 + h), (x0 - w * 0.05, y0 + h)], '#ffffff', 0.15)
    ctx.restore()
    rect(ctx, x0 - 10 * s, y0 - 22 * s, w + 20 * s, 14 * s, '#1a1a1a')   # lid


def fountain(ctx, x, y, s, t):
    """Three-tier chocolate fountain: silver base, column with a crown top, chocolate sheets
    pouring over each tier, and strawberries on skewers."""
    fill_ellipse(ctx, x, y + 10 * s, 110 * s, 18 * s, OUTLINE)
    fill_ellipse(ctx, x, y + 6 * s, 104 * s, 15 * s, '#ced4da')
    fill_ellipse(ctx, x, y + 2 * s, 92 * s, 11 * s, '#5c3317')          # chocolate pool
    rect(ctx, x - 9 * s, y - 175 * s, 18 * s, 175 * s, '#adb5bd')
    rect(ctx, x - 3 * s, y - 175 * s, 4 * s, 175 * s, '#ffffff', 0.4)
    for k, (yy, rr) in enumerate(((y - 40 * s, 78), (y - 95 * s, 56), (y - 145 * s, 34))):
        rr *= s
        # chocolate curtain falling from this tier
        ctx.new_path()
        ctx.move_to(x - rr, yy)
        n = 10
        nxt = y + 2 * s if k == 0 else (y - 40 * s if k == 1 else y - 95 * s)
        drop = nxt - yy - 6 * s
        for j in range(n + 1):
            xx = x - rr + j * 2 * rr / n
            ctx.line_to(xx, yy + drop * (0.92 + 0.08 * math.sin(t * 6 + j * 1.3 + k)))
        ctx.line_to(x + rr, yy)
        ctx.close_path(); col(ctx, '#6f4518', 0.92); ctx.fill()
        for j in range(4):
            xx = x - rr * 0.7 + j * rr * 0.45
            line(ctx, xx, yy + 4 * s, xx + 2 * s * math.sin(t * 5 + j), yy + drop * 0.85, 2 * s, '#8b5a2b', 0.8)
        fill_ellipse(ctx, x, yy + 3 * s, rr + 3 * s, 9 * s, OUTLINE)
        fill_ellipse(ctx, x, yy, rr, 8 * s, '#dee2e6')
        fill_ellipse(ctx, x, yy - 2 * s, rr * 0.85, 5 * s, '#5c3317')
    # crown top bubbling
    fill_ellipse(ctx, x, y - 178 * s, 16 * s, 10 * s, '#5c3317')
    fill_ellipse(ctx, x, y - 184 * s + 2 * s * math.sin(t * 7), 9 * s, 7 * s, '#7f4f24')
    # strawberries on skewers
    for k, a in enumerate((-1, 1)):
        bx, by = x + a * 125 * s, y - 70 * s
        line(ctx, bx, by + 60 * s, bx - a * 20 * s, by - 10 * s, 2.5 * s, '#d4a373')
        sx, sy = bx - a * 20 * s, by - 18 * s
        poly(ctx, [(sx - 12 * s, sy - 6 * s), (sx + 12 * s, sy - 6 * s), (sx, sy + 20 * s)], '#e63946')
        fill_ellipse(ctx, sx, sy - 6 * s, 12 * s, 7 * s, '#e63946')
        poly(ctx, [(sx - 9 * s, sy - 9 * s), (sx, sy - 16 * s), (sx + 9 * s, sy - 9 * s)], '#2d6a4f')
        for j in range(5):
            fill_ellipse(ctx, sx - 6 * s + (j % 3) * 6 * s, sy - 2 * s + (j // 3) * 7 * s, 1.2 * s, 1.6 * s, '#ffd60a')
        poly(ctx, [(sx - 10 * s, sy + 2 * s), (sx + 10 * s, sy + 2 * s), (sx + 4 * s, sy + 14 * s), (sx - 4 * s, sy + 14 * s)], '#5c3317', 0.9)


def globe(ctx, x, y, r, t):
    """Desk globe: ocean shading, drifting continents, meridians, metal arc and stand."""
    fill_rrect(ctx, x - r * 0.55, y + r * 1.25, r * 1.1, r * 0.16, 6, '#6d4c41')
    rect(ctx, x - r * 0.06, y + r * 1.0, r * 0.12, r * 0.28, '#adb5bd')
    ctx.new_path(); ctx.arc(x, y, r * 1.12, math.pi * 0.55, math.pi * 1.95); ctx.set_line_width(r * 0.07); col(ctx, '#adb5bd'); ctx.stroke()
    ctx.save(); ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.clip()
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r)
    g.add_color_stop_rgb(0, 0.35, 0.65, 1.0); g.add_color_stop_rgb(1, 0.05, 0.2, 0.55)
    ctx.paint() if False else None
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_source(g); ctx.fill()
    off = (t * 30) % (2 * r)
    for base in (0, 2 * r):
        for (dx, dy, rx, ry, seed) in ((-0.5, -0.35, 0.35, 0.25, 1), (-0.3, 0.3, 0.2, 0.35, 2), (0.35, -0.3, 0.4, 0.22, 3), (0.5, 0.2, 0.18, 0.3, 4), (0.75, 0.6, 0.18, 0.1, 5)):
            _blotch(ctx, x + dx * r + off - base, y + dy * r, (rx + ry) * r * 0.6, '#52b788', 0.95, seed=seed)
    for k in range(-2, 3):
        ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.scale(max(0.05, abs(math.cos(k * 0.55 + t * 0.3))), 1)
        ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.restore(); ctx.set_line_width(1.2); col(ctx, '#ffffff', 0.25); ctx.stroke()
    for k in (-0.5, 0, 0.5):
        rect(ctx, x - r, y + k * r, 2 * r, 1.5, '#ffffff', 0.25)
    ctx.restore()
    ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_line_width(4); col(ctx, OUTLINE); ctx.stroke()
    fill_ellipse(ctx, x - r * 0.4, y - r * 0.45, r * 0.22, r * 0.12, '#ffffff', 0.35)


# ------------------------------------------------------------------ scenes
def s_hook(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#caf0f8'), (1, '#90e0ef')])
    house(ctx, 700, 1150, 0.9)
    rect(ctx, 0, 1150, W, H - 1150, '#6c757d')
    rusty_car(ctx, 330, 1250, 420, t)
    birds(ctx, t, n=3, y0=520, seed=7, c='#495057')
    if tg > 6.2:
        draw_person(ctx, X2, O_X2, 640, 1620, 470, 'r', t, 'point' if tg > 8 else 'walk', 'happy', talk=True, phase=0.2)
        draw_person(ctx, CREW, O_CREW, 880, 1620, 420, 'l', t, 'stand', 'happy', phase=0.6)
        fill_rrect(ctx, 790, 1340, 90, 60, 8, '#111')
    if tg < 6.2:
        label(ctx, 'THE WORST CAR IN TOWN', 'RUST · BROKEN DOOR · TAPED BUMPER', tg, 0.2, y=620)
    elif tg < 10.0:
        label(ctx, 'THEN A RAPPER KNOCKS', 'WITH A CAMERA CREW', tg, 6.3, y=620)
    elif tg < 15.0:
        label(ctx, 'THE BEST SHOW ON TV', 'FOR MILLIONS OF KIDS IN THE 2000s', tg, 10.1, y=620)
    elif tg < 19.6:
        stamp(ctx, 'A DIFFERENT STORY...', tg, 15.1, y=720, size=74, red=(-1,))
    else:
        stamp(ctx, 'PIMP MY RIDE', tg, 19.7, y=720, size=100, red=(-1,))


def s_show(ctx, t, tg):
    if tg < 35.8:
        vgrad(ctx, 0, 0, W, H, [(0, '#1b263b'), (1, '#0b0b0b')])
        rect(ctx, 0, 1150, W, H - 1150, '#3d2b1f')
        tv_box(ctx, 190, 560, 700, 440, t, inner='#7b2cbf')
        text(ctx, 'NEW SHOW', 540, 700, 70, GOLD, outline='#000', ow=6)
        rusty_car(ctx, 540, 900, 300, t)
        draw_person(ctx, X2, O_X2, 540, 1620, 470, 'front', t, 'idle_talk', 'happy', talk=True, phase=0.2)
        if tg < 27.5:
            label(ctx, 'MARCH 2004', 'MTV LAUNCHES A NEW SHOW', tg, 23.3, y=LY)
        elif tg < 31.2:
            label(ctx, 'THE HOST', 'WEST COAST RAPPER XZIBIT', tg, 27.6, y=LY)
        else:
            label(ctx, 'FIND THE WORST CAR IN TOWN', 'MAKE IT UNRECOGNIZABLE', tg, 31.3, y=LY)
    elif tg < 48.9:
        garage(ctx, t)
        shiny_car(ctx, 540, 1250, 460, t) if tg > 44.8 else rusty_car(ctx, 540, 1250, 460, t)
        draw_person(ctx, MECH, O_MECH, 220, 1620, 450, 'r', t, 'point', 'happy', phase=0.2)
        if tg < 40.3:
            label(ctx, 'TO A CUSTOM SHOP', None, tg, 35.9, y=LY)
        elif tg < 44.8:
            label(ctx, 'SEASONS 1-4', 'WEST COAST CUSTOMS, CALIFORNIA', tg, 40.4, y=LY)
        else:
            for k, (nm, ap) in enumerate((('CANDY PAINT', 44.8), ('GIANT RIMS', 45.9), ('TV SCREENS', 47.2))):
                chip(ctx, nm, 540, 450 + k * 70, tg, ap, bg=[GOLD, RED, '#fff'][k], fg='#111' if k != 1 else '#fff', size=32)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
        rect(ctx, 0, 1150, W, H - 1150, '#240046')
        shiny_car(ctx, 540, 1270, 440, t)
        if tg > 53.9:
            fish_tank(ctx, 320, 980, 1.0, t)
        if tg > 55.0:
            fountain(ctx, 760, 1040, 1.0, t)
        if tg < 53.9:
            stamp(ctx, 'THINGS NO CAR NEEDS', tg, 49.0, y=LY + 40, size=70, red=(-1,))
        elif tg < 59.3:
            label(ctx, 'A FISH TANK. A CHOCOLATE FOUNTAIN.', 'IN A CAR', tg, 54.0, y=LY)
        else:
            label(ctx, 'HOW MANY SEASONS?', 'GUESS BEFORE I SAY IT', tg, 59.4, y=LY)
            n = 3 - int(clamp(tg - 59.6, 0, 2.99))
            fill_ellipse(ctx, 870, 700, 60, 60, RED)
            text(ctx, str(n), 870, 700, 70, '#fff')


def s_seasons(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#000')])
    rect(ctx, 0, 1150, W, H - 1150, '#1b263b')
    if tg < 74.2:
        big_text(ctx, '6 SEASONS', 540, 700, 130, tg, 61.9)
        chip(ctx, '2004 - 2007', 540, 820, tg, 62.5, bg=RED, fg='#fff', size=36)
        globe(ctx, 540, 960, 110, t)
        draw_person(ctx, X2, O_X2, 540, 1620, 460, 'front', t, 'cheer_one' if tg > 66.9 else 'stand', 'happy', phase=0.2)
        if tg > 66.9 and tg < 70.5:
            label(ctx, 'XZIBIT', 'ONE OF THE MOST FAMOUS FACES ON MTV', tg, 67.0, y=LY)
        elif tg > 70.5:
            label(ctx, 'THE SHOW GOES WORLDWIDE', 'VERSIONS IN OTHER COUNTRIES', tg, 70.6, y=LY)
    else:
        garage(ctx, t)
        rusty_car(ctx, 540, 1250, 420, t) if tg > 79.5 else shiny_car(ctx, 540, 1250, 420, t)
        if tg < 79.5:
            label(ctx, 'SEASONS 5-6', 'GALPIN AUTO SPORTS', tg, 74.3, y=LY)
        elif tg < 82.5:
            stamp(ctx, '2007: THE END', tg, 79.6, y=LY + 40, size=84, red=(-1,))
        else:
            label(ctx, 'WHAT HAPPENED', 'TO ALL THOSE CARS?', tg, 82.6, y=LY)


def s_behind(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#212529'), (1, '#000')])
    rect(ctx, 0, 1150, W, H - 1150, '#343a40')
    if tg < 98.0:
        shiny_car(ctx, 680, 1260, 400, t)
        draw_person(ctx, CREW, O_CREW, 240, 1620, 440, 'r', t, 'point', 'serious', phase=0.2)
        draw_person(ctx, OWNER, O_OWNER, 620, 1620, 420, 'front', t, 'cheer' if int(t) % 2 else 'stand', 'shock', phase=0.4)
        fill_rrect(ctx, 330, 1330, 110, 70, 8, '#111')
        if tg < 87.1:
            stamp(ctx, 'WHAT FANS NEVER KNEW', tg, 84.8, y=LY + 40, size=70, red=(-1,))
        elif tg < 93.5:
            label(ctx, '2015', 'FORMER CONTESTANTS TALK TO REPORTERS', tg, 87.2, y=LY)
        else:
            label(ctx, 'ACCORDING TO THEM:', 'SOME REACTIONS FILMED AGAIN AND AGAIN', tg, 93.6, y=LY)
            chip(ctx, 'TAKE 3', 540, LY + 120, tg, 94.5, bg=RED, fg='#fff', size=34)
    elif tg < 108.3:
        vgrad(ctx, 0, 0, W, H, [(0, '#caf0f8'), (1, '#90e0ef')])
        house(ctx, 540, 1150, 1.0)
        rect(ctx, 0, 1150, W, H - 1150, '#6c757d')
        draw_person(ctx, X2, O_X2, 300, 1620, 450, 'r', t, 'point', 'happy', phase=0.2)
        if tg > 102.3:
            draw_person(ctx, MECH, O_MECH, 780, 1620, 430, 'l', t, 'walk', 'serious', phase=0.6)
            fill_rrect(ctx, 830, 1330, 70, 50, 6, '#adb5bd')
        if tg < 102.3:
            label(ctx, 'SOME SAY:', 'THE SURPRISE AT THE DOOR WASN\'T REAL', tg, 98.1, y=LY)
        else:
            label(ctx, 'SOME SAY:', 'PARTS REMOVED · PROBLEMS UNDER THE HOOD', tg, 102.4, y=LY)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#ffb703'), (1, '#fb8500')])
        rect(ctx, 0, 1150, W, H - 1150, '#6c757d')
        shiny_car(ctx, 540, 1260, 440, t)
        draw_person(ctx, OWNER, O_OWNER, 240, 1620, 420, 'r', t, 'clap', 'happy', phase=0.2)
        if tg < 111.0:
            label(ctx, 'SEVERAL STILL LOVED IT', None, tg, 108.4, y=LY)
        else:
            fill_rrect(ctx, 640, 960, 220, 110, 8, '#fff')
            text(ctx, 'FOR SALE', 750, 1015, 44, RED)
            label(ctx, 'MANY CARS WERE SOLD', 'SOON AFTER', tg, 111.1, y=LY)


def s_verdict(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3c096c'), (1, '#10002b')])
    moving_beams(ctx, t, n=4, top=240, bottom=1300, a=0.1)
    rect(ctx, 0, 1150, W, H - 1150, '#240046')
    if tg < 124.7:
        shiny_car(ctx, 540, 1260, 460, t)
        if tg < 117.0:
            label(ctx, 'SO WAS IT FAKE?', None, tg, 114.7, y=LY)
        elif tg < 121.3:
            label(ctx, 'NOT ALL OF IT', 'PAINT, RIMS AND SCREENS WERE REAL', tg, 117.1, y=LY)
        else:
            stamp(ctx, 'TV ADDED THE MAGIC', tg, 121.4, y=LY + 40, size=74, red=(-1,))
    elif tg < 131.5:
        if tg < 127.7:
            rusty_car(ctx, 540, 1260, 460, t)
            label(ctx, 'REMEMBER THAT RUSTY CAR?', None, tg, 124.8, y=LY)
        else:
            shiny_car(ctx, 540, 1260, 460, t)
            stamp(ctx, 'COOLEST CAR IN AMERICA', tg, 127.8, y=LY + 40, size=64, red=(-1,))
    else:
        draw_person(ctx, X2, O_X2, 540, 1620, 520, 'front', t, 'cheer_one', 'happy', phase=0.2)
        label(ctx, 'XZIBIT', 'ONE OF THE INTERNET\'S FAVORITE MEMES', tg, 131.6, y=LY)


def s_outro(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#111111'), (1, '#0b0b0b')])
    moving_beams(ctx, t, n=3, top=240, bottom=1600, a=0.08)
    particles(ctx, t, n=20, seed=53, c=GOLD, a=0.35)
    shiny_car(ctx, 540, 1300, 320, t)
    outro_lines(ctx, t, GOLD, RED)


SLIDES = [
    dict(name='01_worst_car', title='THE WORST CAR', start=0.0, end=23.2, fn=s_hook, trivia=True),
    dict(name='02_the_show', title='THE SHOW', start=23.2, end=61.8, fn=s_show),
    dict(name='03_six_seasons', title='SIX SEASONS', start=61.8, end=84.7, fn=s_seasons),
    dict(name='04_behind_the_cameras', title='BEHIND THE CAMERAS', start=84.7, end=114.6, fn=s_behind),
    dict(name='05_was_it_fake', title='WAS IT FAKE?', start=114.6, end=135.2, fn=s_verdict),
    dict(name='06_stay_tuned', title='STAY TUNED', start=135.2, end=139.1, fn=s_outro),
]

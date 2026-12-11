import os
import random
"""gangstashorts animation engine: flat-color HD vector drawing with cairo."""
import cairo, math, random, json

W, H = 1080, 1920
FPS = 30
PI = math.pi
FONT = "Inter"


# ---------------------------------------------------------------- color utils
def hx(c):
    if isinstance(c, tuple):
        return c[:3]
    c = c.lstrip('#')
    if len(c) == 3:
        c = ''.join(ch * 2 for ch in c)
    return tuple(int(c[i:i + 2], 16) / 255 for i in (0, 2, 4))


def col(ctx, c, a=1.0):
    r, g, b = hx(c)
    ctx.set_source_rgba(r, g, b, a)


def shade(c, f):
    r, g, b = hx(c)
    if f < 1:
        return (r * f, g * f, b * f)
    f = f - 1
    return (r + (1 - r) * f, g + (1 - g) * f, b + (1 - b) * f)


def mix(c1, c2, t):
    a, b = hx(c1), hx(c2)
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def lerp(a, b, t):
    return a + (b - a) * t


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def ease_out_back(t):
    t = clamp(t)
    c1 = 1.70158
    c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2


# ---------------------------------------------------------------- primitives
def ellipse(ctx, cx, cy, rx, ry):
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(max(rx, 0.01), max(ry, 0.01))
    ctx.arc(0, 0, 1, 0, 2 * PI)
    ctx.restore()


def fill_ellipse(ctx, cx, cy, rx, ry, c, a=1.0):
    ellipse(ctx, cx, cy, rx, ry)
    col(ctx, c, a)
    ctx.fill()


def rrect(ctx, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    ctx.new_sub_path()
    ctx.arc(x + w - r, y + r, r, -PI / 2, 0)
    ctx.arc(x + w - r, y + h - r, r, 0, PI / 2)
    ctx.arc(x + r, y + h - r, r, PI / 2, PI)
    ctx.arc(x + r, y + r, r, PI, 3 * PI / 2)
    ctx.close_path()


def fill_rrect(ctx, x, y, w, h, r, c, a=1.0):
    rrect(ctx, x, y, w, h, r)
    col(ctx, c, a)
    ctx.fill()


def rect(ctx, x, y, w, h, c, a=1.0):
    ctx.rectangle(x, y, w, h)
    col(ctx, c, a)
    ctx.fill()


def poly(ctx, pts, c=None, a=1.0, close=True):
    ctx.move_to(*pts[0])
    for p in pts[1:]:
        ctx.line_to(*p)
    if close:
        ctx.close_path()
    if c is not None:
        col(ctx, c, a)
        ctx.fill()


def line(ctx, x0, y0, x1, y1, w, c, a=1.0, cap=cairo.LINE_CAP_ROUND):
    ctx.move_to(x0, y0)
    ctx.line_to(x1, y1)
    ctx.set_line_width(w)
    ctx.set_line_cap(cap)
    col(ctx, c, a)
    ctx.stroke()


def vgrad(ctx, x, y, w, h, stops):
    g = cairo.LinearGradient(x, y, x, y + h)
    for off, c, *a in stops:
        r, gg, b = hx(c)
        g.add_color_stop_rgba(off, r, gg, b, a[0] if a else 1)
    ctx.rectangle(x, y, w, h)
    ctx.set_source(g)
    ctx.fill()


def radial_glow(ctx, x, y, r, c, a=0.6):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    rr, gg, bb = hx(c)
    g.add_color_stop_rgba(0, rr, gg, bb, a)
    g.add_color_stop_rgba(1, rr, gg, bb, 0)
    ctx.arc(x, y, r, 0, 2 * PI)
    ctx.set_source(g)
    ctx.fill()


def star(ctx, cx, cy, r1, r2, n, rot, c, a=1.0):
    pts = []
    for i in range(2 * n):
        r = r1 if i % 2 == 0 else r2
        ang = rot + i * PI / n
        pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
    poly(ctx, pts, c, a)


def sparkle(ctx, x, y, s, c='#ffffff', a=1.0):
    star(ctx, x, y, s, s * 0.22, 4, 0, c, a)


# ---------------------------------------------------------------- face/text overlap audit
FACE_BOXES = []      # device-space face rectangles drawn this frame (always tracked; reset per frame)
MEASURE = {'on': False}
BASE = {'m': None}   # matrix for screen-fixed text (None = identity)


def face_clear_y(ctx, x0, x1, cands, h, margin=12):
    """First candidate centre y whose box (user coords x0..x1, y+-h/2) hits no face drawn this frame."""
    for y in cands:
        b = _dev_box(ctx, x0, y - h / 2, x1, y + h / 2)
        if not any(b[0] < f[2] + margin and f[0] < b[2] + margin and b[1] < f[3] + margin and f[1] < b[3] + margin for f in FACE_BOXES):
            return y
    return cands[0]
TEXT_HITS = []       # (text, face_box) overlaps found this frame
AUDIT = {'on': False}
# cross-platform safe box for text & faces (TikTok, Facebook Reels, YouTube Shorts) on a 1080x1920 frame
SAFE_BOX = (158, 250, 922, 1510)
TAG_SCALE = 1.0
REACH = {}       # side(-1/1) -> device-space point the hand grips (set by skit_kit rides/seats, cleared after)
PROP_DRAW = {}   # name -> fn(ctx, hand_x, hand_y, u, t, side, P); filled by skit_kit.py
GUN_COLOR = {'c': '#2b2d33', 'grip': '#5c3a21'}   # set c='#d4af37' for a gold piece      # name-tag size on shirts (skits set it bigger so it reads on a phone)
SAFE_HITS = []


def _dev_box(ctx, x0, y0, x1, y1):
    pts = [ctx.user_to_device(x, y) for x, y in ((x0, y0), (x1, y0), (x0, y1), (x1, y1))]
    xs = [p_[0] for p_ in pts]; ys = [p_[1] for p_ in pts]
    return (min(xs), min(ys), max(xs), max(ys))


def _overlap(a, b):
    ix = min(a[2], b[2]) - max(a[0], b[0])
    iy = min(a[3], b[3]) - max(a[1], b[1])
    return ix > 0 and iy > 0 and ix * iy > 0.12 * (b[2] - b[0]) * (b[3] - b[1])


# ---------------------------------------------------------------- text
def set_font(ctx, size, bold=True, family=FONT):
    ctx.select_font_face(family, cairo.FONT_SLANT_NORMAL,
                         cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)


def text_w(ctx, s, size, bold=True):
    set_font(ctx, size, bold)
    return ctx.text_extents(s).x_advance


def text(ctx, s, x, y, size, c='#ffffff', align='center', bold=True, outline=None,
         ow=6, a=1.0, shadow=False, family=FONT):
    set_font(ctx, size, bold, family)
    ext = ctx.text_extents(s)
    if AUDIT['on'] and FACE_BOXES:
        xa = x - ext.x_advance / 2 if align == 'center' else (x - ext.x_advance if align == 'right' else x)
        tb = _dev_box(ctx, xa, y - size * 0.5, xa + ext.x_advance, y + size * 0.5)
        if tb[0] < SAFE_BOX[0] - 2 or tb[1] < SAFE_BOX[1] - 2 or tb[2] > SAFE_BOX[2] + 2 or tb[3] > SAFE_BOX[3] + 2:
            SAFE_HITS.append(s)
        for fb in FACE_BOXES:
            if _overlap(tb, fb):
                TEXT_HITS.append((s, tuple(round(v) for v in fb)))
                break
    if align == 'center':
        x0 = x - ext.x_advance / 2
    elif align == 'right':
        x0 = x - ext.x_advance
    else:
        x0 = x
    y0 = y + size * 0.36
    if shadow:
        ctx.move_to(x0 + 4, y0 + 5)
        ctx.text_path(s)
        col(ctx, '#000000', 0.55 * a)
        ctx.fill()
    ctx.move_to(x0, y0)
    ctx.text_path(s)
    if outline:
        ctx.set_line_width(ow)
        ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        col(ctx, outline, a)
        _CairoContext.stroke_preserve(ctx)   # text outlines keep full weight (never thinned by INK)
    col(ctx, c, a)
    ctx.fill()
    return ext.x_advance


def fit_size(ctx, s, maxw, size):
    while size > 10 and text_w(ctx, s, size) > maxw:
        size -= 2
    return size


# ---------------------------------------------------------------- people
SKIN_TONES = ['#f1c9a5', '#e0ac8a', '#c68a62', '#a86b45', '#8d5524', '#6b3e26', '#4f2c1d', '#3b2219']
HAIR_COLORS = ['#141010', '#2b1d14', '#4a2f1c', '#6b4a2b', '#a87b4f', '#d8b37a', '#8a8a8a']


def limb_pts(x, y, a, L):
    return x + math.sin(a) * L, y + math.cos(a) * L


POSES = {}


ARTIST = {'k': 1.0, 'g': 0.0}   # k: 0 = arms folded (pause) .. 1 = talking; g: voice loudness 0..1


KNOCK = {'p': 1.0}


def pose_for(action, t, phase, facing_dir):
    """Return (arms: uL,fL,uR,fR), (legs: tL,sL,tR,sR), bob, extra dict."""
    s = math.sin
    w = t * 2 * PI + phase
    fd = facing_dir if facing_dir != 0 else 1
    ex = {}
    bob = 0.0
    if action == 'stand':
        br = 0.03 * s(w * 0.4)
        arms = (-0.12 - br, -0.06, 0.12 + br, 0.06)
        legs = (-0.07, -0.05, 0.07, 0.05)
        bob = 0.4 * s(w * 0.4)
    elif action == 'idle_talk':
        g = 0.25 * (0.5 + 0.5 * s(w * 0.8))
        if fd > 0:
            arms = (-0.12, -0.06, 0.5 + g, 1.8 + g)
        else:
            arms = (-0.5 - g, -1.8 - g, 0.12, 0.06)
        legs = (-0.07, -0.05, 0.07, 0.05)
        bob = 0.4 * s(w * 0.4)
    elif action == 'walk':
        ph = w * 1.6
        if facing_dir == 0:
            # walking toward the camera: small alternating knee lifts, no sideways split
            lift_l = max(0.0, s(ph)) * 0.35
            lift_r = max(0.0, -s(ph)) * 0.35
            legs = (-0.06 + lift_l * 0.25, -0.05 - lift_l * 0.15, 0.06 - lift_r * 0.25, 0.05 + lift_r * 0.15)
            sw = 0.18 * s(ph)
            arms = (-0.10 - sw, -0.04 - sw * 0.6, 0.10 - sw, 0.04 - sw * 0.6)
            bob = 1.0 * abs(s(ph))
        else:
            A = 0.30
            tL = fd * A * s(ph)
            tR = fd * A * s(ph + PI)
            # knee flexes (shin swings back) mostly while the leg travels forward
            kL = 0.10 + 0.55 * max(0.0, math.cos(ph))
            kR = 0.10 + 0.55 * max(0.0, math.cos(ph + PI))
            legs = (tL, tL - fd * kL, tR, tR - fd * kR)
            # arms swing opposite to the leg on the same side, elbows bend forward a little
            uL = -fd * 0.28 * s(ph) - 0.04
            uR = -fd * 0.28 * s(ph + PI) + 0.04
            arms = (uL, uL + fd * 0.14, uR, uR + fd * 0.14)
            bob = 1.4 * abs(s(ph))
    elif action == 'hips':
        b_ = 0.02 * s(w * 0.5)
        arms = (-0.66 - b_, 0.42, 0.66 + b_, -0.42)
        legs = (-0.1, -0.07, 0.1, 0.07)
        bob = 0.4 * s(w * 0.4)
    elif action == 'cheer':
        p = 0.22 * s(w * 2)
        arms = (-2.6 - p, -2.95 - p, 2.6 + p, 2.95 + p)
        legs = (-0.08, -0.06, 0.08, 0.06)
        bob = 2.5 * abs(s(w * 2))
    elif action == 'cheer_one':
        p = 0.25 * s(w * 2)
        arms = (-0.15, -0.1, 2.5 + p, 2.9 + p)
        legs = (-0.08, -0.06, 0.08, 0.06)
        bob = 1.8 * abs(s(w * 2))
    elif action == 'clap':
        p = 0.25 * (0.5 + 0.5 * s(w * 3))
        arms = (-0.35, 1.7 + p, 0.35, -1.7 - p)
        legs = (-0.07, -0.05, 0.07, 0.05)
        bob = 1.0 * abs(s(w * 3))
    elif action == 'dance':
        p = s(w * 2)
        arms = (-0.9 - 0.4 * p, -2.2 - 0.5 * p, 0.9 - 0.4 * p, 2.2 - 0.5 * p)
        legs = (-0.15 + 0.12 * p, -0.05 + 0.12 * p, 0.15 + 0.12 * p, 0.05 + 0.12 * p)
        bob = 4 * abs(p)
    elif action == 'guard':
        p = 0.08 * s(w * 2.4)
        if fd > 0:
            arms = (0.55 + p, 2.75, 0.85 - p, 2.85)
        else:
            arms = (-0.85 + p, -2.85, -0.55 - p, -2.75)
        legs = (-0.22, -0.1, 0.22, 0.1)
        bob = 2 * abs(s(w * 2.4))
    elif action == 'punch':
        # jab cycle
        c = (t * 1.7 + phase) % 1.0
        ext = math.sin(clamp(c / 0.35) * PI) if c < 0.35 else 0
        if fd > 0:
            arms = (0.55, 2.75, lerp(0.85, 1.55, ext), lerp(2.85, 1.57, ext))
        else:
            arms = (lerp(-0.85, -1.55, ext), lerp(-2.85, -1.57, ext), -0.55, -2.75)
        legs = (-0.22, -0.1, 0.22, 0.1)
        bob = 2 * abs(s(w * 2.4))
    elif action == 'victory':
        p = 0.12 * s(w * 2)
        arms = (-2.55 - p, -2.9 - p, 2.55 + p, 2.9 + p)
        legs = (-0.16, -0.1, 0.16, 0.1)
        bob = 3 * abs(s(w * 2))
    elif action == 'push':
        p = 0.12 * s(w * 2)
        if fd > 0:
            arms = (1.25 + p, 1.45 + p, 1.4 + p, 1.62 + p)
        else:
            arms = (-1.4 - p, -1.62 - p, -1.25 - p, -1.45 - p)
        legs = (-0.25 * fd, -0.15 * fd, 0.2 * fd, 0.3 * fd)
        legs = (-0.2, -0.15, 0.25, 0.1) if fd > 0 else (-0.25, -0.1, 0.2, 0.15)
        bob = 1.0
    elif action == 'point':
        p = 0.05 * s(w * 2)
        if fd > 0:
            arms = (-0.12, -0.06, 1.45 + p, 1.55 + p)
        else:
            arms = (-1.45 - p, -1.55 - p, 0.12, 0.06)
        legs = (-0.08, -0.06, 0.08, 0.06)
    elif action == 'hands_up':
        p = 0.1 * s(w * 3)
        arms = (-1.5 - p, -2.9, 1.5 + p, 2.9)
        legs = (-0.12, -0.06, 0.12, 0.06)
        bob = 1.5 * abs(s(w * 3))
    elif action == 'stumble':
        p = 0.12 * s(w * 3)
        arms = (-1.7 - p, -2.6, 1.9 + p, 2.7)
        legs = (0.25 * fd, 0.15 * fd, -0.05 * fd, -0.25 * fd) if True else None
        bob = 1.5
    elif action == 'candle':
        f = 0.02 * s(w * 0.5)
        if fd >= 0:
            arms = (-0.12, -0.06, 0.25 + f, -2.55)
        else:
            arms = (-0.25 - f, 2.55, 0.12, 0.06)
        legs = (-0.06, -0.04, 0.06, 0.04)
        bob = 0.4 * s(w * 0.4)
        ex['candle_hand'] = 'R' if fd >= 0 else 'L'
    elif action == 'sign':
        p = 0.06 * s(w)
        arms = (-2.75 - p, -3.05, 2.75 + p, 3.05)
        legs = (-0.07, -0.05, 0.07, 0.05)
        bob = 1.0 * abs(s(w))
        ex['sign'] = True
    elif action == 'knock':
        # knocking on a door: upper arm forward at chest height, forearm swings back then hits (KNOCK['p']: 1 = fist on the door)
        k = KNOCK.get('p', 1.0)
        bend = 1.05 * (1 - k)
        if fd > 0:
            arms = (-0.12, -0.06, 1.72, 1.72 + bend)
        else:
            arms = (-1.72, -1.72 - bend, 0.12, 0.06)
        legs = (-0.1, -0.06, 0.1, 0.06)
        bob = -0.6 * k
    elif action == 'fistbump':
        # NY dap: forearm straight out toward the friend, fist closed (hand gesture -> fist)
        e_ = 0.06 * s(w * 1.5)
        if fd > 0:
            arms = (-0.12, -0.06, 1.42 + e_, 1.58 + e_)
        else:
            arms = (-1.42 - e_, -1.58 - e_, 0.12, 0.06)
        legs = (-0.1, -0.06, 0.1, 0.06)
    elif action == 'tap':
        # friendly tap on the shoulder of the friend beside him
        tp = 0.18 * max(0.0, s(t * 14))
        if fd > 0:
            arms = (-0.12, -0.06, 1.95 - tp, 1.85 + tp)
        else:
            arms = (-1.95 + tp, -1.85 - tp, 0.12, 0.06)
        legs = (-0.08, -0.05, 0.08, 0.05)
    elif action == 'comfort':
        if fd > 0:
            arms = (-0.12, -0.06, 1.2, 1.9)
        else:
            arms = (-1.2, -1.9, 0.12, 0.06)
        legs = (-0.06, -0.04, 0.06, 0.04)
        bob = 0.4 * s(w * 0.4)
    elif action == 'desk':
        p = 0.05 * s(w * 0.6)
        arms = (-0.25, 1.5 + p, 0.25, -1.5 - p)
        legs = (-0.06, -0.04, 0.06, 0.04)
    elif action == 'gavel':
        c = (t * 1.2 + phase) % 1.0
        up = 1 - ease(c / 0.5) if c < 0.5 else ease((c - 0.5) / 0.5)
        arms = (-0.25, 1.5, lerp(1.0, 2.6, up), lerp(1.7, 3.0, up))
        legs = (-0.06, -0.04, 0.06, 0.04)
        ex['gavel'] = True
    elif action == 'gavel_once':
        c = t - phase  # seconds relative to strike moment
        if c < -0.3:
            up = 1.0
        elif c < 0:
            up = 1 - ease((c + 0.3) / 0.3)
        elif c < 0.5:
            up = 0.0
        else:
            up = ease((c - 0.5) / 0.6) * 0.5
        arms = (-0.25, 1.5, lerp(1.0, 2.6, up), lerp(1.7, 3.0, up))
        legs = (-0.06, -0.04, 0.06, 0.04)
        ex['gavel'] = True
    elif action == 'phone':
        p = 0.04 * s(w * 0.7)
        arms = (-0.32, 2.05 + p, 0.32, -2.05 - p)
        legs = (-0.06, -0.04, 0.06, 0.04)
        bob = 0.4 * s(w * 0.4)
        ex['phone'] = True
    elif action == 'pole':
        p = 0.05 * s(w * 0.5)
        arms = (-0.32, 2.05 + p, 2.75 + p, 3.05 + p)
        legs = (-0.08, -0.05, 0.08, 0.05)
        bob = 0.6 * s(w * 0.5)
        ex['phone1'] = True
    elif action == 'write':
        p = 0.12 * s(w * 3)
        arms = (-0.45, 1.6, 0.6 + p * 0.3, -1.4 + p)
        legs = (-0.06, -0.04, 0.06, 0.04)
        ex['pen'] = True
    elif action == 'hip':
        p = 0.03 * s(w * 0.5)
        arms = (-0.75 - p, 1.05, 0.14, 0.06)
        legs = (-0.02, 0.06, 0.1, 0.04)
        bob = 0.3 * s(w * 0.4)
    elif action == 'power':
        arms = (-0.22, -0.1, 0.22, 0.1)
        legs = (-0.14, -0.1, 0.14, 0.1)
    elif action == 'flinch':
        arms = (-1.0, -2.4, 1.0, 2.4)
        legs = (-0.12, -0.02, 0.12, 0.02)
        bob = -1.5
    elif action == 'clutch':
        arms = (-0.35, 2.25, 0.35, -2.25)
        legs = (-0.1, 0.25, 0.1, -0.25)
        bob = -4.0
    elif action == 'slump':
        arms = (-0.25, 0.2, 0.25, -0.2)
        legs = (-0.25, 0.4, 0.25, -0.4)
        bob = -9.0
    elif action == 'mic':
        p = 0.07 * s(w * 2)
        # mic hand held up under the chin, rocking gently with the beat; free hand gestures low
        arms = (-0.14 + 0.04 * s(w), 2.08 + p, 0.22 + 0.1 * s(w), 0.55 + 0.3 * s(w * 1.3))
        legs = (-0.1, -0.05, 0.1, 0.05)
        bob = 2 * abs(s(w * 2))
        ex['mic'] = True
    elif action == 'artist':
        # laid-back storyteller: slow cool nod, slight sway, one low easy hand gesture riding the voice;
        # in pauses the arms fold across the chest. k blends smoothly between the two.
        k, g = ARTIST['k'], ARTIST['g']
        # user (Dec 4): no unnecessary hand movement -> arms rest calmly at the sides, the head/body carry the talk
        arms = (-0.12, -0.06, 0.12, 0.06)
        legs = (-0.12, -0.08, 0.12, 0.08)
        bob = (0.6 + 0.9 * k) * s(w * 1.0)
        ex['sway'] = 0.025 * s(w * 0.45)
    elif action in ('gun', 'gun_aim'):
        # holding a pistol: 'gun' = held up beside the shoulder (pose), 'gun_aim' = arm straight out to the side
        p = 0.03 * s(w * 0.8)
        up, fo = ((1.25, 2.35) if action == 'gun' else (1.55, 1.58))
        arms = (-0.12, -0.06, up + p, fo + p) if fd > 0 else (-up - p, -fo - p, 0.12, 0.06)
        legs = (-0.1, -0.06, 0.1, 0.06)
        bob = 0.4 * s(w * 0.4)
        ex['gun'] = 1 if fd > 0 else -1
    elif action in ('hold', 'hold_up', 'hold_low', 'hold_out'):
        # holding a prop in the free hand: chest level / raised high / hanging at the side / offered forward
        p = 0.04 * s(w * 0.7)
        up, fo = {'hold': (0.3, 2.25), 'hold_up': (2.55, 2.95), 'hold_low': (0.12, 0.06), 'hold_out': (1.2, 1.75)}[action]
        arms = (-0.12, -0.06, up + p, fo + p) if fd > 0 else (-up - p, -fo - p, 0.12, 0.06)
        legs = (-0.08, -0.05, 0.08, 0.05)
        bob = 0.4 * s(w * 0.4)
        ex['hold'] = 1 if fd > 0 else -1
    elif action == 'steer':
        # both hands forward on a steering wheel / handlebars
        p = 0.04 * s(w * 0.5)
        arms = (-0.35, 1.35 + p, 0.35, -1.35 - p)
        legs = (-0.06, -0.04, 0.06, 0.04)
        ex['steer'] = True
    elif action == 'think':
        # thinking: one hand on the chin, other arm folded across the belly under that elbow (eyes look up, see draw_person)
        p = 0.03 * s(w * 0.8)
        if fd >= 0:     # (slots: L = screen-left arm, R = screen-right; the chin hand is redrawn over the head)
            arms = (0.3, 1.5 + p, -0.3, -2.5 - p)
        else:
            arms = (0.3, 2.5 + p, -0.3, -1.5 - p)
        tap = max(0.0, s(t * 9.0 + phase * 3))           # impatient foot tap: front foot lifts its toes on the beat
        legs = (-0.07, -0.05, 0.07 + 0.05 * tap, 0.05 + 0.32 * tap)
        bob = 0.4 * s(w * 0.5)
        ex['think'] = True
    elif action == 'big_v':
        # "BIG!" both arms thrown wide and up in a V, clear of the big chibi head
        p = 0.1 * s(w * 2.2)
        arms = (-2.0 - p, -2.45 - p, 2.0 + p, 2.45 + p)
        hop = abs(s(w * 2.2))
        legs = (-0.16 - 0.06 * hop, -0.1 + 0.18 * hop, 0.16 + 0.06 * hop, 0.1 - 0.18 * hop)     # knees kick on the hop
        bob = 2.5 + 5.0 * hop
    elif action == 'present':
        # showing to the audience: open palm raised out toward the bubble / board above, other arm relaxed
        p = 0.06 * s(w * 1.6)
        if fd >= 0:     # outer arm (screen side the character faces) opens up and out, palm to the viewers
            arms = (-0.12, -0.06, 1.8 + p, 2.45 + p)
        else:
            arms = (-1.8 - p, -2.45 - p, 0.12, 0.06)
        legs = (-0.04, -0.02, 0.16, 0.22) if fd >= 0 else (-0.16, -0.22, 0.04, 0.02)   # weight on one leg, other knee relaxed
        bob = 0.8 * abs(s(w * 1.6))
    elif action == 'shrug':
        arms = (-0.5, 0.5, 0.5, -0.5)
        legs = (-0.07, -0.05, 0.07, 0.05)
    else:
        arms = (-0.12, -0.06, 0.12, 0.06)
        legs = (-0.07, -0.05, 0.07, 0.05)
    return arms, legs, bob, ex


def draw_limb(ctx, x, y, a1, l1, a2, l2, w, c1, c2, cend=None, endr=None):
    """Two segments; first color c1 width w, second color c2."""
    x1, y1 = limb_pts(x, y, a1, l1)
    x2, y2 = limb_pts(x1, y1, a2, l2)
    line(ctx, x, y, x1, y1, w, c1)
    line(ctx, x1, y1, x2, y2, w * 0.86, c2)
    return (x1, y1), (x2, y2)



# CLEAN LINES (user 2026-12-11, "linings of characters and environment... too thick"): INK=<k> thins every thin dark
# outline stroke (device width <= 7 px, dark ink colours, not pure-black text outlines) by k for characters AND sets.
# Thick dark strokes that build shapes (limb outlines wider than 7 px) are left alone. INK unset/1.0 = old look.
INK_K = float(os.environ.get('INK', 1.0))
_CairoContext = cairo.Context


class InkContext(_CairoContext):
    def _thin(self):
        src = self.get_source()
        if not isinstance(src, cairo.SolidPattern):
            return None
        r, g, b, a = src.get_rgba()
        if (r, g, b) == (0.0, 0.0, 0.0) or 0.299 * r + 0.587 * g + 0.114 * b > 0.24:
            return None
        w = self.get_line_width()
        m = self.get_matrix()
        dev = w * math.sqrt(abs(m.xx * m.yy - m.xy * m.yx))
        if dev > 7.0:
            return None
        self.set_line_width(w * INK_K)
        return w

    def stroke(self):
        w = self._thin()
        _CairoContext.stroke(self)
        if w is not None:
            self.set_line_width(w)

    def stroke_preserve(self):
        w = self._thin()
        _CairoContext.stroke_preserve(self)
        if w is not None:
            self.set_line_width(w)


if INK_K != 1.0:
    cairo.Context = InkContext


OUTLINE = '#2a2226'   # dark charcoal-brown ink (master art style 2026-12-02)


def _seg(ctx, x0, y0, x1, y1, w0, w1):
    """Path for a tapered capsule from (x0,y0) width w0 to (x1,y1) width w1."""
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy) or 0.001
    nx, ny = -dy / L, dx / L
    a = math.atan2(dy, dx)
    ctx.new_sub_path()
    ctx.arc(x1, y1, w1 / 2, a - PI / 2, a + PI / 2)
    ctx.arc(x0, y0, w0 / 2, a + PI / 2, a + 3 * PI / 2)
    ctx.close_path()


def _limb_texture(ctx, pts, ws, c, ow, tex):
    ctx.save()
    for i in range(len(pts) - 1):
        _seg(ctx, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], ws[i], ws[i + 1])
    ctx.clip()
    xs = [p_[0] for p_ in pts]; ys = [p_[1] for p_ in pts]
    x0, x1 = min(xs) - max(ws), max(xs) + max(ws)
    y0, y1 = min(ys) - max(ws), max(ys) + max(ws)
    sp = max(2.0, ow * 1.8)
    if tex == 'denim':
        k = x0 - (y1 - y0)
        while k < x1:
            line(ctx, k, y1, k + (y1 - y0), y0, max(0.5, ow * 0.35), shade(c, 0.78), 0.55)
            k += sp
        # faded knee
        if len(pts) >= 3:
            kx, ky = pts[len(pts) // 2]
            fill_ellipse(ctx, kx, ky, ws[len(ws) // 2] * 0.35, ws[len(ws) // 2] * 0.7, shade(c, 1.35), 0.35)
    elif tex in ('flannel', 'plaid'):
        k = x0
        while k < x1:
            rect(ctx, k, y0, sp * 1.2, y1 - y0, shade(c, 0.55), 0.45)
            k += sp * 4
        k = y0
        while k < y1:
            rect(ctx, x0, k, x1 - x0, sp * 1.2, shade(c, 0.55), 0.45)
            k += sp * 4
    elif tex == 'wool':
        k = x0
        while k < x1:
            line(ctx, k, y0, k, y1, max(0.4, ow * 0.25), shade(c, 1.25), 0.25)
            k += sp * 1.6
    elif tex == 'camo':
        _r = random.Random(int(x0 * 7 + y0 * 13) & 0xffff)
        for _ in range(int(max(6, (x1 - x0) * (y1 - y0) / (sp * sp * 6)))):
            _cc = ('#3f4a2a', '#7a6a45', '#1f2416', '#5b6b3a')[_r.randrange(4)]
            fill_ellipse(ctx, _r.uniform(x0, x1), _r.uniform(y0, y1), sp * _r.uniform(1.2, 2.4), sp * _r.uniform(0.8, 1.6), _cc, 0.9)
    elif tex in ('leather', 'satin', 'track'):
        a, b = pts[0], pts[-1]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        off = ws[0] * 0.22
        line(ctx, a[0] + nx * off, a[1] + ny * off, b[0] + nx * off, b[1] + ny * off, ws[-1] * 0.22,
             '#ffffff', 0.22 if tex != 'track' else 0.0)
    ctx.restore()
    if tex == 'denim':
        # orange outer seam stitching
        a, b = pts[0], pts[-1]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        ctx.move_to(a[0] + nx * ws[0] * 0.38, a[1] + ny * ws[0] * 0.38)
        ctx.line_to(b[0] + nx * ws[-1] * 0.38, b[1] + ny * ws[-1] * 0.38)
        ctx.set_line_width(max(0.5, ow * 0.4))
        ctx.set_dash([sp * 0.8, sp * 0.6])
        col(ctx, '#d98a2b', 0.85)
        ctx.stroke()
        ctx.set_dash([])
    if tex == 'track':
        a, b = pts[0], pts[-1]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        for off in (0.32, 0.42):
            line(ctx, a[0] + nx * ws[0] * off, a[1] + ny * ws[0] * off, b[0] + nx * ws[-1] * off, b[1] + ny * ws[-1] * off,
                 max(0.8, ow * 0.6), '#ffffff', 0.95)


def chain(ctx, pts, ws, c, ow, outline=True, tex=None):
    """Tapered limb through points with widths, outlined then filled."""
    if outline and ow > 0:
        for i in range(len(pts) - 1):
            _seg(ctx, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], ws[i] + 2 * ow, ws[i + 1] + 2 * ow)
        col(ctx, OUTLINE)
        ctx.fill()
    for i in range(len(pts) - 1):
        _seg(ctx, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], ws[i], ws[i + 1])
    col(ctx, c)
    ctx.fill()
    if tex:
        _limb_texture(ctx, pts, ws, c, ow, tex)


def along(p0, p1, f):
    return (p0[0] + (p1[0] - p0[0]) * f, p0[1] + (p1[1] - p0[1]) * f)


def draw_hand(ctx, wx, wy, ang, lw, skin, ow, open_=False, side=1, gesture='relaxed'):
    """Natural hand at wrist (wx,wy) along angle ang (0=down). side: -1 left arm, 1 right arm (screen).
    gesture: relaxed (fingers together, softly curled), open (spread, for cheering), point (index out), fist."""
    # cute chibi hands (user rule 2026-12-06): bigger, rounder hands in the big-head style; HAND env overrides
    lw = lw * STYLE.get('hand', float(os.environ.get('HAND', 1.4)) if STYLE.get('head', 1.0) > 1.5 else 1.0)
    dx, dy = math.sin(ang), math.cos(ang)
    px, py = -dy, dx
    # thumb goes on the inner side of the hand (toward the body midline when the arm hangs)
    ts = -side if dy >= 0 else side
    if px * ts < 0 or (abs(px) < 1e-6 and ts < 0):
        pass
    tx_, ty_ = px * ts, py * ts
    hl = lw * 1.2
    pcx, pcy = wx + dx * hl * 0.40, wy + dy * hl * 0.40
    fw = lw * 0.2
    parts = []
    if gesture == 'open':
        spread = (-0.32, -0.11, 0.11, 0.30)
        for k in range(4):
            a_ = spread[k]
            fdx = dx * math.cos(a_) - (-tx_) * math.sin(a_) * 0 + px * math.sin(a_) * -ts * -1
            fdy = dy * math.cos(a_) + py * math.sin(a_) * ts
            fdx = dx * math.cos(a_) + tx_ * math.sin(a_) * -1
            fdy = dy * math.cos(a_) + ty_ * math.sin(a_) * -1
            bx, by = pcx + dx * hl * 0.28 - tx_ * (k - 1.5) * fw * 0.9, pcy + dy * hl * 0.28 - ty_ * (k - 1.5) * fw * 0.9
            flen = hl * (0.48 if k in (1, 2) else 0.40)
            parts.append((bx, by, bx + fdx * flen, by + fdy * flen, fw, fw * 0.82))
        parts.append((pcx + tx_ * lw * 0.3, pcy + ty_ * lw * 0.3, pcx + tx_ * hl * 0.62 + dx * hl * 0.12,
                      pcy + ty_ * hl * 0.62 + dy * hl * 0.12, fw * 1.15, fw * 0.95))
    else:
        for k in range(4):
            off = (k - 1.5) * fw * 0.92
            bx, by = pcx + dx * hl * 0.26 - tx_ * off, pcy + dy * hl * 0.26 - ty_ * off
            if gesture == 'point' and k == 0:
                flen = hl * 0.62
                parts.append((bx, by, bx + dx * flen, by + dy * flen, fw * 1.05, fw * 0.85))
                continue
            if gesture in ('point', 'fist'):
                flen = hl * 0.22
                c_ = 1.1
            else:
                flen = hl * (0.40 if k in (1, 2) else 0.34)
                c_ = 0.35
            # curl toward the palm side (away from the back of the hand = toward the thumb side)
            fdx = dx * math.cos(c_) + tx_ * math.sin(c_)
            fdy = dy * math.cos(c_) + ty_ * math.sin(c_)
            parts.append((bx, by, bx + fdx * flen, by + fdy * flen, fw, fw * 0.85))
        # thumb rests along the inner edge
        tb = (pcx + tx_ * lw * 0.30 - dx * hl * 0.05, pcy + ty_ * lw * 0.30 - dy * hl * 0.05)
        parts.append((tb[0], tb[1], tb[0] + tx_ * hl * 0.16 + dx * hl * 0.26, tb[1] + ty_ * hl * 0.16 + dy * hl * 0.26, fw * 1.15, fw * 0.95))
    for (a, b, c_, d, w0, w1) in parts:
        _seg(ctx, a, b, c_, d, w0 + 2 * ow, w1 + 2 * ow)
    ctx.save(); ctx.translate(pcx, pcy); ctx.rotate(math.atan2(dy, dx))
    ctx.scale(hl * 0.34 + ow, lw * 0.36 + ow); ctx.arc(0, 0, 1, 0, 2 * PI); ctx.restore()
    col(ctx, OUTLINE); ctx.fill()
    for (a, b, c_, d, w0, w1) in parts:
        _seg(ctx, a, b, c_, d, w0, w1)
    ctx.save(); ctx.translate(pcx, pcy); ctx.rotate(math.atan2(dy, dx))
    ctx.scale(hl * 0.34, lw * 0.36); ctx.arc(0, 0, 1, 0, 2 * PI); ctx.restore()
    col(ctx, skin); ctx.fill()
    # palm crease
    line(ctx, pcx + dx * hl * 0.18 - tx_ * lw * 0.18, pcy + dy * hl * 0.18 - ty_ * lw * 0.18,
         pcx + dx * hl * 0.18 + tx_ * lw * 0.1, pcy + dy * hl * 0.18 + ty_ * lw * 0.1, max(0.6, ow * 0.45), shade(skin, 0.72), 0.6)
    return pcx + dx * hl * 0.3, pcy + dy * hl * 0.3


def draw_shoe(ctx, fx, fy, u, fd, side, color, sole, ow, back=False, heels=False, detail=False):
    """Sneaker at ankle point (fx, fy) resting on ground fy+~1u. fd: facing -1/0/1."""
    if FOOT.get('kind') not in (None, 'sneakers', 'heels') and draw_footwear(ctx, fx, fy, u, fd, side, color, sole, ow, back):
        return
    if heels:
        ctx.save()
        ctx.translate(fx, fy)
        d = side * 0.3
        poly(ctx, [(-1.6 * u + d * u - ow, -1 * u), (1.6 * u + d * u + ow, -1 * u), (0.9 * u + d * u + ow, 2.2 * u + ow),
                   (-0.9 * u + d * u - ow, 2.2 * u + ow)], OUTLINE)
        poly(ctx, [(-1.6 * u + d * u, -1 * u), (1.6 * u + d * u, -1 * u), (0.9 * u + d * u, 2.2 * u), (-0.9 * u + d * u, 2.2 * u)], color)
        line(ctx, side * 1.4 * u, 0, side * 1.6 * u, 2.4 * u, 0.7 * u, OUTLINE)
        ctx.restore()
        return
    ctx.save()
    ctx.translate(fx, fy + 0.6 * u)
    if fd != 0 and not back:
        ctx.scale(fd, 1)
        L = 11 * u
        upper = [(-0.32 * L, -0.2 * u), (-0.33 * L, -3.0 * u), (-0.22 * L, -4.6 * u), (-0.02 * L, -4.4 * u),
                 (0.12 * L, -4.0 * u), (0.45 * L, -2.6 * u), (0.64 * L, -1.6 * u), (0.66 * L, -0.2 * u)]
        def upath(o=0):
            ctx.move_to(upper[0][0] - o, upper[0][1] + o)
            ctx.line_to(upper[1][0] - o, upper[1][1])
            ctx.curve_to(upper[1][0] - o, upper[2][1] - o, upper[2][0], upper[2][1] - o, upper[2][0], upper[2][1] - o)
            ctx.line_to(upper[3][0], upper[3][1] - o)
            ctx.line_to(upper[4][0], upper[4][1] - o)
            ctx.curve_to(upper[5][0], upper[5][1] - o, upper[6][0] + o, upper[6][1] - o, upper[7][0] + o, upper[7][1])
            ctx.close_path()
        upath(ow)
        col(ctx, OUTLINE)
        ctx.fill()
        upath()
        col(ctx, color)
        ctx.fill()
        # toe cap & heel tab
        ctx.move_to(0.42 * L, -0.2 * u)
        ctx.curve_to(0.42 * L, -2.2 * u, 0.6 * L, -1.9 * u, 0.66 * L, -0.4 * u)
        ctx.close_path()
        col(ctx, shade(color, 0.85))
        ctx.fill()
        fill_rrect(ctx, -0.35 * L, -4.2 * u, 0.08 * L, 2.4 * u, 0.4 * u, shade(color, 0.7))
        # side stripe
        ctx.move_to(-0.18 * L, -1.4 * u)
        ctx.curve_to(0.02 * L, -1.1 * u, 0.2 * L, -2.6 * u, 0.36 * L, -3.0 * u)
        ctx.set_line_width(0.9 * u)
        col(ctx, sole if sole != color else '#ffffff', 0.9)
        ctx.stroke()
        # laces
        for k in range(3):
            lx = 0.05 * L + k * 0.11 * L
            ly = -4.0 * u + k * 0.55 * u
            line(ctx, lx - 0.04 * L, ly - 0.2 * u, lx + 0.04 * L, ly + 0.3 * u, 0.45 * u, '#ffffff', 0.95)
        # sole
        fill_rrect(ctx, -0.36 * L - ow, -0.6 * u - ow, L * 1.04 + 2 * ow, 1.9 * u + 2 * ow, 0.9 * u, OUTLINE)
        fill_rrect(ctx, -0.36 * L, -0.6 * u, L * 1.04, 1.9 * u, 0.9 * u, sole)
        for k in range(7):
            line(ctx, -0.3 * L + k * 0.14 * L, 0.9 * u, -0.27 * L + k * 0.14 * L, 1.2 * u, 0.3 * u, OUTLINE, 0.5)
    else:
        sx = side * 0.6 * u
        wdt = 6.2 * u
        fill_rrect(ctx, sx - wdt / 2 - ow, -4.6 * u - ow, wdt + 2 * ow, 5.6 * u + 2 * ow, 2.6 * u, OUTLINE)
        fill_rrect(ctx, sx - wdt / 2, -4.6 * u, wdt, 5.6 * u, 2.6 * u, color)
        if not back:
            # toe box highlight, tongue, laces
            fill_ellipse(ctx, sx, -1.6 * u, wdt * 0.38, 1.4 * u, shade(color, 1.12))
            fill_rrect(ctx, sx - 1.1 * u, -5.4 * u, 2.2 * u, 2.4 * u, 0.6 * u, shade(color, 0.85))
            for k in range(3):
                yy = -4.4 * u + k * 0.9 * u
                line(ctx, sx - 1.2 * u, yy, sx + 1.2 * u, yy + 0.4 * u, 0.4 * u, '#ffffff', 0.95)
                line(ctx, sx + 1.2 * u, yy, sx - 1.2 * u, yy + 0.4 * u, 0.4 * u, '#ffffff', 0.95)
        else:
            fill_rrect(ctx, sx - 1.2 * u, -4.8 * u, 2.4 * u, 2.6 * u, 0.6 * u, shade(color, 0.7))
        fill_rrect(ctx, sx - wdt / 2 - 0.3 * u - ow, 0.0 - ow, wdt + 0.6 * u + 2 * ow, 1.6 * u + 2 * ow, 0.7 * u, OUTLINE)
        fill_rrect(ctx, sx - wdt / 2 - 0.3 * u, 0.0, wdt + 0.6 * u, 1.6 * u, 0.7 * u, sole)
        if detail:
            # toe cap line, side stripe and sole tread
            ctx.new_path(); ctx.arc(sx, -1.0 * u, wdt * 0.36, 0.05 * PI, 0.95 * PI)
            ctx.set_line_width(max(0.5, 0.3 * u)); col(ctx, shade(color, 0.7), 0.8); ctx.stroke()
            for k in (-1, 1):
                ctx.move_to(sx + k * wdt * 0.47, -3.4 * u)
                ctx.curve_to(sx + k * wdt * 0.5, -2.2 * u, sx + k * wdt * 0.36, -1.2 * u, sx + k * wdt * 0.2, -0.9 * u)
                ctx.set_line_width(0.55 * u); col(ctx, sole if sole != color else '#e63946', 0.95); ctx.stroke()
            for k in range(6):
                xx = sx - wdt / 2 + 0.3 * u + k * (wdt - 0.6 * u) / 5
                line(ctx, xx, 1.0 * u, xx + 0.25 * u, 1.45 * u, 0.25 * u, OUTLINE, 0.55)
    ctx.restore()


HERITAGE = {          # (nose_w, lip_full, eye_h, bridge)
    None: (1.0, 1.0, 1.0, 1.0),
    'black': (1.28, 1.32, 1.0, 0.9),
    'afro_latino': (1.2, 1.25, 1.0, 0.95),
    'latino': (1.1, 1.12, 0.97, 1.0),
    'white': (0.88, 0.9, 1.0, 1.12),
    'east_asian': (1.02, 1.02, 0.72, 0.85),
    'south_asian': (1.06, 1.06, 1.0, 1.08),
    'middle_eastern': (1.02, 1.0, 1.0, 1.18),
    'pacific': (1.22, 1.22, 0.96, 0.92),
}


class Person:
    def __init__(self, skin, hair='short', hair_color='#141010', facial=None,
                 eye='#3b2314', build=1.0, female=False, lashes=False,
                 earrings=None, glasses=False, brow=1.0, lips=None, beard_color=None,
                 age=0, heritage=None, curvy=False, height=1.0, muscle=None, belly=None, bust=None, hips=None,
                 face_shape=None, eye_style=None, ear_style=None, lip_style=None, lip_finish=None):
        self.skin = skin
        self.height = height   # relative stature from the artist's real height (chibi range ~0.9-1.1)
        self.curvy = curvy   # hourglass: fuller hips/thighs/bust, small waist
        # body shape (user rule 2026-12-06), each 0..1, always clothed and modest: muscle (wide shoulders, pecs, biceps),
        # belly (round tummy), bust (fuller chest for women), hips (fuller hips/behind for women). Not given -> from build.
        self.muscle = muscle if muscle is not None else 0.0
        self.belly = belly if belly is not None else max(0.0, min(1.0, (build - 1.15) / 0.35))
        self.bust = bust if bust is not None else ((0.55 if curvy else 0.25) + max(0.0, build - 1.0) * 0.8 if female else 0.0)
        self.hips = hips if hips is not None else ((0.6 if curvy else 0.3) + max(0.0, build - 1.0) * 0.8 if female else 0.0)
        # heritage-based facial structure (subtle, never caricature): nose width, lip fullness, eye opening,
        # nose bridge length. Set from the person's publicly documented background, not guessed from looks.
        hp = HERITAGE.get(heritage, HERITAGE[None])
        self.heritage = heritage
        self.nose_w, self.lip_full, self.eye_h, self.bridge = hp
        self.hair = hair
        self.hair_color = hair_color
        self.facial = facial
        self.eye = eye
        self.build = build
        self.female = female
        self.lashes = lashes or female
        self.earrings = earrings
        self.glasses = glasses
        self.brow = brow
        self.lips = lips or mix(shade(skin, 0.72), '#9a4a50', 0.35)
        self.beard_color = beard_color or hair_color
        self.age = age
        # face / feature styles (user rule 2026-12-06): see FACE_SHAPES, MANGA_EYES, EAR_STYLES, LIP_STYLES, LIP_FINISHES
        self.face_shape, self.eye_style, self.ear_style = face_shape, eye_style, ear_style
        self.lip_style, self.lip_finish = lip_style, lip_finish


def outfit(shirt='#ffffff', pants='#1f2a44', shoes='#e63946', jacket=None, hat=None,
           chain=None, pendant=None, tag=None, watch=False, sleeves='short', dress=None,
           sole='#ffffff', stripe=None, tie=None, trunks=None, gloves=None, shirtless=False,
           collar=False, jersey=None, sock=None):
    return dict(shirt=shirt, pants=pants, shoes=shoes, jacket=jacket, hat=hat, chain=chain,
                pendant=pendant, tag=tag, watch=watch, sleeves=sleeves, dress=dress, sole=sole,
                stripe=stripe, tie=tie, trunks=trunks, gloves=gloves, shirtless=shirtless,
                collar=collar, jersey=jersey, sock=sock)




# ---------------- wardrobe: every kind of clothing + footwear, chosen by weather / setting (user rule 2026-12-06)
# New outfit keys (all optional, in an outfit dict): shorts=<colour> (knee shorts, bare shins), skirt=<colour>,
# swim=<colour> (women: two-piece = swim top + swim shorts; men: swim trunks, shirtless), coat=<colour> (long coat to
# the knees), hoodie=<colour>, puffer=<colour> (quilted jacket), raincoat=<colour> (long coat + hood up), scarf=<colour>,
# footwear='sneakers'|'leather'|'flipflops'|'sandals'|'boots_rubber'|'boots_leather'|'heels' (colour = shoes).
FOOT = {'kind': None, 'skin': '#c68642'}
_WARD_KEYS = ('shorts', 'skirt', 'sundress', 'tank', 'swim', 'coat', 'hoodie', 'puffer', 'raincoat', 'scarf', 'footwear')


def norm_outfit(O):
    """Map the new garment keys onto the engine's base outfit fields (returns a new dict)."""
    if not isinstance(O, dict) or not any(O.get(k) for k in _WARD_KEYS):
        return O
    O = dict(O)
    if O.get('skirt'):
        O['dress'] = O['skirt']
    if O.get('sundress'):
        O['dress'] = O['shirt'] = O['sundress']; O['sleeves'] = 'tank'; O['jacket'] = None
    if O.get('tank'):
        O['shirt'] = O['tank']; O['sleeves'] = 'tank'; O['jacket'] = None
    if O.get('swim'):
        O['shirtless'] = True; O['trunks'] = O['swim']; O['jacket'] = None; O['tie'] = None
    if O.get('hoodie'):
        O['shirt'] = O['hoodie']; O['sleeves'] = 'long'
        O['tex'] = dict(O.get('tex', {}), shirt='hoodie')
    if O.get('puffer'):
        O['jacket'] = O['puffer']; O['sleeves'] = 'long'
    if O.get('raincoat'):
        O['coat'] = O['raincoat']; O['hood_up'] = True; O['sleeves'] = 'long'
    if O.get('coat'):
        O['jacket'] = O['coat']; O['sleeves'] = 'long'
    if O.get('footwear') == 'heels':
        O['heels'] = True
    return O


def _hsh(s_):
    return sum(ord(c) * (i + 1) for i, c in enumerate(str(s_)))


def dress_for(O, mode, female=False, name=''):
    """Outfit for the weather / place. mode: beach | hot | rain | cold | formal. Uniforms (O['uniform']) never change.
    Adults only for swimwear; always modest, never sexualised."""
    if not isinstance(O, dict) or not mode or O.get('uniform'):
        return O
    O = dict(O); h = _hsh(name)
    pal = ['#e63946', '#2a9d8f', '#f4a261', '#457b9d', '#ffb703', '#8338ec', '#06d6a0', '#ff006e']
    c1, c2 = pal[h % len(pal)], pal[(h // 3 + 2) % len(pal)]
    if mode == 'beach':
        O.update(jacket=None, tie=None, hat=O.get('hat'), footwear='flipflops', shoes=c2, sock=None, chain=O.get('chain'))
        if female:
            if h % 2:
                O.update(swim=c1)                                   # two-piece: swim top + swim shorts
            else:
                O.update(dress=c1, shirt=c1, sleeves='tank')        # sundress
        else:
            if h % 2:
                O.update(swim=c1)                                   # swim trunks, shirtless
            else:
                O.update(shirt=c2, sleeves='tank', shorts=c1)       # tank top + board shorts
    elif mode == 'hot':
        O.update(jacket=None, sleeves=('tank' if h % 3 == 0 else 'short'), footwear=('sandals' if h % 2 else 'sneakers'))
        if female and h % 2 == 0:
            O.update(skirt=c1)
        else:
            O.update(shorts=O.get('pants') if O.get('pants') not in (None, '#111111') else c1)
    elif mode == 'rain':
        O.update(raincoat=('#ffd60a' if h % 2 else '#1d3557'), footwear='boots_rubber', shoes=('#ffd60a' if h % 2 == 0 else '#2b2d42'))
    elif mode == 'cold':
        O.update(coat=['#6f4518', '#2b2d42', '#9b2226', '#344e41'][h % 4], scarf=c1, footwear='boots_leather', shoes='#5e3b24')
        if not O.get('hat'):
            O['hat'] = ('beanie', c2)
        if h % 3 == 0:
            O.pop('coat'); O['puffer'] = c2
    elif mode == 'formal':
        O.update(footwear='leather', shoes='#2b2118', jacket=O.get('jacket') or '#1d1d2b', sleeves='long')
        if not female:
            O['tie'] = O.get('tie') or c1
    return O


def draw_footwear(ctx, fx, fy, u, fd, side, color, sole, ow, back=False):
    """Non-sneaker footwear at the ankle point. Returns True when drawn."""
    kind = FOOT.get('kind')
    if kind in (None, 'sneakers', 'heels'):
        return False
    # real material colours unless the outfit names one (O['foot_c']): rubber wellies, brown leather
    color = FOOT.get('color') or {'boots_rubber': FOOT.get('rubber') or '#2d6a4f', 'boots_leather': '#6f4518',
                                   'leather': '#3b2314'}.get(kind, color)
    sk = FOOT.get('skin', '#c68642')
    ctx.save(); ctx.translate(fx, fy + 0.6 * u)
    side_view = fd != 0 and not back
    if side_view:
        ctx.scale(fd, 1)
    L = 11 * u
    if kind in ('flipflops', 'sandals'):
        if side_view:
            fill_rrect(ctx, -0.34 * L - ow, 0.2 * u - ow, L * 1.0 + 2 * ow, 1.1 * u + 2 * ow, 0.5 * u, OUTLINE)
            fill_rrect(ctx, -0.34 * L, 0.2 * u, L * 1.0, 1.1 * u, 0.5 * u, color)                      # sole
            ctx.move_to(-0.3 * L, 0.3 * u); ctx.curve_to(-0.32 * L, -3.2 * u, 0.1 * L, -3.6 * u, 0.62 * L, 0.2 * u)
            ctx.close_path(); col(ctx, OUTLINE); ctx.set_line_width(ow * 1.2); ctx.stroke_preserve(); col(ctx, sk); ctx.fill()   # bare foot
            for k in range(3):
                fill_ellipse(ctx, 0.5 * L - k * 0.07 * L, -0.4 * u, 0.55 * u, 0.5 * u, shade(sk, 0.92))
            if kind == 'flipflops':
                line(ctx, 0.36 * L, 0.2 * u, 0.1 * L, -2.6 * u, 0.9 * u, shade(color, 0.7))         # thong strap
                line(ctx, 0.1 * L, -2.6 * u, -0.12 * L, 0.2 * u, 0.9 * u, shade(color, 0.7))
            else:
                for xx in (0.28 * L, 0.02 * L):
                    line(ctx, xx - 0.06 * L, 0.2 * u, xx + 0.04 * L, -2.6 * u, 1.3 * u, shade(color, 0.6))
                line(ctx, -0.24 * L, -2.2 * u, -0.1 * L, -3.2 * u, 1.1 * u, shade(color, 0.6))     # ankle strap
        else:
            sx = side * 0.6 * u; wdt = 6.0 * u
            fill_rrect(ctx, sx - wdt / 2 - ow, 0.2 * u - ow, wdt + 2 * ow, 1.2 * u + 2 * ow, 0.6 * u, OUTLINE)
            fill_rrect(ctx, sx - wdt / 2, 0.2 * u, wdt, 1.2 * u, 0.6 * u, color)
            fill_rrect(ctx, sx - wdt * 0.42, -3.8 * u, wdt * 0.84, 4.2 * u, 2.0 * u, sk)              # bare foot from the front
            for k in range(4):
                fill_ellipse(ctx, sx - wdt * 0.3 + k * wdt * 0.2, -0.2 * u, 0.6 * u, 0.55 * u, shade(sk, 0.9))
            if kind == 'flipflops':
                line(ctx, sx - wdt * 0.38, -1.0 * u, sx, -3.0 * u, 0.9 * u, shade(color, 0.7))
                line(ctx, sx + wdt * 0.38, -1.0 * u, sx, -3.0 * u, 0.9 * u, shade(color, 0.7))
            else:
                for yy in (-1.4 * u, -3.0 * u):
                    line(ctx, sx - wdt * 0.44, yy, sx + wdt * 0.44, yy, 1.2 * u, shade(color, 0.6))
    elif kind in ('boots_rubber', 'boots_leather'):
        shaft_h = 9.5 * u if kind == 'boots_rubber' else 8.0 * u
        if side_view:
            fill_rrect(ctx, -0.36 * L - ow, -shaft_h - ow, 0.42 * L + 2 * ow, shaft_h + 1.5 * u + 2 * ow, 1.0 * u, OUTLINE)
            fill_rrect(ctx, -0.36 * L, -shaft_h, 0.42 * L, shaft_h + 1.5 * u, 1.0 * u, color)          # shaft up the shin
            ctx.move_to(-0.36 * L, 0.6 * u); ctx.line_to(-0.36 * L, -2.6 * u); ctx.curve_to(0.2 * L, -3.6 * u, 0.62 * L, -2.0 * u, 0.66 * L, 0.6 * u)
            ctx.close_path(); col(ctx, OUTLINE); ctx.set_line_width(ow * 1.4); ctx.stroke_preserve(); col(ctx, color); ctx.fill()
            fill_rrect(ctx, -0.38 * L - ow, 0.3 * u - ow, L * 1.06 + 2 * ow, 1.7 * u + 2 * ow, 0.6 * u, OUTLINE)
            fill_rrect(ctx, -0.38 * L, 0.3 * u, L * 1.06, 1.7 * u, 0.6 * u, shade(color, 0.55) if kind == 'boots_leather' else '#2b2b2b')
            if kind == 'boots_rubber':
                line(ctx, -0.3 * L, -shaft_h + 1.5 * u, -0.3 * L, -2.0 * u, 0.9 * u, '#ffffff', 0.45)   # rubber shine
                rect(ctx, -0.36 * L, -shaft_h, 0.42 * L, 1.4 * u, shade(color, 0.8))
            else:
                for k in range(4):                                                                     # laces + stitching
                    yy = -shaft_h + 1.6 * u + k * 1.6 * u
                    line(ctx, -0.02 * L, yy, 0.04 * L, yy + 0.6 * u, 0.45 * u, '#e9d8a6', 0.9)
                fill_rrect(ctx, -0.4 * L, -0.2 * u, 0.2 * L, 2.4 * u, 0.3 * u, shade(color, 0.45))   # heel block
        else:
            sx = side * 0.6 * u; wdt = 6.0 * u
            fill_rrect(ctx, sx - wdt * 0.42 - ow, -shaft_h - ow, wdt * 0.84 + 2 * ow, shaft_h + 2 * ow, 1.2 * u, OUTLINE)
            fill_rrect(ctx, sx - wdt * 0.42, -shaft_h, wdt * 0.84, shaft_h, 1.2 * u, color)
            fill_rrect(ctx, sx - wdt / 2 - ow, -4.0 * u - ow, wdt + 2 * ow, 5.0 * u + 2 * ow, 2.4 * u, OUTLINE)
            fill_rrect(ctx, sx - wdt / 2, -4.0 * u, wdt, 5.0 * u, 2.4 * u, color)
            fill_rrect(ctx, sx - wdt / 2 - 0.3 * u, 0.0, wdt + 0.6 * u, 1.6 * u, 0.7 * u, '#2b2b2b' if kind == 'boots_rubber' else shade(color, 0.55))
            if kind == 'boots_rubber':
                line(ctx, sx - wdt * 0.25, -shaft_h + 1.2 * u, sx - wdt * 0.25, -1.5 * u, 0.9 * u, '#ffffff', 0.45)
    elif kind == 'leather':
        if side_view:
            ctx.move_to(-0.34 * L, 0.6 * u); ctx.line_to(-0.34 * L, -2.8 * u); ctx.curve_to(0.0, -3.8 * u, 0.5 * L, -2.6 * u, 0.68 * L, 0.6 * u)
            ctx.close_path(); col(ctx, OUTLINE); ctx.set_line_width(ow * 1.4); ctx.stroke_preserve(); col(ctx, color); ctx.fill()
            fill_ellipse(ctx, 0.3 * L, -1.6 * u, 0.16 * L, 0.6 * u, '#ffffff', 0.35)                    # polish shine
            line(ctx, -0.05 * L, -3.0 * u, 0.25 * L, -2.6 * u, 0.4 * u, shade(color, 0.6))              # welt / lacing line
            fill_rrect(ctx, -0.36 * L, 0.3 * u, L * 1.04, 1.0 * u, 0.4 * u, shade(color, 0.5))         # thin leather sole
            fill_rrect(ctx, -0.36 * L, 0.3 * u, 0.18 * L, 1.8 * u, 0.3 * u, shade(color, 0.45))        # heel
        else:
            sx = side * 0.6 * u; wdt = 5.8 * u
            fill_rrect(ctx, sx - wdt / 2 - ow, -3.4 * u - ow, wdt + 2 * ow, 4.4 * u + 2 * ow, 2.4 * u, OUTLINE)
            fill_rrect(ctx, sx - wdt / 2, -3.4 * u, wdt, 4.4 * u, 2.4 * u, color)
            fill_ellipse(ctx, sx - wdt * 0.12, -1.6 * u, wdt * 0.2, 0.6 * u, '#ffffff', 0.35)
            fill_rrect(ctx, sx - wdt / 2, 0.6 * u, wdt, 0.9 * u, 0.4 * u, shade(color, 0.5))
    ctx.restore()
    return True


HIPPT = {}
HEADPT = {}      # 'm' mouth, 'sh' shoulder centre (device space) of the last person drawn


def draw_garments(ctx, O, P, u, sh_y, hip_y, shw, hipw, nw, ow, t, back, LF):
    """Overlays drawn on top of the torso: long coat panels, puffer quilting, scarf, swim top."""
    if O.get('coat') and not back:
        c = O['coat']; kn = hip_y + 17 * u * LF
        for k in (-1, 1):                                   # coat skirt panels to the knees, open at the front
            poly(ctx, [(k * hipw * 0.15, hip_y - 2 * u), (k * hipw * 1.2, hip_y - 2 * u), (k * hipw * 1.45, kn), (k * hipw * 0.25, kn)], OUTLINE)
            poly(ctx, [(k * hipw * 0.18, hip_y - 1.6 * u), (k * hipw * 1.16, hip_y - 1.6 * u), (k * hipw * 1.38, kn - 0.5 * u), (k * hipw * 0.28, kn - 0.5 * u)], c)
            line(ctx, k * hipw * 0.7, hip_y + 1 * u, k * hipw * 0.85, kn - 2 * u, max(0.6, ow * 0.5), shade(c, 0.75), 0.7)
        for k in range(3):
            fill_ellipse(ctx, -hipw * 0.32, sh_y + 8 * u + k * 5 * u, 0.8 * u, 0.8 * u, shade(c, 0.55))
        rect(ctx, -hipw * 1.18, hip_y - 4 * u, hipw * 2.36, 2.2 * u, shade(c, 0.78))   # belt
    if O.get('puffer') and not back:
        c = O['puffer']
        for k in range(1, 5):                                # quilted stitch lines across the torso
            yy = sh_y + k * (hip_y - sh_y) / 5
            ctx.move_to(-shw * 1.02, yy); ctx.curve_to(-shw * 0.4, yy + 1.2 * u, shw * 0.4, yy + 1.2 * u, shw * 1.02, yy)
            ctx.set_line_width(max(0.7, ow * 0.7)); col(ctx, shade(c, 0.7), 0.85); ctx.stroke()
        line(ctx, 0, sh_y, 0, hip_y, max(0.8, ow * 0.8), shade(c, 0.6), 0.9)   # zip
    if O.get('swim') and P.female and not back:
        c = O['swim']                                          # two-piece swim top (modest bandeau + straps)
        fill_rrect(ctx, -shw * 0.86 - ow, sh_y + 5.2 * u - ow, shw * 1.72 + 2 * ow, 6.2 * u + 2 * ow, 2.4 * u, OUTLINE)
        fill_rrect(ctx, -shw * 0.86, sh_y + 5.2 * u, shw * 1.72, 6.2 * u, 2.4 * u, c)
        for k in (-1, 1):
            line(ctx, k * shw * 0.5, sh_y + 5.6 * u, k * shw * 0.42, sh_y - 1.5 * u, 0.9 * u, c)
        line(ctx, -shw * 0.7, sh_y + 7.0 * u, shw * 0.7, sh_y + 7.0 * u, 0.4 * u, '#ffffff', 0.4)
    if O.get('scarf') and not back:
        c = O['scarf']
        fill_rrect(ctx, -nw * 1.9 - ow, sh_y - 3.6 * u - ow, nw * 3.8 + 2 * ow, 4.4 * u + 2 * ow, 2 * u, OUTLINE)
        fill_rrect(ctx, -nw * 1.9, sh_y - 3.6 * u, nw * 3.8, 4.4 * u, 2 * u, c)
        sw_ = 0.6 * u * math.sin(t * 2)
        poly(ctx, [(nw * 0.6, sh_y), (nw * 1.8, sh_y), (nw * 1.9 + sw_, sh_y + 11 * u), (nw * 0.8 + sw_, sh_y + 11 * u)], c)
        for k in range(3):
            line(ctx, nw * 0.9 + k * 0.4 * u + sw_, sh_y + 11 * u, nw * 0.9 + k * 0.4 * u + sw_, sh_y + 12.5 * u, 0.4 * u, c)
        for k in range(2):
            line(ctx, -nw * 1.7, sh_y - 2.4 * u + k * 1.6 * u, nw * 1.7, sh_y - 2.4 * u + k * 1.6 * u, 0.4 * u, shade(c, 0.7), 0.6)

# ---------------------------------------------------------------- HEADGEAR (user rule 2026-12-06)
# O['hat'] = (kind, colour[, extra colour]). Original generic designs only: no team, brand or school logos.
HAT_ALIAS = {'baseball': 'cap', 'baseball_cap': 'cap', 'snapback': 'cap', 'pompom': 'beanie_pom', 'bobble': 'beanie_pom',
             'newsboy': 'flatcap', 'ivy': 'flatcap', 'mortarboard': 'gradcap', 'bike_helmet': 'helmet', 'dixie': 'sailor',
             'sun_hat': 'sunhat', 'straw': 'sunhat', 'cone_hat': 'salakot', 'scarf_wrap': 'headwrap', 'sweatband': 'headband',
             'derby': 'bowler', 'pith': 'safari', 'christmas': 'santa', 'tophat': 'top_hat', 'chef': 'chef_hat'}
HEADGEAR = ('cap', 'cap_text', 'cap_back', 'cap_tilt', 'trucker', 'visor', 'beanie', 'beanie_pom', 'beret', 'bucket',
            'fedora', 'kangol', 'flatcap', 'bowler', 'top_hat', 'cowboy', 'sunhat', 'salakot', 'safari', 'hardhat',
            'helmet', 'chef_hat', 'gradcap', 'sailor', 'police', 'santa', 'party', 'headband', 'earmuffs', 'bandana',
            'bandana_front', 'headwrap', 'hijab', 'turban', 'cat_ears', 'bunny_ears',
            'bear_ears', 'fox_ears', 'mouse_ears')


def draw_headgear(ctx, kind, hat, hcol, cx, cy, rx, ry, fo, back, t, phase, _hout, _hw):
    x2 = hat[2] if len(hat) > 2 else None
    dk, lt = shade(hcol, 0.72), shade(hcol, 1.3)

    def dome(top=1.35, base=0.42, w=1.03):
        ctx.move_to(cx - rx * w, cy - ry * base)
        ctx.curve_to(cx - rx * w, cy - ry * (top + 0.05), cx + rx * w, cy - ry * (top + 0.05), cx + rx * w, cy - ry * base)
        ctx.close_path()

    def bill(c, wide=1.0):
        if back:
            return
        ellipse(ctx, cx + fo * rx * 1.5, cy - ry * 0.44, rx * (0.95 if fo == 0 else 0.8) * wide, ry * 0.15)
        _hout(); col(ctx, c); ctx.fill()

    if kind == 'trucker':                 # foam front panel + mesh back + flat bill
        dome(); _hout(); col(ctx, hcol); ctx.fill()
        for i in range(-5, 6):
            for j in range(3):
                fill_ellipse(ctx, cx + i * rx * 0.18, cy - ry * (0.55 + j * 0.2), rx * 0.035, rx * 0.035, dk, 0.7)
        if not back:
            ctx.move_to(cx + fo * rx * 0.2 - rx * 0.62, cy - ry * 0.45)
            ctx.curve_to(cx + fo * rx * 0.2 - rx * 0.62, cy - ry * 1.38, cx + fo * rx * 0.2 + rx * 0.62, cy - ry * 1.38,
                         cx + fo * rx * 0.2 + rx * 0.62, cy - ry * 0.45)
            ctx.close_path(); _hout(0.6); col(ctx, x2 or '#ffffff'); ctx.fill()
        bill(hcol)
        fill_ellipse(ctx, cx, cy - ry * 1.3, rx * 0.1, ry * 0.05, lt)
    elif kind == 'visor':                 # sun visor: band + bill, open top (hair shows)
        if not back:
            ellipse(ctx, cx + fo * rx * 1.4, cy - ry * 0.5, rx * 1.0, ry * 0.2); _hout(); col(ctx, hcol); ctx.fill()
        ctx.move_to(cx - rx * 1.03, cy - ry * 0.42)
        ctx.curve_to(cx - rx * 0.6, cy - ry * 0.78, cx + rx * 0.6, cy - ry * 0.78, cx + rx * 1.03, cy - ry * 0.42)
        ctx.set_line_width(ry * 0.2 + _hw * 2); col(ctx, OUTLINE, 0.85); ctx.stroke_preserve()
        ctx.set_line_width(ry * 0.2); col(ctx, x2 or lt); ctx.stroke()
    elif kind == 'beret':                 # flat soft disc tilted to one side, with the little stalk
        _s = -1 if fo < 0 else 1
        ellipse(ctx, cx + _s * rx * 0.22, cy - ry * 0.88, rx * 1.18, ry * 0.42); _hout(); col(ctx, hcol); ctx.fill()
        fill_ellipse(ctx, cx + _s * rx * 0.1, cy - ry * 0.98, rx * 0.7, ry * 0.18, lt, 0.35)
        ctx.move_to(cx - rx * 0.98, cy - ry * 0.62)
        ctx.curve_to(cx - rx * 0.5, cy - ry * 0.74, cx + rx * 0.5, cy - ry * 0.74, cx + rx * 0.98, cy - ry * 0.62)
        ctx.set_line_width(ry * 0.1); col(ctx, dk); ctx.stroke()
        line(ctx, cx + _s * rx * 0.25, cy - ry * 1.28, cx + _s * rx * 0.3, cy - ry * 1.42, max(1.0, rx * 0.06), dk)
    elif kind == 'bucket':                # bucket hat: soft crown + sloping all-round brim, stitch rings
        ctx.move_to(cx - rx * 0.98, cy - ry * 0.6)
        ctx.curve_to(cx - rx * 1.2, cy - ry * 0.45, cx - rx * 1.4, cy - ry * 0.3, cx - rx * 1.42, cy - ry * 0.22)
        ctx.curve_to(cx - rx * 0.5, cy - ry * 0.12, cx + rx * 0.5, cy - ry * 0.12, cx + rx * 1.42, cy - ry * 0.22)
        ctx.curve_to(cx + rx * 1.4, cy - ry * 0.3, cx + rx * 1.2, cy - ry * 0.45, cx + rx * 0.98, cy - ry * 0.6)
        ctx.close_path(); _hout(); col(ctx, dk); ctx.fill()
        ctx.move_to(cx - rx * 0.98, cy - ry * 0.55)
        ctx.curve_to(cx - rx * 0.88, cy - ry * 1.45, cx + rx * 0.88, cy - ry * 1.45, cx + rx * 0.98, cy - ry * 0.55)
        ctx.close_path(); _hout(); col(ctx, hcol); ctx.fill()
        for k in (0.75, 0.95):
            ctx.move_to(cx - rx * 0.9, cy - ry * k)
            ctx.curve_to(cx - rx * 0.4, cy - ry * (k + 0.12), cx + rx * 0.4, cy - ry * (k + 0.12), cx + rx * 0.9, cy - ry * k)
            ctx.set_line_width(max(0.5, rx * 0.022)); ctx.set_dash([rx * 0.06, rx * 0.04]); col(ctx, lt, 0.7); ctx.stroke(); ctx.set_dash([])
    elif kind == 'flatcap':               # newsboy / ivy cap: flat crown sloping forward, short bill
        _s = -1 if fo < 0 else 1
        ctx.move_to(cx - _s * rx * 1.04, cy - ry * 0.45)
        ctx.curve_to(cx - _s * rx * 1.08, cy - ry * 1.15, cx - _s * rx * 0.2, cy - ry * 1.3, cx + _s * rx * 0.8, cy - ry * 1.05)
        ctx.curve_to(cx + _s * rx * 1.2, cy - ry * 0.9, cx + _s * rx * 1.3, cy - ry * 0.6, cx + _s * rx * 1.15, cy - ry * 0.45)
        ctx.close_path(); _hout(); col(ctx, hcol); ctx.fill()
        for i in range(5):                # tweed flecks
            fill_ellipse(ctx, cx - rx * 0.6 + i * rx * 0.3, cy - ry * (0.75 + 0.1 * (i % 2)), rx * 0.05, rx * 0.03, lt, 0.5)
        if not back:
            ellipse(ctx, cx + _s * rx * (0.7 + abs(fo) * 0.5), cy - ry * 0.47, rx * 0.65, ry * 0.1); _hout(); col(ctx, dk); ctx.fill()
    elif kind == 'bowler':                # round dome + narrow curled brim
        ellipse(ctx, cx, cy - ry * 0.55, rx * 1.3, ry * 0.15); _hout(); col(ctx, dk); ctx.fill()
        dome(top=1.45, base=0.55, w=0.88); _hout(); col(ctx, hcol); ctx.fill()
        rect(ctx, cx - rx * 0.86, cy - ry * 0.72, rx * 1.72, ry * 0.14, x2 or shade(hcol, 0.5))
        fill_ellipse(ctx, cx - rx * 0.35, cy - ry * 1.15, rx * 0.25, ry * 0.12, '#ffffff', 0.18)
    elif kind == 'top_hat':               # tall cylinder + brim + ribbon band
        ellipse(ctx, cx, cy - ry * 0.55, rx * 1.38, ry * 0.15); _hout(); col(ctx, dk); ctx.fill()
        ctx.rectangle(cx - rx * 0.78, cy - ry * 2.0, rx * 1.56, ry * 1.45); _hout(); col(ctx, hcol); ctx.fill()
        ellipse(ctx, cx, cy - ry * 2.0, rx * 0.78, ry * 0.1); _hout(); col(ctx, lt); ctx.fill()
        rect(ctx, cx - rx * 0.78, cy - ry * 0.85, rx * 1.56, ry * 0.2, x2 or '#b23a48')
        rect(ctx, cx - rx * 0.55, cy - ry * 1.9, rx * 0.12, ry * 1.0, '#ffffff', 0.15)
    elif kind == 'cowboy':                # upturned wide brim + pinched crown + band
        ctx.move_to(cx - rx * 1.85, cy - ry * 0.95)
        ctx.curve_to(cx - rx * 1.4, cy - ry * 0.3, cx + rx * 1.4, cy - ry * 0.3, cx + rx * 1.85, cy - ry * 0.95)
        ctx.curve_to(cx + rx * 1.3, cy - ry * 0.6, cx - rx * 1.3, cy - ry * 0.6, cx - rx * 1.85, cy - ry * 0.95)
        ctx.close_path(); _hout(); col(ctx, dk); ctx.fill()
        ctx.move_to(cx - rx * 0.85, cy - ry * 0.6)
        ctx.curve_to(cx - rx * 0.95, cy - ry * 1.55, cx - rx * 0.3, cy - ry * 1.45, cx, cy - ry * 1.3)
        ctx.curve_to(cx + rx * 0.3, cy - ry * 1.45, cx + rx * 0.95, cy - ry * 1.55, cx + rx * 0.85, cy - ry * 0.6)
        ctx.close_path(); _hout(); col(ctx, hcol); ctx.fill()
        rect(ctx, cx - rx * 0.86, cy - ry * 0.82, rx * 1.72, ry * 0.16, x2 or '#3d2b1f')
        line(ctx, cx, cy - ry * 1.28, cx, cy - ry * 0.95, max(0.6, rx * 0.03), dk, 0.6)
    elif kind == 'sunhat':                # wide floppy straw brim + dome + ribbon
        ctx.move_to(cx - rx * 1.9, cy - ry * 0.4)
        ctx.curve_to(cx - rx * 1.5, cy - ry * 0.95, cx + rx * 1.5, cy - ry * 0.95, cx + rx * 1.9, cy - ry * 0.4)
        ctx.curve_to(cx + rx * 1.3, cy - ry * 0.25, cx - rx * 1.3, cy - ry * 0.25, cx - rx * 1.9, cy - ry * 0.4)
        ctx.close_path(); _hout(); col(ctx, hcol); ctx.fill()
        for i in range(-6, 7):
            line(ctx, cx + i * rx * 0.13, cy - ry * 0.62, cx + i * rx * 0.28, cy - ry * 0.36, max(0.4, rx * 0.018), dk, 0.45)
        dome(top=1.4, base=0.62, w=0.85); _hout(); col(ctx, hcol); ctx.fill()
        rect(ctx, cx - rx * 0.84, cy - ry * 0.8, rx * 1.68, ry * 0.16, x2 or '#e76f51')
        if not back:
            _s = -1 if fo < 0 else 1    # ribbon bow at the side
            fill_ellipse(ctx, cx - _s * rx * 0.8, cy - ry * 0.72, rx * 0.16, ry * 0.12, x2 or '#e76f51')
    elif kind == 'salakot':               # Filipino woven cone hat with the tip knob
        _c = hcol
        ctx.move_to(cx, cy - ry * 1.62)
        ctx.curve_to(cx + rx * 0.5, cy - ry * 1.3, cx + rx * 1.4, cy - ry * 0.75, cx + rx * 1.75, cy - ry * 0.5)
        ctx.curve_to(cx + rx * 0.8, cy - ry * 0.3, cx - rx * 0.8, cy - ry * 0.3, cx - rx * 1.75, cy - ry * 0.5)
        ctx.curve_to(cx - rx * 1.4, cy - ry * 0.75, cx - rx * 0.5, cy - ry * 1.3, cx, cy - ry * 1.62)
        ctx.close_path(); _hout(); col(ctx, _c); ctx.fill()
        for i in range(-6, 7):            # weave spokes
            line(ctx, cx, cy - ry * 1.58, cx + i * rx * 0.27, cy - ry * (0.37 + 0.004 * i * i), max(0.4, rx * 0.02), shade(_c, 0.7), 0.55)
        for k in (0.75, 1.05, 1.32):
            ctx.move_to(cx - rx * (1.62 - k * 0.95), cy - ry * (k - 0.2))
            ctx.curve_to(cx - rx * 0.3, cy - ry * (k - 0.32), cx + rx * 0.3, cy - ry * (k - 0.32), cx + rx * (1.62 - k * 0.95), cy - ry * (k - 0.2))
            ctx.set_line_width(max(0.4, rx * 0.02)); col(ctx, shade(_c, 0.7), 0.45); ctx.stroke()
        fill_ellipse(ctx, cx, cy - ry * 1.62, rx * 0.12, ry * 0.08, x2 or shade(_c, 0.55))
    elif kind == 'safari':                # pith helmet: tall dome + all-round brim + band
        ellipse(ctx, cx, cy - ry * 0.48, rx * 1.4, ry * 0.2); _hout(); col(ctx, dk); ctx.fill()
        dome(top=1.6, base=0.5, w=0.95); _hout(); col(ctx, hcol); ctx.fill()
        rect(ctx, cx - rx * 0.93, cy - ry * 0.72, rx * 1.86, ry * 0.15, x2 or shade(hcol, 0.55))
        fill_ellipse(ctx, cx, cy - ry * 1.55, rx * 0.12, ry * 0.07, dk)
    elif kind == 'hardhat':               # construction helmet: shiny dome, centre ridge, short brim
        ellipse(ctx, cx, cy - ry * 0.48, rx * 1.25, ry * 0.13); _hout(); col(ctx, dk); ctx.fill()
        dome(top=1.5, base=0.5, w=1.05); _hout(); col(ctx, hcol); ctx.fill()
        ctx.move_to(cx, cy - ry * 1.5); ctx.line_to(cx, cy - ry * 0.55)
        ctx.set_line_width(rx * 0.16); col(ctx, lt); ctx.stroke()
        fill_ellipse(ctx, cx - rx * 0.45, cy - ry * 1.1, rx * 0.22, ry * 0.18, '#ffffff', 0.35)
    elif kind == 'helmet':                # bike helmet: long vented shell + chin strap
        ctx.move_to(cx - rx * 1.08, cy - ry * 0.35)
        ctx.curve_to(cx - rx * 1.15, cy - ry * 1.5, cx + rx * 1.15, cy - ry * 1.5, cx + rx * 1.12, cy - ry * 0.35)
        ctx.close_path(); _hout(); col(ctx, hcol); ctx.fill()
        for i in (-2, -1, 0, 1, 2):
            fill_rrect(ctx, cx + i * rx * 0.36 - rx * 0.08, cy - ry * 1.18, rx * 0.16, ry * 0.42, rx * 0.06, '#1b1b1b', 0.75)
        rect(ctx, cx - rx * 1.08, cy - ry * 0.5, rx * 2.16, ry * 0.12, x2 or dk)
        for k in (-1, 1):
            line(ctx, cx + k * rx * 0.95, cy - ry * 0.4, cx + k * rx * 0.55, cy + ry * 0.85, max(0.8, rx * 0.04), '#2b2b2b', 0.8)
    elif kind == 'chef_hat':              # tall puffy toque
        for (dx, dy, r) in ((-0.55, 1.55, 0.5), (0.55, 1.55, 0.5), (0.0, 1.85, 0.55), (-0.3, 1.25, 0.45), (0.3, 1.25, 0.45)):
            ellipse(ctx, cx + dx * rx, cy - dy * ry, r * rx, r * rx); _hout(0.6); col(ctx, hcol); ctx.fill()
        fill_rrect(ctx, cx - rx * 0.9, cy - ry * 0.95, rx * 1.8, ry * 0.45, rx * 0.12, OUTLINE, 0.8)
        fill_rrect(ctx, cx - rx * 0.88, cy - ry * 0.93, rx * 1.76, ry * 0.41, rx * 0.1, shade(hcol, 0.93))
        for i in (-1, 0, 1):
            line(ctx, cx + i * rx * 0.4, cy - ry * 1.05, cx + i * rx * 0.45, cy - ry * 1.6, max(0.5, rx * 0.02), '#c9d2dc', 0.7)
    elif kind == 'gradcap':               # mortarboard + swinging tassel (generic, no school crest)
        dome(top=1.15, base=0.45, w=1.0); _hout(); col(ctx, hcol); ctx.fill()
        ctx.move_to(cx - rx * 1.45, cy - ry * 1.08); ctx.line_to(cx, cy - ry * 1.32)
        ctx.line_to(cx + rx * 1.45, cy - ry * 1.08); ctx.line_to(cx, cy - ry * 0.86); ctx.close_path()
        _hout(); col(ctx, shade(hcol, 1.15)); ctx.fill()
        fill_ellipse(ctx, cx, cy - ry * 1.09, rx * 0.08, rx * 0.08, x2 or '#f2c14e')
        sw = math.sin(t * 2.2 + phase) * 0.08
        tx, ty = cx + rx * (1.15 + sw), cy - ry * 0.55
        line(ctx, cx, cy - ry * 1.09, cx + rx * 1.1, cy - ry * 1.05, max(0.7, rx * 0.03), x2 or '#f2c14e')
        line(ctx, cx + rx * 1.1, cy - ry * 1.05, tx, ty, max(0.7, rx * 0.03), x2 or '#f2c14e')
        fill_rrect(ctx, tx - rx * 0.07, ty, rx * 0.14, ry * 0.3, rx * 0.04, x2 or '#f2c14e')
    elif kind == 'sailor':                # white dixie cup with a rolled brim
        dome(top=1.3, base=0.6, w=0.95); _hout(); col(ctx, hcol); ctx.fill()
        fill_rrect(ctx, cx - rx * 1.08, cy - ry * 0.72, rx * 2.16, ry * 0.3, ry * 0.14, OUTLINE, 0.8)
        fill_rrect(ctx, cx - rx * 1.06, cy - ry * 0.7, rx * 2.12, ry * 0.26, ry * 0.12, shade(hcol, 0.92))
        if x2:
            rect(ctx, cx - rx * 0.93, cy - ry * 0.8, rx * 1.86, ry * 0.07, x2)
    elif kind == 'santa':                 # red floppy hat, white fur trim, pom-pom flopping to the side
        _s = -1 if fo < 0 else 1
        sw = math.sin(t * 2.0 + phase) * 0.1
        ctx.move_to(cx - rx * 1.02, cy - ry * 0.55)
        ctx.curve_to(cx - rx * 0.8, cy - ry * 1.6, cx + _s * rx * 0.6, cy - ry * 1.75, cx + _s * rx * (1.35 + sw), cy - ry * 1.05)
        ctx.curve_to(cx + _s * rx * 0.9, cy - ry * 1.25, cx + rx * 0.9, cy - ry * 1.0, cx + rx * 1.02, cy - ry * 0.55)
        ctx.close_path(); _hout(); col(ctx, hcol); ctx.fill()
        fill_rrect(ctx, cx - rx * 1.12, cy - ry * 0.72, rx * 2.24, ry * 0.32, ry * 0.15, OUTLINE, 0.8)
        fill_rrect(ctx, cx - rx * 1.1, cy - ry * 0.7, rx * 2.2, ry * 0.28, ry * 0.13, '#ffffff')
        fill_ellipse(ctx, cx + _s * rx * (1.35 + sw), cy - ry * 1.05, rx * 0.22, rx * 0.22, '#ffffff')
    elif kind == 'party':                 # striped party cone + pom, tilted
        _s = -1 if fo < 0 else 1
        ax, ay = cx + _s * rx * 0.3, cy - ry * 1.85
        ctx.move_to(ax, ay); ctx.line_to(cx + _s * rx * 0.8, cy - ry * 0.62); ctx.line_to(cx - _s * rx * 0.3, cy - ry * 0.72)
        ctx.close_path(); _hout(); col(ctx, hcol); ctx.fill()
        for k in (0.35, 0.6, 0.82):
            line(ctx, ax + (cx - _s * rx * 0.3 - ax) * k, ay + (cy - ry * 0.72 - ay) * k,
                 ax + (cx + _s * rx * 0.8 - ax) * k, ay + (cy - ry * 0.62 - ay) * k, rx * 0.08, x2 or '#ffffff', 0.85)
        fill_ellipse(ctx, ax, ay, rx * 0.16, rx * 0.16, x2 or '#ffd166')
    elif kind == 'headband':              # sporty sweatband across the forehead
        ctx.move_to(cx - rx * 1.03, cy - ry * 0.42)
        ctx.curve_to(cx - rx * 0.6, cy - ry * 0.8, cx + rx * 0.6, cy - ry * 0.8, cx + rx * 1.03, cy - ry * 0.42)
        ctx.set_line_width(ry * 0.22 + _hw * 2); col(ctx, OUTLINE, 0.85); ctx.stroke_preserve()
        ctx.set_line_width(ry * 0.22); col(ctx, hcol); ctx.stroke_preserve()
        ctx.set_line_width(ry * 0.05); col(ctx, x2 or '#ffffff', 0.9); ctx.stroke()
    elif kind == 'earmuffs':              # band over the top + fluffy muffs on the ears
        ctx.arc(cx, cy - ry * 0.05, rx * 1.05, math.pi * 1.05, math.pi * 1.95)
        ctx.set_line_width(rx * 0.12 + _hw * 2); col(ctx, OUTLINE, 0.85); ctx.stroke_preserve()
        ctx.set_line_width(rx * 0.12); col(ctx, x2 or '#555b66'); ctx.stroke()
        for k in (-1, 1):
            if back or abs(fo) < 0.5 or k * fo < 0 or True:
                fill_ellipse(ctx, cx + k * rx * 1.0, cy + ry * 0.02, rx * 0.34 + _hw, rx * 0.36 + _hw, OUTLINE, 0.85)
                fill_ellipse(ctx, cx + k * rx * 1.0, cy + ry * 0.02, rx * 0.34, rx * 0.36, hcol)
                fill_ellipse(ctx, cx + k * rx * 0.95, cy - ry * 0.05, rx * 0.15, rx * 0.12, '#ffffff', 0.35)
    elif kind == 'headwrap':              # wrapped fabric with a front knot
        dome(top=1.55, base=0.4, w=1.08); _hout(); col(ctx, hcol); ctx.fill()
        for k in (0.6, 0.85, 1.1):
            ctx.move_to(cx - rx * 1.0, cy - ry * (k - 0.1))
            ctx.curve_to(cx - rx * 0.3, cy - ry * (k + 0.35), cx + rx * 0.3, cy - ry * (k + 0.1), cx + rx * 1.0, cy - ry * (k + 0.2))
            ctx.set_line_width(max(0.6, rx * 0.03)); col(ctx, dk, 0.7); ctx.stroke()
        if not back:
            fill_ellipse(ctx, cx + fo * rx * 0.3 - rx * 0.2, cy - ry * 1.45, rx * 0.3, ry * 0.2, x2 or lt)
            fill_ellipse(ctx, cx + fo * rx * 0.3 + rx * 0.2, cy - ry * 1.45, rx * 0.3, ry * 0.2, x2 or lt)
            fill_ellipse(ctx, cx + fo * rx * 0.3, cy - ry * 1.42, rx * 0.14, ry * 0.14, dk)
    elif kind == 'hijab':                 # respectful headscarf: covers hair and neck, face open
        ctx.save()
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        ctx.move_to(cx - rx * 1.12, cy + ry * 1.45)
        ctx.curve_to(cx - rx * 1.35, cy - ry * 0.2, cx - rx * 1.15, cy - ry * 1.3, cx, cy - ry * 1.28)
        ctx.curve_to(cx + rx * 1.15, cy - ry * 1.3, cx + rx * 1.35, cy - ry * 0.2, cx + rx * 1.12, cy + ry * 1.45)
        ctx.close_path()
        if not back:
            ctx.new_sub_path(); ellipse(ctx, cx + fo * rx * 0.18, cy + ry * 0.27, rx * 0.8, ry * 0.74)
        _hout(); col(ctx, hcol); ctx.fill()
        ctx.restore()
        for k in (-1, 1):
            ctx.move_to(cx + k * rx * 0.95, cy - ry * 0.6)
            ctx.curve_to(cx + k * rx * 1.15, cy + ry * 0.2, cx + k * rx * 1.0, cy + ry * 0.9, cx + k * rx * 0.85, cy + ry * 1.35)
            ctx.set_line_width(max(0.6, rx * 0.03)); col(ctx, dk, 0.6); ctx.stroke()
    elif kind in ('cat_ears', 'bunny_ears', 'bear_ears', 'fox_ears', 'mouse_ears'):
        # cute costume headband with animal ears (kawaii accessory, not real anatomy)
        inner = x2 or '#ffb6c8'
        ctx.move_to(cx - rx * 1.0, cy - ry * 0.35)
        ctx.curve_to(cx - rx * 0.9, cy - ry * 1.25, cx + rx * 0.9, cy - ry * 1.25, cx + rx * 1.0, cy - ry * 0.35)
        ctx.set_line_width(ry * 0.09 + _hw * 2); col(ctx, OUTLINE, 0.85); ctx.stroke_preserve()
        ctx.set_line_width(ry * 0.09); col(ctx, dk); ctx.stroke()
        for k in (-1, 1):
            bx, by = cx + k * rx * 0.55, cy - ry * 0.95
            if kind in ('cat_ears', 'fox_ears'):
                L = 0.55 if kind == 'fox_ears' else 0.45
                for c_, f in ((hcol, 1.0), (inner, 0.55)):
                    ctx.move_to(bx - k * rx * 0.3 * f, by + ry * 0.05)
                    ctx.line_to(bx + k * rx * 0.12 * f, by - ry * L * f - ry * 0.05 * (1 - f))
                    ctx.line_to(bx + k * rx * 0.3 * f, by + ry * 0.05)
                    ctx.close_path()
                    if f == 1.0:
                        _hout(); col(ctx, c_); ctx.fill()
                    else:
                        col(ctx, c_); ctx.fill()
                if kind == 'fox_ears':
                    fill_ellipse(ctx, bx + k * rx * 0.12, by - ry * 0.5, rx * 0.06, ry * 0.05, '#ffffff')
            elif kind == 'bunny_ears':
                sw = math.sin(t * 2 + phase + k) * 0.04
                ctx.save(); ctx.translate(bx, by); ctx.rotate(k * (0.18 + sw))
                ellipse(ctx, 0, -ry * 0.45, rx * 0.2, ry * 0.5); _hout(); col(ctx, hcol); ctx.fill()
                fill_ellipse(ctx, 0, -ry * 0.45, rx * 0.1, ry * 0.36, inner); ctx.restore()
            else:      # bear / mouse: round ears
                r_ = 0.3 if kind == 'bear_ears' else 0.38
                ellipse(ctx, bx + k * rx * 0.05, by - ry * 0.12, rx * r_, rx * r_); _hout(); col(ctx, hcol); ctx.fill()
                fill_ellipse(ctx, bx + k * rx * 0.05, by - ry * 0.12, rx * r_ * 0.55, rx * r_ * 0.55, inner)
    elif kind == 'turban':                # wrapped turban: layered folds rising to a peak
        ctx.move_to(cx - rx * 1.1, cy - ry * 0.35)
        ctx.curve_to(cx - rx * 1.25, cy - ry * 1.5, cx - rx * 0.2, cy - ry * 1.75, cx, cy - ry * 1.6)
        ctx.curve_to(cx + rx * 0.2, cy - ry * 1.75, cx + rx * 1.25, cy - ry * 1.5, cx + rx * 1.1, cy - ry * 0.35)
        ctx.close_path(); _hout(); col(ctx, hcol); ctx.fill()
        for k in (0.6, 0.9, 1.2):
            for sg in (-1, 1):
                ctx.move_to(cx + sg * rx * 1.05, cy - ry * k)
                ctx.curve_to(cx + sg * rx * 0.6, cy - ry * (k + 0.25), cx + sg * rx * 0.15, cy - ry * (k + 0.4), cx - sg * rx * 0.1, cy - ry * (k + 0.5))
                ctx.set_line_width(max(0.6, rx * 0.03)); col(ctx, dk, 0.65); ctx.stroke()


# ---------------------------------------------------------------- HAIRSTYLES (user rule 2026-12-06)
# P.hair = one of the classic styles (bald short fade gray_short buzz edgeup waves cornrows curly afro jheri sidepart
# pixie bun ponytail long long_bangs long_sidepart waves_long locs braids_long) or one below.
# style -> (base crown drawn by draw_head, hairline height or None)
HAIR_BASE = {
    # men / unisex short
    'crew_cut': ('buzz', 0.46), 'caesar': ('buzz', 0.36), 'undercut': ('fade', 0.5), 'pompadour': ('fade', 0.46),
    'quiff': ('fade', 0.44), 'mohawk': ('bald', None), 'faux_hawk': ('fade', 0.46), 'slick_back': ('short', 0.5),
    'curtains': ('short', 0.5), 'spiky': ('short', 0.44), 'twists': ('short', 0.48), 'flat_top': ('fade', 0.42),
    'high_top': ('fade', 0.42), 'curly_top': ('fade', 0.46), 'comb_over': ('sidepart', 0.5), 'bowl_cut': ('short', 0.3),
    'receding': ('short', 0.72), 'man_bun': ('short', 0.42), 'top_knot': ('fade', 0.42), 'mullet': ('short', 0.44),
    'locs_up': ('short', 0.48), 'wolf_cut': ('short', 0.36),
    # women / unisex longer
    'bob': ('short', 0.4), 'bob_bangs': ('short', 0.3), 'wavy_bob': ('short', 0.42), 'lob': ('short', 0.42),
    'long_middle': ('short', 0.5), 'half_up': ('short', 0.46), 'hime': ('short', 0.3), 'shag': ('short', 0.34),
    'curly_long': ('curly', 0.48), 'pigtails': ('short', 0.46), 'two_braids': ('short', 0.46),
    'side_braid': ('sidepart', 0.46), 'high_ponytail': ('short', 0.42), 'space_buns': ('short', 0.46),
    'afro_puffs': ('short', 0.48), 'bantu_knots': ('cornrows', 0.5), 'messy_bun': ('short', 0.44),
    'beehive': ('short', 0.42), 'finger_waves': ('short', 0.4), 'curtain_bangs_long': ('short', 0.36),
}
HAIRSTYLES = ('bald', 'short', 'fade', 'gray_short', 'buzz', 'edgeup', 'waves', 'cornrows', 'curly', 'afro', 'jheri',
              'sidepart', 'pixie', 'bun', 'ponytail', 'long', 'long_bangs', 'long_sidepart', 'waves_long', 'locs',
              'braids_long') + tuple(HAIR_BASE)


def _hfill(ctx, c, rx, a=0.85):
    ctx.set_source_rgb(*hx(c)); ctx.fill_preserve()
    ctx.set_line_width(max(0.8, rx * 0.03)); col(ctx, OUTLINE, a); ctx.stroke()


def _braid(ctx, x0, y0, x1, y1, w, c, rx, n=6):
    # a plait: overlapping slanted ovals down a line, tie at the end
    for i in range(n):
        f = (i + 0.5) / n
        x, y = x0 + (x1 - x0) * f, y0 + (y1 - y0) * f
        ctx.save(); ctx.translate(x, y); ctx.rotate(0.5 if i % 2 else -0.5)
        ellipse(ctx, 0, 0, w * 0.62, w * 0.42); _hfill(ctx, c, rx, 0.6); ctx.restore()
    fill_ellipse(ctx, x1, y1 + w * 0.1, w * 0.3, w * 0.2, '#e63946')
    ctx.move_to(x1 - w * 0.3, y1 + w * 0.2); ctx.line_to(x1, y1 + w * 0.9); ctx.line_to(x1 + w * 0.3, y1 + w * 0.2); ctx.close_path()
    _hfill(ctx, c, rx, 0.6)


def _bangs(ctx, c, cx, cy, rx, ry, fo, low=0.28):
    ctx.move_to(cx - rx * 0.92, cy - ry * 0.12)
    for k in range(9):
        xx = cx - rx * 0.92 + (k + 0.5) * rx * 1.84 / 9 + fo * rx * 0.3
        ctx.line_to(xx, cy - ry * (low + 0.05 * (k % 2)))
    ctx.line_to(cx + rx * 0.92, cy - ry * 0.12); ctx.line_to(cx + rx * 0.92, cy - ry * 0.85)
    ctx.line_to(cx - rx * 0.92, cy - ry * 0.85); ctx.close_path(); col(ctx, c); ctx.fill()


def _curtain(ctx, c, cx, cy, rx, ry, fo, low=0.15):
    px = cx + fo * rx * 0.3
    for k in (-1, 1):
        ctx.move_to(px, cy - ry * 0.95)
        ctx.curve_to(px + k * rx * 0.25, cy - ry * 0.55, px + k * rx * 0.6, cy - ry * 0.45, cx + k * rx * 0.98, cy - ry * low)
        ctx.line_to(cx + k * rx * 1.02, cy - ry * 0.7)
        ctx.curve_to(cx + k * rx * 0.6, cy - ry * 1.0, px + k * rx * 0.2, cy - ry * 1.0, px, cy - ry * 0.95)
        ctx.close_path(); col(ctx, c); ctx.fill()


def _sides(ctx, c, cx, cy, rx, ry, bottom, w=0.46, jag=False):
    # face-framing side locks from the temple down to `bottom` (in ry units below the centre)
    for k in (-1, 1):
        x0 = cx + k * rx * 0.98
        ctx.move_to(x0 - k * rx * w * 0.5, cy - ry * 0.5)
        ctx.line_to(x0 - k * rx * w * 0.55, cy + ry * bottom * 0.9)
        if jag:
            for j in range(3):
                ctx.line_to(x0 - k * rx * (w * 0.4 - j * w * 0.35), cy + ry * (bottom + (0.12 if j % 2 == 0 else 0)))
        else:
            ctx.curve_to(x0 - k * rx * w * 0.5, cy + ry * (bottom + 0.12), x0 + k * rx * w * 0.5, cy + ry * (bottom + 0.12),
                         x0 + k * rx * w * 0.55, cy + ry * bottom * 0.9)
        ctx.line_to(x0 + k * rx * w * 0.5, cy - ry * 0.3)
        ctx.close_path(); _hfill(ctx, c, rx, 0.5)


def hair_behind(ctx, h, c, cx, cy, rx, ry, t, phase):
    sw = math.sin(t * 2.2 + phase) * rx * 0.05
    if h in ('bob', 'bob_bangs', 'wavy_bob'):
        rrect(ctx, cx - rx * 1.14, cy - ry * 0.6, rx * 2.28, ry * 1.3, rx * 0.45); _hfill(ctx, c, rx)
    elif h in ('lob', 'shag', 'wolf_cut', 'mullet'):
        bot = {'lob': 1.3, 'shag': 1.35, 'wolf_cut': 1.2, 'mullet': 1.25}[h]
        w = 0.95 if h == 'mullet' else 1.18
        ctx.move_to(cx - rx * w, cy - ry * 0.6); ctx.line_to(cx - rx * w - sw, cy + ry * bot)
        n = 8
        for j in range(n + 1):
            ctx.line_to(cx - rx * w + j * rx * 2 * w / n + sw, cy + ry * (bot - (0.18 if j % 2 else 0) * (h != 'lob')))
        ctx.line_to(cx + rx * w, cy - ry * 0.6); ctx.close_path(); _hfill(ctx, c, rx)
    elif h in ('long_middle', 'half_up', 'hime', 'curtain_bangs_long'):
        rrect(ctx, cx - rx * 1.2, cy - ry * 0.6, rx * 2.4, ry * 2.75, rx * 0.8); _hfill(ctx, c, rx)
        for k in range(5):
            xx = cx - rx * 0.9 + k * rx * 0.45
            line(ctx, xx, cy + ry * 0.9, xx + sw, cy + ry * 2.0, max(0.5, rx * 0.02), shade(c, 1.6), 0.35)
    elif h == 'curly_long':
        for j in range(6):
            for k in (-1, 1):
                for m in range(3):
                    fill_ellipse(ctx, cx + k * rx * (0.75 + m * 0.28) + sw * (j % 2), cy - ry * 0.3 + j * ry * 0.42, rx * 0.34, rx * 0.3, c)
        fill_ellipse(ctx, cx, cy + ry * 0.7, rx * 1.2, ry * 1.4, c)
    elif h == 'high_ponytail':
        ctx.move_to(cx + rx * 0.15, cy - ry * 1.05)
        ctx.curve_to(cx + rx * 1.3 + sw, cy - ry * 1.4, cx + rx * 1.75 + sw, cy - ry * 0.3, cx + rx * 1.35 + sw * 2, cy + ry * 1.1)
        ctx.curve_to(cx + rx * 1.25 + sw, cy + ry * 0.2, cx + rx * 1.05, cy - ry * 0.6, cx + rx * 0.25, cy - ry * 0.7)
        ctx.close_path(); _hfill(ctx, c, rx)
    elif h == 'pigtails':
        for k in (-1, 1):
            ctx.move_to(cx + k * rx * 0.95, cy - ry * 0.55)
            ctx.curve_to(cx + k * rx * 1.75, cy - ry * 0.5, cx + k * rx * 1.7 + sw, cy + ry * 0.6, cx + k * rx * 1.45 + sw, cy + ry * 1.25)
            ctx.curve_to(cx + k * rx * 1.3 + sw, cy + ry * 0.6, cx + k * rx * 1.25, cy - ry * 0.05, cx + k * rx * 0.95, cy - ry * 0.15)
            ctx.close_path(); _hfill(ctx, c, rx)


def hair_front(ctx, h, c, cx, cy, rx, ry, fo, t, phase, back, u, skin):
    lt, dk = shade(c, 1.6), shade(c, 0.7)
    sw = math.sin(t * 2.2 + phase) * rx * 0.05
    if h in ('undercut', 'pompadour', 'quiff'):
        # long top swept up and back; shaved sides show from the base fade
        tall = {'undercut': 0.25, 'pompadour': 0.5, 'quiff': 0.4}[h]
        ctx.move_to(cx - rx * 0.85, cy - ry * 0.45)
        ctx.curve_to(cx - rx * 0.9, cy - ry * (1.05 + tall), cx + fo * rx * 0.3 + rx * 0.2, cy - ry * (1.25 + tall),
                     cx + rx * 0.7 + fo * rx * 0.3, cy - ry * (0.95 + tall * 0.6))
        ctx.curve_to(cx + rx * 0.95, cy - ry * 0.8, cx + rx * 0.9, cy - ry * 0.55, cx + rx * 0.85, cy - ry * 0.45)
        ctx.close_path(); _hfill(ctx, c, rx)
        for j in range(3):
            ctx.move_to(cx - rx * 0.6 + j * rx * 0.2, cy - ry * 0.55)
            ctx.curve_to(cx - rx * 0.6 + j * rx * 0.2, cy - ry * (1.0 + tall), cx + rx * 0.2 + j * rx * 0.15, cy - ry * (1.1 + tall),
                         cx + rx * 0.55, cy - ry * (0.9 + tall * 0.5))
            ctx.set_line_width(max(0.6, rx * 0.03)); col(ctx, lt, 0.45); ctx.stroke()
    elif h in ('mohawk', 'faux_hawk'):
        hgt = 0.75 if h == 'mohawk' else 0.35
        ctx.move_to(cx - rx * 0.28, cy - ry * 0.6)
        for j in range(7):
            f = j / 6.0
            ctx.line_to(cx - rx * 0.28 + f * rx * 0.56 - rx * 0.06, cy - ry * (0.95 + hgt * (1 - abs(f - 0.4))))
            ctx.line_to(cx - rx * 0.28 + f * rx * 0.56 + rx * 0.04, cy - ry * 0.95)
        ctx.line_to(cx + rx * 0.28, cy - ry * 0.6); ctx.close_path(); _hfill(ctx, c, rx)
    elif h == 'slick_back':
        for j in range(5):
            x0 = cx - rx * 0.6 + j * rx * 0.3
            ctx.move_to(x0, cy - ry * 0.52); ctx.curve_to(x0, cy - ry * 0.8, x0 * 0.6 + cx * 0.4, cy - ry * 0.98, cx + (x0 - cx) * 0.4, cy - ry * 1.02)
            ctx.set_line_width(max(0.6, rx * 0.03)); col(ctx, lt, 0.5); ctx.stroke()
        fill_ellipse(ctx, cx - rx * 0.3, cy - ry * 0.8, rx * 0.3, ry * 0.08, '#ffffff', 0.25)
    elif h in ('curtains', 'curtain_bangs_long'):
        _curtain(ctx, c, cx, cy, rx, ry, fo, 0.1 if h == 'curtains' else 0.0)
        if h == 'curtain_bangs_long':
            _sides(ctx, c, cx, cy, rx, ry, 2.0)
    elif h == 'spiky':
        ctx.move_to(cx - rx * 1.0, cy - ry * 0.4)
        for j in range(9):
            a = math.pi * (1.05 + j * 0.9 / 8)
            ctx.line_to(cx + math.cos(a) * rx * 1.25, cy - ry * 0.25 + math.sin(a) * ry * 1.05)
            a2 = a + 0.05
            ctx.line_to(cx + math.cos(a2 + 0.06) * rx * 0.9, cy - ry * 0.25 + math.sin(a2 + 0.06) * ry * 0.8)
        ctx.line_to(cx + rx * 1.0, cy - ry * 0.4); ctx.close_path(); _hfill(ctx, c, rx)
    elif h == 'twists':
        for i in range(9):
            x = cx - rx * 0.85 + i * rx * 0.21
            top = cy - ry * (0.95 + 0.25 * (1 - abs(i - 4) / 4.0))
            for j in range(4):
                fill_ellipse(ctx, x + (rx * 0.03 if j % 2 else -rx * 0.03), top + j * ry * 0.13, rx * 0.11, ry * 0.08, c)
                fill_ellipse(ctx, x, top + j * ry * 0.13 - ry * 0.02, rx * 0.04, ry * 0.02, lt, 0.5)
    elif h in ('flat_top', 'high_top'):
        hgt = 0.35 if h == 'flat_top' else 0.75
        ctx.move_to(cx - rx * 0.88, cy - ry * 0.5); ctx.line_to(cx - rx * 0.86, cy - ry * (0.95 + hgt))
        ctx.line_to(cx + rx * 0.86, cy - ry * (0.95 + hgt)); ctx.line_to(cx + rx * 0.88, cy - ry * 0.5); ctx.close_path()
        _hfill(ctx, c, rx)
        rng_ = random.Random(3)
        for k in range(30):
            fill_ellipse(ctx, cx + rng_.uniform(-0.8, 0.8) * rx, cy - ry * rng_.uniform(0.6, 0.9 + hgt), rx * 0.03, rx * 0.03, lt, 0.4)
    elif h == 'curly_top':
        for i in range(6):
            for j in range(2):
                fill_ellipse(ctx, cx - rx * 0.7 + i * rx * 0.28 + j * rx * 0.12, cy - ry * (0.95 + j * 0.2), rx * 0.22, ry * 0.17, c)
                fill_ellipse(ctx, cx - rx * 0.72 + i * rx * 0.28 + j * rx * 0.12, cy - ry * (1.0 + j * 0.2), rx * 0.06, ry * 0.04, lt, 0.5)
    elif h == 'bowl_cut':
        ctx.move_to(cx - rx * 1.05, cy - ry * 0.05)
        ctx.curve_to(cx - rx * 1.15, cy - ry * 1.25, cx + rx * 1.15, cy - ry * 1.25, cx + rx * 1.05, cy - ry * 0.05)
        ctx.line_to(cx + rx * 0.85, cy - ry * 0.05); ctx.line_to(cx + rx * 0.8, cy - ry * 0.3)
        ctx.line_to(cx - rx * 0.8, cy - ry * 0.3); ctx.line_to(cx - rx * 0.85, cy - ry * 0.05); ctx.close_path(); _hfill(ctx, c, rx)
    elif h == 'receding':
        fill_ellipse(ctx, cx - rx * 0.25, cy - ry * 0.68, rx * 0.3, ry * 0.07, '#ffffff', 0.18)   # forehead shine; hairline set by base
    elif h in ('man_bun', 'top_knot', 'messy_bun', 'beehive', 'half_up', 'locs_up'):
        if h == 'beehive':
            ellipse(ctx, cx, cy - ry * 1.05, rx * 0.9, ry * 0.65); _hfill(ctx, c, rx)
            ctx.arc(cx, cy - ry * 1.05, rx * 0.55, math.pi * 1.1, math.pi * 1.7)
            ctx.set_line_width(max(0.6, rx * 0.03)); col(ctx, lt, 0.5); ctx.stroke()
        elif h == 'locs_up':
            for i in range(-4, 5):
                line(ctx, cx + i * rx * 0.12, cy - ry * 0.95, cx + i * rx * 0.28 + sw, cy - ry * (1.55 - 0.03 * abs(i)), rx * 0.11, c)
            fill_rrect(ctx, cx - rx * 0.32, cy - ry * 1.08, rx * 0.64, ry * 0.12, ry * 0.05, '#e9c46a')
        else:
            r_ = {'man_bun': 0.3, 'top_knot': 0.22, 'messy_bun': 0.4, 'half_up': 0.26}[h]
            yy = cy - ry * (1.02 + r_ * 0.6)
            ellipse(ctx, cx, yy, rx * r_, rx * r_ * 0.85); _hfill(ctx, c, rx)
            ctx.arc(cx, yy, rx * r_ * 0.55, 0.3, 3.6); ctx.set_line_width(max(0.6, rx * 0.025)); col(ctx, dk, 0.6); ctx.stroke()
            if h == 'messy_bun':
                for a_ in (0.4, 1.4, 2.4, 3.6, 5.0):
                    ctx.move_to(cx + math.cos(a_) * rx * 0.3, yy + math.sin(a_) * rx * 0.3)
                    ctx.curve_to(cx + math.cos(a_) * rx * 0.5, yy + math.sin(a_) * rx * 0.55, cx + math.cos(a_ + 0.4) * rx * 0.6,
                                 yy + math.sin(a_ + 0.4) * rx * 0.5, cx + math.cos(a_ + 0.6) * rx * 0.55, yy + math.sin(a_ + 0.6) * rx * 0.62)
                    ctx.set_line_width(max(0.6, rx * 0.03)); col(ctx, c); ctx.stroke()
                for k in (-1, 1):   # loose strands by the face
                    line(ctx, cx + k * rx * 0.85, cy - ry * 0.45, cx + k * rx * 0.92 + sw, cy + ry * 0.35, max(0.7, rx * 0.035), c)
    elif h in ('bob', 'bob_bangs', 'wavy_bob'):
        if h == 'bob_bangs':
            _bangs(ctx, c, cx, cy, rx, ry, fo)
        _sides(ctx, c, cx, cy, rx, ry, 0.62, 0.5)
        if h == 'wavy_bob':
            for k in (-1, 1):
                for j in range(3):
                    ctx.arc(cx + k * rx * 0.98, cy - ry * 0.2 + j * ry * 0.3, rx * 0.12, -1.2, 1.2) if k > 0 else \
                        ctx.arc_negative(cx + k * rx * 0.98, cy - ry * 0.2 + j * ry * 0.3, rx * 0.12, 4.3, 1.9)
                    ctx.set_line_width(max(0.5, rx * 0.025)); col(ctx, lt, 0.5); ctx.stroke()
    elif h == 'lob':
        _sides(ctx, c, cx, cy, rx, ry, 1.15, 0.48)
    elif h in ('long_middle', 'half_up'):
        line(ctx, cx + fo * rx * 0.3, cy - ry * 1.0, cx + fo * rx * 0.3, cy - ry * 0.55, max(0.6, rx * 0.025), lt, 0.5)
        _sides(ctx, c, cx, cy, rx, ry, 1.9, 0.44)
    elif h == 'hime':
        _bangs(ctx, c, cx, cy, rx, ry, fo, 0.3)
        for k in (-1, 1):       # straight cheek-length side locks
            fill_rrect(ctx, cx + k * rx * 0.86 - rx * 0.2, cy - ry * 0.45, rx * 0.4, ry * 0.95, rx * 0.05, c)
    elif h in ('shag', 'wolf_cut'):
        _curtain(ctx, c, cx, cy, rx, ry, fo, 0.2)
        _sides(ctx, c, cx, cy, rx, ry, 0.95 if h == 'shag' else 0.7, 0.5, jag=True)
    elif h == 'curly_long':
        for k in (-1, 1):
            for j in range(4):
                fill_ellipse(ctx, cx + k * rx * 0.95, cy - ry * 0.45 + j * ry * 0.33, rx * 0.22, ry * 0.17, c)
    elif h == 'pigtails':
        line(ctx, cx + fo * rx * 0.3, cy - ry * 1.0, cx + fo * rx * 0.3, cy - ry * 0.5, max(0.6, rx * 0.025), lt, 0.5)
        for k in (-1, 1):
            fill_ellipse(ctx, cx + k * rx * 1.02, cy - ry * 0.5, rx * 0.12, rx * 0.12, '#ff6fae')
    elif h == 'two_braids':
        line(ctx, cx + fo * rx * 0.3, cy - ry * 1.0, cx + fo * rx * 0.3, cy - ry * 0.5, max(0.6, rx * 0.025), lt, 0.5)
        for k in (-1, 1):
            _braid(ctx, cx + k * rx * 0.95, cy - ry * 0.2, cx + k * rx * 1.05 + sw, cy + ry * 1.6, rx * 0.36, c, rx, 7)
    elif h == 'side_braid':
        _s = -1 if fo > 0 else 1
        _braid(ctx, cx + _s * rx * 0.9, cy - ry * 0.1, cx + _s * rx * 0.75 + sw, cy + ry * 1.7, rx * 0.4, c, rx, 7)
    elif h == 'high_ponytail':
        fill_ellipse(ctx, cx + rx * 0.2, cy - ry * 1.0, rx * 0.16, rx * 0.12, '#e63946')
    elif h == 'space_buns':
        for k in (-1, 1):
            ellipse(ctx, cx + k * rx * 0.62, cy - ry * 1.0, rx * 0.32, rx * 0.3); _hfill(ctx, c, rx)
            ctx.arc(cx + k * rx * 0.62, cy - ry * 1.0, rx * 0.17, 0.3, 3.8)
            ctx.set_line_width(max(0.6, rx * 0.025)); col(ctx, dk, 0.6); ctx.stroke()
    elif h == 'afro_puffs':
        for k in (-1, 1):
            ellipse(ctx, cx + k * rx * 0.85, cy - ry * 1.0, rx * 0.5, rx * 0.46); _hfill(ctx, c, rx, 0.6)
            rng_ = random.Random(5 + k)
            for m in range(12):
                fill_ellipse(ctx, cx + k * rx * 0.85 + rng_.uniform(-0.35, 0.35) * rx, cy - ry * 1.0 + rng_.uniform(-0.3, 0.3) * rx,
                             rx * 0.05, rx * 0.04, lt, 0.4)
            fill_ellipse(ctx, cx + k * rx * 0.5, cy - ry * 0.75, rx * 0.12, rx * 0.08, '#ffd166')
    elif h == 'bantu_knots':
        for (dx, dy) in ((-0.55, 0.75), (0.0, 0.95), (0.55, 0.75), (-0.3, 1.05), (0.3, 1.05)):
            ellipse(ctx, cx + dx * rx, cy - dy * ry - ry * 0.15, rx * 0.17, rx * 0.15); _hfill(ctx, c, rx, 0.6)
            ctx.arc(cx + dx * rx, cy - dy * ry - ry * 0.15, rx * 0.08, 0.5, 4.0)
            ctx.set_line_width(max(0.5, rx * 0.02)); col(ctx, lt, 0.5); ctx.stroke()
    elif h == 'finger_waves':
        for j in range(3):
            ctx.move_to(cx - rx * 0.9, cy - ry * (0.5 + j * 0.17))
            for m in range(4):
                ctx.rel_curve_to(rx * 0.1, -ry * 0.1, rx * 0.35, ry * 0.1, rx * 0.45, 0)
            ctx.set_line_width(max(0.6, rx * 0.03)); col(ctx, lt, 0.55); ctx.stroke()
        for k in (-1, 1):
            ctx.arc(cx + k * rx * 0.85, cy - ry * 0.25, rx * 0.15, 0, 2 * math.pi); _hfill(ctx, c, rx, 0.6)
    elif h == 'mullet':
        pass                        # the long back is drawn by hair_behind


# ---------------------------------------------------------------- FACES (user rule 2026-12-06)
# P.face_shape: (top width, cheek width, cheek y, jaw x, jaw y, chin width, chin y) of the head outline
FACE_SHAPES = {
    'oval':        (1.05, 1.02, 0.25, 0.82, 0.55, 0.30, 1.02),
    'round':       (1.08, 1.08, 0.30, 0.94, 0.58, 0.48, 1.00),
    'square':      (1.04, 1.04, 0.30, 1.00, 0.70, 0.58, 1.00),
    'rectangle':   (1.02, 1.00, 0.35, 0.96, 0.78, 0.55, 1.12),
    'oblong':      (1.00, 0.98, 0.35, 0.84, 0.70, 0.34, 1.13),
    'heart':       (1.12, 1.05, 0.15, 0.74, 0.55, 0.12, 1.04),
    'inverted_triangle': (1.12, 1.02, 0.10, 0.70, 0.52, 0.16, 1.03),
    'diamond':     (0.92, 1.10, 0.15, 0.74, 0.56, 0.14, 1.04),
    'triangle':    (0.92, 0.98, 0.30, 1.00, 0.66, 0.52, 1.01),
    'long':        (1.00, 0.98, 0.35, 0.80, 0.72, 0.30, 1.15),
    'baby':        (1.08, 1.08, 0.35, 0.96, 0.62, 0.50, 0.96),
}
EAR_STYLES = {None: 1.0, 'round': 1.0, 'small': 0.75, 'big': 1.3, 'pointy': None, 'elf': None}

# P.lip_style: (fullness, width, cupid's bow depth); P.lip_finish: gloss | matte | ombre | shimmer
LIP_STYLES = {None: (1.0, 1.0, 1.0), 'natural': (1.0, 1.0, 1.0), 'thin': (0.6, 1.0, 0.6), 'full': (1.5, 1.05, 1.2),
              'heart': (1.3, 0.9, 1.9), 'bow': (1.1, 0.95, 2.2), 'wide': (1.0, 1.25, 1.0), 'small': (1.0, 0.72, 1.2),
              'pouty': (1.65, 0.85, 1.4), 'round': (1.4, 0.8, 0.6), 'top_heavy': (1.25, 1.0, 1.6), 'bottom_heavy': (1.3, 1.0, 0.7)}
LIP_FINISHES = ('gloss', 'matte', 'ombre', 'shimmer')
LIP_COLORS = {'natural': None, 'nude': '#c58f7a', 'peach': '#f4a582', 'coral': '#ff7f6e', 'pink': '#f28cb1', 'rose': '#d9667f',
              'red': '#c1121f', 'cherry': '#a4161a', 'berry': '#8e2c5b', 'plum': '#6d2e46', 'mauve': '#b07c8c',
              'brown': '#7b4b3a', 'wine': '#5e1a2b', 'orange': '#e76f51', 'lilac': '#b48ac9'}


def _lip_finish(ctx, P, fx, low_y, top_y, mw, ry, lip):
    f = getattr(P, 'lip_finish', None)
    if f == 'gloss':
        fill_ellipse(ctx, fx - mw * 0.15, low_y - ry * 0.012, mw * 0.32, ry * 0.022, '#ffffff', 0.75)
        fill_ellipse(ctx, fx + mw * 0.28, low_y - ry * 0.005, mw * 0.1, ry * 0.012, '#ffffff', 0.6)
        fill_ellipse(ctx, fx - mw * 0.35, top_y + ry * 0.01, mw * 0.14, ry * 0.01, '#ffffff', 0.5)
    elif f == 'ombre':
        fill_ellipse(ctx, fx, low_y - ry * 0.02, mw * 0.4, ry * 0.03, shade(lip, 0.55), 0.55)
    elif f == 'shimmer':
        for j in range(6):
            fill_ellipse(ctx, fx - mw * 0.6 + j * mw * 0.24, low_y - ry * (0.01 + 0.012 * (j % 2)), mw * 0.03, mw * 0.03, '#fff3c4', 0.85)
    elif f == 'matte':
        fill_ellipse(ctx, fx, low_y, mw * 0.5, ry * 0.02, shade(lip, 0.92), 0.6)


# P.eye_style for the big-head (ref) face: cute manga / anime eyes
MANGA_EYES = ('sparkle', 'big_round', 'doe', 'starry', 'heart', 'teary', 'cat', 'sharp', 'droopy', 'sleepy',
              'happy_arc', 'wink', 'dot', 'shoujo', 'determined')


def _star(ctx, x, y, r, c, a=1.0, n=4):
    ctx.new_path()
    for i in range(n * 2):
        ang = -math.pi / 2 + i * math.pi / n
        rr = r if i % 2 == 0 else r * 0.35
        (ctx.move_to if i == 0 else ctx.line_to)(x + math.cos(ang) * rr, y + math.sin(ang) * rr)
    ctx.close_path(); col(ctx, c, a); ctx.fill()


def _heart(ctx, x, y, r, c):
    ctx.new_path(); ctx.move_to(x, y + r * 0.9)
    ctx.curve_to(x - r * 1.4, y - r * 0.1, x - r * 0.6, y - r * 1.2, x, y - r * 0.35)
    ctx.curve_to(x + r * 0.6, y - r * 1.2, x + r * 1.4, y - r * 0.1, x, y + r * 0.9)
    ctx.close_path(); col(ctx, c); ctx.fill()


def _manga_eye(ctx, st, exx, ey, erx, op, k, P, gx, gy, u, t, phase, e, skin, ry):
    INKD = '#1c1210'
    W = erx * (1.15 if st in ('sharp', 'cat', 'determined') else 1.3)
    Hn = ry * {'big_round': 0.17, 'doe': 0.17, 'sparkle': 0.165, 'shoujo': 0.19, 'teary': 0.17, 'starry': 0.165,
               'heart': 0.165, 'cat': 0.11, 'sharp': 0.085, 'determined': 0.1, 'droopy': 0.15, 'sleepy': 0.15}.get(st, 0.16)
    H = Hn * max(op, 0.06)
    lw = 0.34 * u * (1.2 if P.lashes else 1.0)
    if st == 'dot':
        fill_ellipse(ctx, exx + gx * erx * 0.15, ey, erx * 0.32, max(ry * 0.075 * op, 0.4 * u), INKD)
        fill_ellipse(ctx, exx - erx * 0.1, ey - ry * 0.03, erx * 0.1, erx * 0.1, '#ffffff', 0.9)
        return
    if st == 'happy_arc' or (st == 'wink' and k == 1) or op < 0.2:
        ctx.new_path(); ctx.move_to(exx - W, ey + ry * 0.03)
        ctx.curve_to(exx - W * 0.5, ey - ry * 0.09, exx + W * 0.5, ey - ry * 0.09, exx + W, ey + ry * 0.03)
        ctx.set_line_width(lw * 1.1); ctx.set_line_cap(cairo.LINE_CAP_ROUND); col(ctx, INKD); ctx.stroke()
        if P.lashes:
            line(ctx, exx + k * W, ey + ry * 0.03, exx + k * (W + erx * 0.25), ey - ry * 0.03, lw * 0.7, INKD)
        return

    def shape():
        ctx.new_path()
        if st in ('cat', 'sharp', 'determined'):
            i_, o_ = exx - k * W, exx + k * W
            up = H * (0.7 if st == 'cat' else 0.3)
            ctx.move_to(i_, ey + H * 0.2)
            ctx.curve_to(i_ + k * W * 0.4, ey - H * 1.2, o_ - k * W * 0.3, ey - H * 1.1 - up * 0.3, o_, ey - up)
            ctx.curve_to(o_ - k * W * 0.4, ey + H * 1.0, i_ + k * W * 0.4, ey + H * 1.0, i_, ey + H * 0.2)
            ctx.close_path()
        else:
            ellipse(ctx, exx, ey, W, H)
    shape(); col(ctx, '#fbfbff'); ctx.fill()
    ctx.save(); shape(); ctx.clip()
    ix, iy = exx + gx * W * 0.18, ey + H * 0.12 + gy * H * 0.12
    big = st in ('sparkle', 'doe', 'shoujo', 'starry', 'heart', 'teary', 'big_round')
    irx, iry = W * (0.8 if big else 0.62), max(H * 0.95, ry * 0.08)
    g = cairo.LinearGradient(0, iy - iry, 0, iy + iry)
    r1, g1, b1 = shade(P.eye, 0.42); r2, g2, b2 = shade(P.eye, 1.7)
    g.add_color_stop_rgb(0, r1, g1, b1); g.add_color_stop_rgb(1, r2, g2, b2)
    ellipse(ctx, ix, iy, irx, iry); ctx.set_source(g); ctx.fill()
    ellipse(ctx, ix, iy, irx, iry); ctx.set_line_width(0.12 * u); col(ctx, INKD, 0.6); ctx.stroke()
    if st == 'heart':
        _heart(ctx, ix, iy, irx * 0.55, '#ff4d8d')
    else:
        fill_ellipse(ctx, ix, iy + iry * 0.05, irx * 0.48, iry * 0.55, '#0a0605')
    tw = 0.75 + 0.25 * abs(math.sin(t * 3 + phase + k))
    fill_ellipse(ctx, ix - irx * 0.32, iy - iry * 0.42, irx * 0.36, iry * 0.28, '#ffffff', 0.95)
    fill_ellipse(ctx, ix + irx * 0.38, iy + iry * 0.38, irx * 0.14, irx * 0.14, '#ffffff', 0.85)
    if st in ('sparkle', 'shoujo', 'starry'):
        _star(ctx, ix + irx * 0.35, iy - iry * 0.45, irx * (0.32 if st == 'starry' else 0.22) * tw, '#ffffff', 0.95)
        if st == 'shoujo':
            for j in range(3):
                fill_ellipse(ctx, ix - irx * 0.5 + j * irx * 0.5, iy + iry * 0.62, irx * 0.07, irx * 0.07, '#ffffff', 0.7)
    if st == 'teary':
        ctx.new_path(); ctx.arc(ix, iy + iry * 0.1, irx * 0.85, 0.2 * math.pi, 0.8 * math.pi)
        ctx.set_line_width(iry * 0.18); col(ctx, '#ffffff', 0.6); ctx.stroke()
    if st in ('droopy', 'sleepy'):          # heavy relaxed lid over the top
        rect(ctx, exx - W * 1.2, ey - H * 1.2, W * 2.4, H * (0.75 if st == 'sleepy' else 0.5), skin)
    ctx.restore()
    # upper lid line (thick, anime style) + lashes
    if st in ('droopy', 'sleepy'):
        yl = ey - H * (0.45 if st == 'sleepy' else 0.7)
        line(ctx, exx - W * 1.02, yl + H * 0.1, exx + W * 1.02, yl + H * 0.1, lw, INKD)
    elif st in ('cat', 'sharp', 'determined'):
        i_, o_ = exx - k * W, exx + k * W
        up = H * (0.7 if st == 'cat' else 0.3)
        ctx.new_path(); ctx.move_to(i_, ey + H * 0.2)
        ctx.curve_to(i_ + k * W * 0.4, ey - H * 1.2, o_ - k * W * 0.3, ey - H * 1.1 - up * 0.3, o_, ey - up)
        ctx.line_to(o_ + k * W * 0.35, ey - up - H * 0.5)        # winged liner flick
        ctx.set_line_width(lw * 1.1); ctx.set_line_join(cairo.LINE_JOIN_ROUND); col(ctx, INKD); ctx.stroke()
    else:
        ctx.save(); ctx.translate(exx, ey); ctx.scale(W, H); ctx.new_path(); ctx.arc(0, 0, 1, math.pi * 1.02, math.pi * 1.98); ctx.restore()
        ctx.set_line_width(lw * 1.15); ctx.set_line_cap(cairo.LINE_CAP_ROUND); col(ctx, INKD); ctx.stroke()
        if P.lashes or st in ('doe', 'shoujo', 'sparkle'):
            for j in range(3):
                ang = math.pi * (1.75 - j * 0.1) if k > 0 else math.pi * (1.25 + j * 0.1)
                px_, py_ = exx + math.cos(ang) * W, ey + math.sin(ang) * H
                line(ctx, px_, py_, px_ + k * erx * (0.28 - j * 0.05), py_ - ry * (0.035 + j * 0.012), lw * 0.6, INKD)
    # light lower lash line (doe gets little lower lashes)
    ctx.save(); ctx.translate(exx, ey); ctx.scale(W, H); ctx.new_path(); ctx.arc(0, 0, 1, math.pi * 0.2, math.pi * 0.8); ctx.restore()
    ctx.set_line_width(0.13 * u); col(ctx, INKD, 0.45); ctx.stroke()
    if st in ('doe', 'shoujo'):
        for j in range(3):
            ang = math.pi * (0.25 + j * 0.12) if k > 0 else math.pi * (0.75 - j * 0.12)
            px_, py_ = exx + math.cos(ang) * W, ey + math.sin(ang) * H
            line(ctx, px_, py_, px_ + k * erx * 0.08, py_ + ry * 0.03, 0.14 * u, INKD, 0.7)
    if st == 'teary':
        tx, ty = exx + k * W * 0.7, ey + H * 1.1 + ry * 0.05 * ((t * 0.6 + phase) % 1.0)
        ctx.new_path(); ctx.move_to(tx, ty - ry * 0.05)
        ctx.curve_to(tx + erx * 0.18, ty, tx + erx * 0.15, ty + ry * 0.06, tx, ty + ry * 0.06)
        ctx.curve_to(tx - erx * 0.15, ty + ry * 0.06, tx - erx * 0.18, ty, tx, ty - ry * 0.05)
        col(ctx, '#9bd7ff', 0.9); ctx.fill()


# P.facial: extra facial-hair styles (on top of goatee beard mustache gray_beard stubble thin_mustache)
FACIAL_EXTRA = ('chevron', 'handlebar', 'walrus', 'horseshoe', 'fu_manchu', 'pencil', 'soul_patch', 'chin_strap', 'circle',
                'van_dyke', 'anchor', 'balbo', 'short_boxed', 'full_beard', 'long_beard', 'braided_beard', 'mutton_chops',
                'sideburns', 'lumberjack', 'designer_stubble', 'chin_puff', 'imperial', 'friendly_mutton', 'ducktail')
FACIAL_HAIR = ('goatee', 'beard', 'mustache', 'gray_beard', 'stubble', 'thin_mustache') + FACIAL_EXTRA


def draw_facial_extra(ctx, kind, bc, cx, cy, rx, ry, fx, u, layer):
    def fill(a=0.95):
        col(ctx, bc, a); ctx.fill_preserve(); ctx.set_line_width(max(0.5, 0.25 * u)); col(ctx, shade(bc, 0.6), 0.5); ctx.stroke()

    def beard_mass(bottom=1.12, inner=0.82, point=0.0, w=0.86, top=0.3):
        ctx.new_path(); ctx.move_to(cx - rx * w, cy + ry * top)
        ctx.curve_to(cx - rx * w, cy + ry * (bottom - 0.1), cx - rx * 0.3, cy + ry * bottom, fx, cy + ry * (bottom + point))
        ctx.curve_to(cx + rx * 0.3, cy + ry * bottom, cx + rx * w, cy + ry * (bottom - 0.1), cx + rx * w, cy + ry * top)
        ctx.line_to(cx + rx * (w - 0.14), cy + ry * (top + 0.32))
        ctx.curve_to(cx + rx * 0.45, cy + ry * inner, cx - rx * 0.45, cy + ry * inner, cx - rx * (w - 0.14), cy + ry * (top + 0.32))
        ctx.close_path()

    def stache(w=0.32, th=0.07, droop=0.0, y=0.53):
        ctx.new_path(); ctx.move_to(fx - rx * w, cy + ry * (y + 0.05 + droop))
        ctx.curve_to(fx - rx * w * 0.6, cy + ry * (y - th), fx - rx * 0.05, cy + ry * (y - th), fx, cy + ry * (y - th * 0.4))
        ctx.curve_to(fx + rx * 0.05, cy + ry * (y - th), fx + rx * w * 0.6, cy + ry * (y - th), fx + rx * w, cy + ry * (y + 0.05 + droop))
        ctx.curve_to(fx + rx * w * 0.5, cy + ry * (y + 0.02), fx - rx * w * 0.5, cy + ry * (y + 0.02), fx - rx * w, cy + ry * (y + 0.05 + droop))
        ctx.close_path()

    def chin(w=0.17, top=0.86, bot=1.04, pt=0.0):
        ctx.new_path(); ctx.move_to(fx - rx * w, cy + ry * top)
        ctx.curve_to(fx - rx * w, cy + ry * bot, fx, cy + ry * (bot + pt), fx, cy + ry * (bot + pt))
        ctx.curve_to(fx, cy + ry * (bot + pt), fx + rx * w, cy + ry * bot, fx + rx * w, cy + ry * top)
        ctx.close_path()

    if layer == 'under':
        if kind in ('full_beard', 'short_boxed', 'lumberjack', 'long_beard', 'braided_beard', 'ducktail'):
            b = {'full_beard': 1.12, 'short_boxed': 1.06, 'lumberjack': 1.28, 'long_beard': 1.55, 'braided_beard': 1.3, 'ducktail': 1.3}[kind]
            pt = {'long_beard': 0.15, 'ducktail': 0.2}.get(kind, 0.0)
            beard_mass(b, 0.84, pt, 0.9 if kind == 'lumberjack' else 0.86); fill(1.0 if kind != 'short_boxed' else 0.85)
            if kind in ('lumberjack', 'long_beard'):
                for j in range(9):
                    xx = cx - rx * 0.6 + j * rx * 0.15
                    line(ctx, xx, cy + ry * 0.9, xx + rx * 0.02, cy + ry * (b - 0.08), max(0.5, 0.18 * u), shade(bc, 1.4), 0.25)
            if kind == 'braided_beard':
                for j in range(4):
                    fill_ellipse(ctx, fx + (rx * 0.03 if j % 2 else -rx * 0.03), cy + ry * (1.33 + j * 0.1), rx * 0.1, ry * 0.06, bc)
                fill_ellipse(ctx, fx, cy + ry * 1.36, rx * 0.11, ry * 0.025, '#c9a227')
        elif kind == 'chin_strap':
            ctx.new_path(); ctx.move_to(cx - rx * 0.88, cy + ry * 0.1)
            ctx.curve_to(cx - rx * 0.8, cy + ry * 1.3, cx + rx * 0.8, cy + ry * 1.3, cx + rx * 0.88, cy + ry * 0.1)
            ctx.set_line_width(ry * 0.09); col(ctx, bc, 0.95); ctx.stroke()
        elif kind in ('mutton_chops', 'friendly_mutton', 'sideburns'):
            low = {'sideburns': 0.3, 'mutton_chops': 0.75, 'friendly_mutton': 0.75}[kind]
            for k in (-1, 1):
                ctx.new_path(); ctx.move_to(cx + k * rx * 0.94, cy - ry * 0.05)
                ctx.line_to(cx + k * rx * 0.8, cy - ry * 0.05)
                ctx.curve_to(cx + k * rx * 0.72, cy + ry * 0.2, cx + k * rx * (0.55 if low > 0.5 else 0.72), cy + ry * low,
                             cx + k * rx * (0.42 if low > 0.5 else 0.72), cy + ry * low)
                ctx.curve_to(cx + k * rx * 0.75, cy + ry * (low + 0.1), cx + k * rx * 0.94, cy + ry * 0.4, cx + k * rx * 0.94, cy - ry * 0.05)
                ctx.close_path(); fill()
        elif kind in ('van_dyke', 'anchor', 'circle', 'balbo', 'imperial', 'chin_puff'):
            if kind == 'circle':
                ctx.new_path(); ctx.arc(fx, cy + ry * 0.72, rx * 0.3, 0.05 * math.pi, 0.95 * math.pi)
                ctx.set_line_width(ry * 0.1); col(ctx, bc, 0.95); ctx.stroke()
                chin(0.15, 0.88, 1.03)
            elif kind == 'van_dyke':
                chin(0.17, 0.86, 1.06, 0.12)
            elif kind == 'anchor':
                ctx.new_path(); ctx.move_to(fx - rx * 0.42, cy + ry * 0.82)
                ctx.curve_to(fx - rx * 0.35, cy + ry * 1.05, fx, cy + ry * 1.14, fx, cy + ry * 1.14)
                ctx.curve_to(fx, cy + ry * 1.14, fx + rx * 0.35, cy + ry * 1.05, fx + rx * 0.42, cy + ry * 0.82)
                ctx.curve_to(fx + rx * 0.2, cy + ry * 0.95, fx - rx * 0.2, cy + ry * 0.95, fx - rx * 0.42, cy + ry * 0.82)
                ctx.close_path()
            elif kind == 'balbo':
                ctx.new_path(); ctx.move_to(fx - rx * 0.48, cy + ry * 0.8)
                ctx.curve_to(fx - rx * 0.4, cy + ry * 1.08, fx + rx * 0.4, cy + ry * 1.08, fx + rx * 0.48, cy + ry * 0.8)
                ctx.curve_to(fx + rx * 0.2, cy + ry * 0.9, fx - rx * 0.2, cy + ry * 0.9, fx - rx * 0.48, cy + ry * 0.8)
                ctx.close_path()
            elif kind == 'imperial':
                chin(0.06, 0.84, 1.0, 0.1)
            else:     # chin_puff
                chin(0.12, 0.92, 1.02)
            fill()
        elif kind == 'soul_patch':
            chin(0.06, 0.84, 0.94, 0.03); fill()
        elif kind == 'designer_stubble':
            beard_mass(1.06, 0.82, 0.0, 0.84); col(ctx, bc, 0.22); ctx.fill()
        return
    # ------------------------------------------------ over the mouth: mustaches
    if kind in ('full_beard', 'short_boxed', 'lumberjack', 'long_beard', 'braided_beard', 'ducktail', 'circle', 'balbo',
                'friendly_mutton', 'horseshoe', 'chevron'):
        th = 0.1 if kind in ('lumberjack', 'chevron') else 0.075
        stache(0.34, th); fill()
        if kind == 'horseshoe':
            for k in (-1, 1):
                ctx.new_path(); ctx.move_to(fx + k * rx * 0.33, cy + ry * 0.56); ctx.line_to(fx + k * rx * 0.36, cy + ry * 0.98)
                ctx.set_line_width(ry * 0.07); col(ctx, bc, 0.95); ctx.stroke()
    elif kind == 'walrus':
        stache(0.4, 0.11, 0.08)
        fill()
        for j in range(7):
            xx = fx - rx * 0.33 + j * rx * 0.11
            line(ctx, xx, cy + ry * 0.5, xx + rx * 0.01, cy + ry * 0.64, max(0.5, 0.3 * u), shade(bc, 0.6), 0.6)
    elif kind == 'handlebar':
        stache(0.26, 0.06); fill()
        for k in (-1, 1):
            ctx.new_path(); ctx.move_to(fx + k * rx * 0.24, cy + ry * 0.56)
            ctx.curve_to(fx + k * rx * 0.42, cy + ry * 0.6, fx + k * rx * 0.5, cy + ry * 0.45, fx + k * rx * 0.42, cy + ry * 0.4)
            ctx.set_line_width(ry * 0.03); ctx.set_line_cap(cairo.LINE_CAP_ROUND); col(ctx, bc); ctx.stroke()
    elif kind == 'fu_manchu':
        stache(0.22, 0.04); fill()
        for k in (-1, 1):
            ctx.new_path(); ctx.move_to(fx + k * rx * 0.22, cy + ry * 0.56)
            ctx.curve_to(fx + k * rx * 0.3, cy + ry * 0.8, fx + k * rx * 0.28, cy + ry * 1.1, fx + k * rx * 0.32, cy + ry * 1.3)
            ctx.set_line_width(ry * 0.04); ctx.set_line_cap(cairo.LINE_CAP_ROUND); col(ctx, bc); ctx.stroke()
    elif kind in ('pencil', 'anchor'):
        ctx.new_path(); ctx.move_to(fx - rx * 0.25, cy + ry * 0.5)
        ctx.curve_to(fx - rx * 0.14, cy + ry * 0.43, fx + rx * 0.14, cy + ry * 0.43, fx + rx * 0.25, cy + ry * 0.5)
        ctx.set_line_width(max(0.6, 0.35 * u)); col(ctx, bc); ctx.stroke()
    elif kind == 'van_dyke':
        stache(0.3, 0.06); fill()
        for k in (-1, 1):
            line(ctx, fx + k * rx * 0.28, cy + ry * 0.57, fx + k * rx * 0.36, cy + ry * 0.5, ry * 0.025, bc)
    elif kind == 'imperial':
        for k in (-1, 1):
            ctx.new_path(); ctx.move_to(fx, cy + ry * 0.5)
            ctx.curve_to(fx + k * rx * 0.2, cy + ry * 0.52, fx + k * rx * 0.35, cy + ry * 0.45, fx + k * rx * 0.42, cy + ry * 0.32)
            ctx.set_line_width(ry * 0.035); ctx.set_line_cap(cairo.LINE_CAP_ROUND); col(ctx, bc); ctx.stroke()
    elif kind == 'designer_stubble':
        stache(0.3, 0.05); col(ctx, bc, 0.35); ctx.fill()


GRAPHICS = ['crown', 'star', 'flame', 'mic', 'boombox', 'lightning', 'palm', 'bear', 'roses', 'vinyl', 'wings', 'sneaker']


def _contrast(c):
    r, g, b = c if isinstance(c, tuple) else tuple(int(c.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return (r * 0.299 + g * 0.587 + b * 0.114) > 0.55


def shirt_graphic(ctx, kind, x, y, r, shirt, t=0.0):
    """Generic graphic-tee print (no real brands): crown, star, flame, mic, boombox, lightning, palm,
    bear, roses, vinyl, wings, sneaker, or 'text:XYZ' for a lettered logo."""
    light = _contrast(shirt)
    ink = '#111111' if light else '#ffffff'
    acc = '#e63946' if light else '#ffbe0b'
    acc2 = '#3a86ff' if light else '#f15bb5'
    lw = max(0.8, r * 0.12)
    ctx.save()
    if kind.startswith('text:'):
        txt = kind[5:]
        fill_rrect(ctx, x - r * 1.35, y - r * 0.65, r * 2.7, r * 1.3, r * 0.25, acc)
        text(ctx, txt, x, y, r * 0.95, ink if not light else '#ffffff', bold=True)
    elif kind == 'subscribe':
        # original LIKE & SUBSCRIBE print: round red play button + bell (generic icons, no platform logo)
        fill_ellipse(ctx, x, y - r * 1.15, r * 0.42, r * 0.42, '#e63946')
        poly(ctx, [(x - r * 0.13, y - r * 1.36), (x - r * 0.13, y - r * 0.94), (x + r * 0.22, y - r * 1.15)], '#ffffff')
        text(ctx, 'LIKE &', x, y - r * 0.42, r * 0.5, ink, bold=True)
        text(ctx, 'SUBSCRIBE', x, y + r * 0.22, r * 0.46, '#e63946', bold=True)
        bx, by = x, y + r * 0.95
        poly(ctx, [(bx - r * 0.3, by + r * 0.18), (bx - r * 0.22, by - r * 0.25), (bx, by - r * 0.38),
                   (bx + r * 0.22, by - r * 0.25), (bx + r * 0.3, by + r * 0.18)], '#ffbe0b')
        fill_ellipse(ctx, bx, by + r * 0.24, r * 0.08, r * 0.08, '#ffbe0b')
    elif kind == 'crown':
        pts = [(x - r, y + r * 0.5), (x - r, y - r * 0.3), (x - r * 0.5, y + r * 0.1), (x, y - r * 0.6),
               (x + r * 0.5, y + r * 0.1), (x + r, y - r * 0.3), (x + r, y + r * 0.5)]
        poly(ctx, pts, acc)
        rect(ctx, x - r, y + r * 0.35, r * 2, r * 0.3, ink)
        for k in (-1, 0, 1):
            fill_ellipse(ctx, x + k * r * 0.6, y - (0.35 if k == 0 else 0.0) * r - r * 0.25, r * 0.13, r * 0.13, ink)
    elif kind == 'star':
        pts = []
        for i in range(10):
            a = -PI / 2 + i * PI / 5
            rr = r if i % 2 == 0 else r * 0.45
            pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
        poly(ctx, pts, acc)
        fill_ellipse(ctx, x, y, r * 0.18, r * 0.18, ink)
    elif kind == 'flame':
        for k, (cc, sc) in enumerate(((acc, 1.0), ('#ffbe0b' if not light else '#fb5607', 0.62))):
            ctx.new_path()
            ctx.move_to(x, y + r * sc)
            ctx.curve_to(x - r * 0.9 * sc, y + r * 0.6 * sc, x - r * 0.6 * sc, y - r * 0.2 * sc, x - r * 0.1 * sc, y - r * sc)
            ctx.curve_to(x + r * 0.1 * sc, y - r * 0.4 * sc, x + r * 0.5 * sc, y - r * 0.5 * sc, x + r * 0.45 * sc, y - r * 0.75 * sc)
            ctx.curve_to(x + r * 0.95 * sc, y - r * 0.1 * sc, x + r * 0.8 * sc, y + r * 0.6 * sc, x, y + r * sc)
            col(ctx, cc); ctx.fill()
    elif kind == 'mic':
        line(ctx, x + r * 0.1, y - r * 0.1, x + r * 0.7, y + r * 0.9, r * 0.28, ink)
        fill_ellipse(ctx, x - r * 0.15, y - r * 0.4, r * 0.5, r * 0.5, acc)
        for k in (-1, 0, 1):
            line(ctx, x - r * 0.55, y - r * 0.4 + k * r * 0.2, x + r * 0.25, y - r * 0.4 + k * r * 0.2, lw * 0.6, ink, 0.6)
        ctx.new_path(); ctx.arc(x - r * 0.15, y - r * 0.4, r * 0.85, -PI * 0.9, -PI * 0.6)
        ctx.set_line_width(lw); col(ctx, acc2); ctx.stroke()
    elif kind == 'boombox':
        fill_rrect(ctx, x - r, y - r * 0.5, r * 2, r * 1.1, r * 0.15, ink)
        line(ctx, x - r * 0.6, y - r * 0.5, x - r * 0.4, y - r * 0.85, lw, ink)
        line(ctx, x + r * 0.6, y - r * 0.5, x + r * 0.4, y - r * 0.85, lw, ink)
        line(ctx, x - r * 0.4, y - r * 0.85, x + r * 0.4, y - r * 0.85, lw, ink)
        for k in (-1, 1):
            fill_ellipse(ctx, x + k * r * 0.55, y + r * 0.05, r * 0.36, r * 0.36, acc)
            fill_ellipse(ctx, x + k * r * 0.55, y + r * 0.05, r * 0.14, r * 0.14, ink)
        rect(ctx, x - r * 0.15, y - r * 0.3, r * 0.3, r * 0.2, acc2)
    elif kind == 'lightning':
        poly(ctx, [(x + r * 0.2, y - r), (x - r * 0.6, y + r * 0.1), (x - r * 0.05, y + r * 0.1),
                   (x - r * 0.25, y + r), (x + r * 0.6, y - r * 0.15), (x + r * 0.05, y - r * 0.15)], acc)
    elif kind == 'palm':
        fill_ellipse(ctx, x, y + r * 0.1, r, r, acc, 0.9)                       # sunset
        rect(ctx, x - r, y + r * 0.3, r * 2, r * 0.12, ink, 0.6)
        rect(ctx, x - r, y + r * 0.55, r * 2, r * 0.12, ink, 0.6)
        ctx.new_path(); ctx.move_to(x + r * 0.1, y + r * 1.05); ctx.curve_to(x + r * 0.15, y + r * 0.3, x, y - r * 0.2, x - r * 0.05, y - r * 0.45)
        ctx.set_line_width(r * 0.16); col(ctx, ink); ctx.stroke()
        for a in (-2.6, -2.0, -1.2, -0.5, 0.2):
            line(ctx, x - r * 0.05, y - r * 0.45, x - r * 0.05 + math.cos(a) * r * 0.75, y - r * 0.45 + math.sin(a) * r * 0.45 + r * 0.15, r * 0.14, ink)
    elif kind == 'bear':
        for k in (-1, 1):
            fill_ellipse(ctx, x + k * r * 0.62, y - r * 0.62, r * 0.32, r * 0.32, acc)
        fill_ellipse(ctx, x, y, r * 0.85, r * 0.78, acc)
        fill_ellipse(ctx, x, y + r * 0.22, r * 0.36, r * 0.26, '#ffffff')
        fill_ellipse(ctx, x, y + r * 0.12, r * 0.12, r * 0.09, '#111111')
        for k in (-1, 1):
            fill_ellipse(ctx, x + k * r * 0.3, y - r * 0.15, r * 0.09, r * 0.11, '#111111')
    elif kind == 'roses':
        for k, (dx, dy) in enumerate(((-0.4, 0.1), (0.35, -0.15), (0.05, 0.45))):
            cx_, cy_ = x + dx * r, y + dy * r
            fill_ellipse(ctx, cx_, cy_, r * 0.42, r * 0.4, acc)
            ctx.new_path(); ctx.arc(cx_, cy_, r * 0.22, 0, PI * 1.5); ctx.set_line_width(lw * 0.8); col(ctx, shade(acc, 0.6)); ctx.stroke()
        for a in (2.4, 0.6):
            fill_ellipse(ctx, x + math.cos(a) * r * 0.85, y + math.sin(a) * r * 0.7, r * 0.25, r * 0.13, '#2d6a4f')
    elif kind == 'vinyl':
        fill_ellipse(ctx, x, y, r, r, ink)
        for k in (0.8, 0.62, 0.45):
            ctx.new_path(); ctx.arc(x, y, r * k, 0, 2 * PI); ctx.set_line_width(lw * 0.4); col(ctx, '#888888', 0.6); ctx.stroke()
        fill_ellipse(ctx, x, y, r * 0.32, r * 0.32, acc)
        fill_ellipse(ctx, x, y, r * 0.07, r * 0.07, ink)
        ctx.new_path(); ctx.arc(x, y, r * 0.7, -1.2, -0.6); ctx.set_line_width(lw * 0.8); col(ctx, '#ffffff', 0.5); ctx.stroke()
    elif kind == 'wings':
        for k in (-1, 1):
            for j in range(3):
                ctx.new_path()
                ctx.move_to(x + k * r * 0.15, y - r * 0.1 + j * r * 0.25)
                ctx.curve_to(x + k * r * 0.6, y - r * (0.7 - j * 0.15), x + k * r * 1.1, y - r * (0.6 - j * 0.2), x + k * r * (1.2 - j * 0.25), y - r * (0.2 - j * 0.3))
                ctx.set_line_width(r * 0.16); col(ctx, acc if j == 0 else ink); ctx.stroke()
        fill_ellipse(ctx, x, y, r * 0.2, r * 0.2, acc2)
    elif kind == 'sneaker':
        ctx.new_path()
        ctx.move_to(x - r, y + r * 0.35); ctx.line_to(x - r, y - r * 0.2); ctx.curve_to(x - r * 0.6, y - r * 0.25, x - r * 0.3, y - r * 0.55, x - r * 0.1, y - r * 0.5)
        ctx.curve_to(x + r * 0.1, y - r * 0.1, x + r * 0.7, y - r * 0.05, x + r * 1.0, y + r * 0.15); ctx.line_to(x + r, y + r * 0.35); ctx.close_path()
        col(ctx, acc); ctx.fill()
        rect(ctx, x - r, y + r * 0.25, r * 2, r * 0.18, ink)
        for k in range(3):
            line(ctx, x - r * 0.45 + k * r * 0.2, y - r * 0.35 + k * r * 0.08, x - r * 0.2 + k * r * 0.2, y - r * 0.3 + k * r * 0.08, lw * 0.7, ink)
    ctx.restore()


LIP = {'fn': None}
STYLE = {'head': 1.0, 'shade': False, 'fg_dx': 0.0, 'fg_dy': 0.0, 'legs': 1.0, 'eye': 1.22}


def draw_person(ctx, P, O, x, y, h, facing='front', t=0.0, action='stand', expr='neutral',
                phase=0.0, rot=0.0, upper_only=False, gaze=None, blink_seed=None, talk=False,
                sign_text=None, alpha=1.0, prop=None):
    """x,y = feet center. h = full height in px. facing: front/back/l/r (3/4 views)."""
    ctx.save()
    ctx.translate(x, y)
    if rot:
        ctx.rotate(rot)
    u = h / 100.0 * STYLE.get('norm', 1.0)   # norm keeps total height ~h when the head is enlarged (chibi style)
    bw = P.build
    fdir = {'front': 0, 'back': 0, 'l': -1, 'r': 1}[facing]
    back = facing == 'back'
    O = norm_outfit(O)
    FOOT['kind'] = O.get('footwear') if isinstance(O, dict) else None
    FOOT['color'] = O.get('foot_c') if isinstance(O, dict) else None
    FOOT['rubber'] = O.get('raincoat') if isinstance(O, dict) else None
    FOOT['skin'] = P.skin
    arms, legs, bob, ex = pose_for(action, t, phase, fdir)
    if action == 'think' and gaze is None:
        gaze = (0.6 * (fdir if fdir else 1), -2.3)     # eyes up and to the side while thinking
    if ex.get('sway'):
        ctx.rotate(ex['sway'])
    if back:
        # mirror arm semantics for back view are symmetric enough
        pass
    LF = STYLE.get('legs', 1.0)
    by = -bob * u * 0.4 + 47 * u * (1 - LF)
    hip_y = -47 * u + by
    sh_y = -80 * u + by
    HIPPT['p'] = ctx.user_to_device(0, hip_y)          # real hip point (riders sit it on the seat)
    neck_y = -83 * u + by
    head_rx = 8.2 * u * (1.0 + (bw - 1) * 0.15) * STYLE['head']
    head_ry = 9.6 * u * (1.0 + (bw - 1) * 0.1) * STYLE['head']
    head_cy = -81.9 * u + by - head_ry
    HEADPT['m'] = ctx.user_to_device(0, head_cy + head_ry * 0.68)
    HEADPT['sh'] = ctx.user_to_device(0, sh_y)
    shw = 11.5 * u * bw
    hipw = 8.6 * u * (1 + (bw - 1) * 0.8)
    if P.female:
        shw *= 0.9
        hipw *= 1.08
        if getattr(P, 'curvy', False):
            hipw *= 1.22
    limb_w = 5.2 * u * (1 + (bw - 1) * 0.6) * (1 + 0.32 * getattr(P, 'muscle', 0.0))
    leg_w = 6.3 * u * (1 + (bw - 1) * 0.6)
    skin = P.skin
    skin_d = shade(skin, 0.8)
    fit = O.get('fit', 'regular')
    if (O['tie'] or O['dress'] or O['trunks']) and fit == 'baggy':
        fit = 'regular'
    pf = {'baggy': 1.32, 'regular': 1.0, 'slim': 0.86}[fit]
    tf = {'baggy': 2.2 * u, 'regular': 0.0, 'slim': -0.5 * u}[fit]
    hem_drop = {'baggy': 6.5 * u, 'regular': 0.0, 'slim': 0.0}[fit]
    sleeve_c = O['jacket'] if O['jacket'] else O['shirt']
    if O['shirtless']:
        sleeve_c = skin

    # ---------------------------------------------------- hair behind head
    if P.hair == 'long_sidepart' and not upper_only or P.hair == 'long_sidepart':
        hc = P.hair_color
        sway = math.sin(t * 2.2 + phase) * 1.2 * u
        L = 36 * u
        top = head_cy - head_ry * 0.75
        ctx.move_to(-head_rx * 1.08, top)
        ctx.curve_to(-head_rx * 1.55, top + L * 0.35, -head_rx * 1.75 + sway, top + L * 0.8, -head_rx * 1.45 + sway, top + L)
        for k in range(6):
            xx = -head_rx * 1.45 + (k + 1) * head_rx * 2.9 / 6 + sway
            ctx.line_to(xx - head_rx * 0.24, top + L - (2.2 * u if k % 2 == 0 else 0.5 * u))
        ctx.curve_to(head_rx * 1.75 + sway, top + L * 0.8, head_rx * 1.55, top + L * 0.35, head_rx * 1.08, top)
        ctx.close_path()
        col(ctx, hc)
        ctx.fill_preserve()
        ctx.set_line_width(max(0.6, 0.5 * u * INK_K) * 1.4)
        col(ctx, OUTLINE)
        ctx.stroke()
        for k in range(5):
            xx = -head_rx * 0.9 + k * head_rx * 0.45
            ctx.move_to(xx, top + 6 * u)
            ctx.curve_to(xx - u + sway * 0.5, top + L * 0.5, xx + u + sway, top + L * 0.75, xx + sway, top + L - 3 * u)
            ctx.set_line_width(0.5 * u)
            col(ctx, shade(hc, 1.9), 0.35)
            ctx.stroke()
    if P.hair in ('long', 'long_bangs', 'locs', 'braids_long', 'waves_long'):
        hc = P.hair_color
        L = 44 * u if P.hair == 'long_bangs' else 26 * u if P.hair == 'long' else (36 * u if P.hair == 'waves_long' else 30 * u)
        ctx.save()
        rrect(ctx, -head_rx * 1.18, head_cy - head_ry * 0.6, head_rx * 2.36, L, head_rx * 0.9)
        col(ctx, hc)
        ctx.fill()
        if P.hair in ('locs', 'braids_long'):
            for i in range(9):
                xx = -head_rx * 1.05 + i * head_rx * 2.1 / 8
                line(ctx, xx, head_cy, xx + math.sin(t * 2 + i) * u * 0.6, head_cy + L - 2 * u,
                     1.8 * u, shade(hc, 0.75))
        ctx.restore()
    if P.hair == 'afro':
        fill_ellipse(ctx, 0, head_cy - head_ry * 0.25, head_rx * 1.55, head_ry * 1.3, P.hair_color)
    if P.hair in HAIR_BASE:
        hair_behind(ctx, P.hair, P.hair_color, 0.0, head_cy, head_rx, head_ry, t, phase)

    # ---------------------------------------------------- legs
    ow = max(0.6, 0.5 * u * INK_K)
    if not upper_only:
        tL, sL, tR, sR = legs
        _shoes = []
        thigh = 24 * u * LF
        shin = 23 * u * LF
        pc = O.get('shorts') or O['pants']
        for side, ta, sa in ((-1, tL, sL), (1, tR, sR)):
            H_ = (side * hipw * (0.6 if getattr(P, 'curvy', False) else 0.52), hip_y)
            K_ = limb_pts(H_[0], H_[1], ta, thigh)
            A_ = limb_pts(K_[0], K_[1], sa, shin)
            C_ = along(K_, A_, 0.38)
            if O['trunks'] or O['dress'] or O.get('shorts'):
                # bare legs: thigh, knee, calf muscle, ankle
                chain(ctx, [H_, along(H_, K_, 0.4), K_, C_, A_], [leg_w * 1.2, leg_w * 1.18, leg_w * 0.82, leg_w * 1.0, leg_w * 0.55], skin, ow)
                kx, ky = K_
                ctx.arc(kx, ky, leg_w * 0.25, 0.2 * PI, 0.8 * PI)
                ctx.set_line_width(max(0.6, ow * 0.6))
                col(ctx, shade(skin, 0.7), 0.7)
                ctx.stroke()
                if O['sock']:
                    chain(ctx, [along(K_, A_, 0.72), A_], [leg_w * 0.72, leg_w * 0.62], O['sock'], ow)
                if O.get('shorts') and not O['trunks'] and not O['dress']:
                    # knee-length shorts over the thigh
                    chain(ctx, [H_, along(H_, K_, 0.45), along(H_, K_, 0.95)], [leg_w * 1.5, leg_w * 1.45, leg_w * 1.4], O['shorts'], ow)
                    hq = along(H_, K_, 0.95); dxq, dyq = math.cos(ta), -math.sin(ta)
                    line(ctx, hq[0] - dxq * leg_w * 0.7, hq[1] - dyq * leg_w * 0.7, hq[0] + dxq * leg_w * 0.7, hq[1] + dyq * leg_w * 0.7,
                         max(0.8, ow * 0.7), shade(O['shorts'], 0.6))
            else:
                hem = along(K_, A_, 0.98 if fit == 'baggy' else (0.9 if fit == 'regular' else 0.88))
                if STYLE['shade']:
                    hem = along(K_, A_, 0.84 if fit == 'baggy' else 0.86)
                # ankle (sock / skin) below hem
                chain(ctx, [hem, A_], [leg_w * 0.6, leg_w * 0.56], O['sock'] or shade(skin, 0.9), ow)
                chain(ctx, [H_, along(H_, K_, 0.4), K_, along(K_, hem, 0.35), hem], [leg_w * pf * ((1.95 if getattr(P, 'curvy', False) else 1.3) if P.female else 1.26), leg_w * pf * ((1.6 if getattr(P, 'curvy', False) else 1.24) if P.female else 1.2), leg_w * pf * 0.94, leg_w * pf * (1.06 if not P.female else 1.0), leg_w * (1.5 if fit == 'baggy' else 0.9 * pf)], pc, ow, tex=O.get('tex', {}).get('pants'))
                # crease, knee folds, hem line
                m1 = along(H_, K_, 0.35)
                line(ctx, m1[0], m1[1], hem[0], hem[1], max(0.6, ow * 0.5), shade(pc, 0.72), 0.8)
                bend = abs(sa - ta)
                for k in range(2 if bend > 0.12 else 1):
                    kk = along(H_, K_, 0.92 + k * 0.06)
                    dx_, dy_ = math.cos(ta), -math.sin(ta)
                    line(ctx, kk[0] - dx_ * leg_w * 0.35, kk[1] - dy_ * leg_w * 0.35, kk[0] + dx_ * leg_w * 0.25,
                         kk[1] + dy_ * leg_w * 0.25 + 0.4 * u, max(0.6, ow * 0.5), shade(pc, 0.65), 0.7)
                if fit == 'baggy':
                    for kf in range(3):
                        q = along(K_, hem, 0.72 + kf * 0.09)
                        ctx.move_to(q[0] - leg_w * 0.62, q[1])
                        ctx.curve_to(q[0] - leg_w * 0.2, q[1] + 1.4 * u, q[0] + leg_w * 0.2, q[1] - 1.2 * u, q[0] + leg_w * 0.62, q[1] + 0.4 * u)
                        ctx.set_line_width(max(0.6, ow * 0.6))
                        col(ctx, shade(pc, 0.62), 0.85)
                        ctx.stroke()
                hx2, hy2 = hem
                dx_, dy_ = math.cos(sa), -math.sin(sa)
                line(ctx, hx2 - dx_ * leg_w * 0.5, hy2 - dy_ * leg_w * 0.5, hx2 + dx_ * leg_w * 0.5,
                     hy2 + dy_ * leg_w * 0.5, max(0.8, ow * 0.7), shade(pc, 0.6))
            fd_ = fdir
            if STYLE['shade'] and not (O['trunks'] or O['dress'] or O.get('shorts')):
                # rolled cuff band at the hem
                dxh, dyh = math.cos(sa), -math.sin(sa)
                cw = leg_w * (1.42 if fit == 'baggy' else 1.0)
                c2 = along(K_, A_, 0.84 if fit == 'baggy' else 0.86)
                c1 = limb_pts(c2[0], c2[1], sa + PI, 2.2 * u)
                poly(ctx, [(c1[0] - dxh * (cw * 0.55 + ow), c1[1] - dyh * (cw * 0.55 + ow)), (c1[0] + dxh * (cw * 0.55 + ow), c1[1] + dyh * (cw * 0.55 + ow)),
                           (c2[0] + dxh * (cw * 0.58 + ow), c2[1] + dyh * (cw * 0.58 + ow)), (c2[0] - dxh * (cw * 0.58 + ow), c2[1] - dyh * (cw * 0.58 + ow))], OUTLINE)
                poly(ctx, [(c1[0] - dxh * cw * 0.55, c1[1] - dyh * cw * 0.55), (c1[0] + dxh * cw * 0.55, c1[1] + dyh * cw * 0.55),
                           (c2[0] + dxh * cw * 0.58, c2[1] + dyh * cw * 0.58), (c2[0] - dxh * cw * 0.58, c2[1] - dyh * cw * 0.58)], shade(pc, 1.18))
                _shoes.append((A_[0], A_[1], u * 1.35, fd_, side, O['shoes'], O['sole'], ow, back, O.get('heels', False)))
            else:
                draw_shoe(ctx, A_[0], A_[1], u, fd_, side, O['shoes'], O['sole'], ow, back=back, heels=O.get('heels', False))
        # pockets / fly on pants (front)
        if not O['trunks'] and not O['dress'] and not back:
            line(ctx, 0, hip_y + 1 * u, 0, hip_y + 7 * u, max(0.6, ow * 0.5), shade(pc, 0.65), 0.8)
            for k in (-1, 1):
                ctx.move_to(k * hipw * 0.95, hip_y + 1.2 * u)
                ctx.curve_to(k * hipw * 0.85, hip_y + 4 * u, k * hipw * 0.6, hip_y + 4.5 * u, k * hipw * 0.45, hip_y + 1.2 * u)
                ctx.set_line_width(max(0.6, ow * 0.5))
                col(ctx, shade(pc, 0.65), 0.8)
                ctx.stroke()

        for _a in _shoes:
            draw_shoe(ctx, _a[0], _a[1] - 0.25 * u, _a[2], _a[3], _a[4], _a[5], _a[6], _a[7], back=_a[8], heels=_a[9], detail=True)

    # ---------------------------------------------------- torso
    def torso_path(extra=0):
        """Curved torso: sloped shoulders, chest/back, waist taper, hips (body type aware)."""
        e = extra + (tf if not O['shirtless'] else 0)
        waist_y = sh_y + (hip_y - sh_y) * 0.64
        if P.female and getattr(P, 'curvy', False):
            sw_, ww, hw = shw * 1.02, hipw * 0.56, hipw * 1.22     # hourglass
        elif P.female:
            sw_, ww, hw = shw * 0.98, hipw * 0.7, hipw * 1.18
        elif bw < 1.08:
            sw_, ww, hw = shw * 1.06, hipw * 0.8, hipw * 0.94    # lean V-shape
        elif bw > 1.3:
            sw_, ww, hw = shw * 1.03, hipw * 0.94, hipw * 1.02   # big frame
        else:
            sw_, ww, hw = shw * 1.03, hipw * 0.86, hipw         # average
        _mu, _be, _hp = getattr(P, 'muscle', 0.0), getattr(P, 'belly', 0.0), getattr(P, 'hips', 0.0)
        sw_ *= 1 + 0.24 * _mu
        ww = ww * (1 - 0.1 * _mu) + hipw * 0.75 * _be
        hw = hw * (1 + 0.3 * _hp) + hipw * 0.18 * _be
        nk = 3.8 * u
        ctx.move_to(-nk, sh_y - 3.0 * u - e)
        ctx.curve_to(-sw_ * 0.6, sh_y - 2.8 * u - e, -sw_ * 1.06 - e, sh_y - 2.2 * u, -sw_ * 1.06 - e, sh_y + 2.5 * u)
        ctx.curve_to(-sw_ * 1.06 - e, sh_y + 7 * u, -sw_ * 0.97 - e, sh_y + 9 * u, -sw_ * 0.93 - e, sh_y + 11.5 * u)
        ctx.curve_to(-sw_ * 0.9 - e, waist_y - 7 * u, -ww - e, waist_y - 4 * u, -ww - e, waist_y)
        if fit == 'baggy' and not O['shirtless']:
            bx_ = max(ww, hw) * 1.06 + e
            ctx.line_to(-bx_, waist_y)
            ctx.line_to(-bx_ - 0.6 * u, hip_y + hem_drop)
            ctx.curve_to(-bx_ * 0.5, hip_y + hem_drop + 0.8 * u, bx_ * 0.5, hip_y + hem_drop + 0.8 * u, bx_ + 0.6 * u, hip_y + hem_drop)
            ctx.line_to(bx_, waist_y)
        else:
            ctx.curve_to(-ww - e, waist_y + 4 * u, -hw - e, hip_y - 4 * u, -hw - e, hip_y + 1 * u)
            ctx.line_to(hw + e, hip_y + 1 * u)
            ctx.curve_to(hw + e, hip_y - 4 * u, ww + e, waist_y + 4 * u, ww + e, waist_y)
        ctx.curve_to(ww + e, waist_y - 4 * u, sw_ * 0.9 + e, waist_y - 7 * u, sw_ * 0.93 + e, sh_y + 11.5 * u)
        ctx.curve_to(sw_ * 0.97 + e, sh_y + 9 * u, sw_ * 1.06 + e, sh_y + 7 * u, sw_ * 1.06 + e, sh_y + 2.5 * u)
        ctx.curve_to(sw_ * 1.06 + e, sh_y - 2.2 * u, sw_ * 0.6, sh_y - 2.8 * u - e, nk, sh_y - 3.0 * u - e)
        ctx.close_path()

    def body_contours():
        """Soft chest/back contour lines (modest)."""
        if back:
            line(ctx, 0, sh_y + 2 * u, 0, hip_y - 3 * u, max(0.6, ow * 0.5), shade(O['jacket'] or O['shirt'], 0.75), 0.6)
            return
        c_ = shade(skin if O['shirtless'] else O['shirt'], 0.78)
        _mu, _be, _bu = getattr(P, 'muscle', 0.0), getattr(P, 'belly', 0.0), getattr(P, 'bust', 0.0)
        if _be > 0.15:                                      # round belly: lower curve + soft highlight
            wy_ = sh_y + (hip_y - sh_y) * 0.64
            ctx.move_to(-hipw * (0.55 + 0.3 * _be), wy_ - 2 * u)
            ctx.curve_to(-hipw * 0.6, wy_ + (4 + 5 * _be) * u, hipw * 0.6, wy_ + (4 + 5 * _be) * u, hipw * (0.55 + 0.3 * _be), wy_ - 2 * u)
            ctx.set_line_width(max(0.7, ow * 0.6)); col(ctx, c_, 0.6); ctx.stroke()
            fill_ellipse(ctx, -hipw * 0.25, wy_ - 1 * u, hipw * 0.3 * (0.6 + _be), 2.4 * u, '#ffffff', 0.12)
        if _mu > 0.15 and not P.female:                     # pecs + centre line (reads through a tee)
            for k in (-1, 1):
                ctx.move_to(k * shw * 0.06, sh_y + (9 + 2 * _mu) * u)
                ctx.curve_to(k * shw * 0.3, sh_y + (11.5 + 2 * _mu) * u, k * shw * 0.7, sh_y + (11 + 2 * _mu) * u, k * shw * 0.86, sh_y + 6.5 * u)
                ctx.set_line_width(max(0.7, ow * 0.65)); col(ctx, c_, 0.75); ctx.stroke()
            line(ctx, 0, sh_y + 4 * u, 0, sh_y + 10 * u, max(0.6, ow * 0.5), c_, 0.5)
            if O['shirtless']:
                for r_ in range(3):
                    for k in (-1, 1):
                        fill_ellipse(ctx, k * shw * 0.17, sh_y + (14 + r_ * 3.2) * u, shw * 0.13, 1.3 * u, shade(skin, 0.86), 0.5)
            return
        if P.female and (getattr(P, 'curvy', False) or _bu > 0.35) and not O['jacket']:
            # fuller bust: soft rounded under-curves + a light highlight (clothed, modest)
            for k in (-1, 1):
                ctx.move_to(k * shw * 0.08, sh_y + 7 * u)
                _d = (10.5 + 5 * max(_bu, 0.5)) * u
                ctx.curve_to(k * shw * 0.2, sh_y + _d, k * shw * 0.75, sh_y + _d - 0.5 * u, k * shw * 0.86, sh_y + 7.5 * u)
                ctx.set_line_width(max(0.7, ow * 0.6))
                col(ctx, c_, 0.7)
                ctx.stroke()
                fill_ellipse(ctx, k * shw * 0.45, sh_y + 7.5 * u, shw * 0.18, 2.2 * u, '#ffffff', 0.16)
            return
        for k in (-1, 1):
            ctx.move_to(k * shw * 0.15, sh_y + (9 if P.female else 8) * u)
            ctx.curve_to(k * shw * 0.35, sh_y + (11 if P.female else 9.5) * u, k * shw * 0.6, sh_y + (10.5 if P.female else 9) * u,
                         k * shw * 0.75, sh_y + 7 * u)
            ctx.set_line_width(max(0.6, ow * 0.5))
            col(ctx, c_, 0.55)
            ctx.stroke()

    # arm drawing (behind/after torso)
    uL, fL, uR, fR = arms
    upper = 16 * u
    fore = 15 * u
    long_sl = O['sleeves'] == 'long' or O['jacket'] is not None
    fore_c = sleeve_c if long_sl else skin
    if O['gloves']:
        fore_c_end = O['gloves']
    hand_pos = {}

    def draw_arm(side, ua, fa):
        S_ = (side * (shw - limb_w * 0.35), sh_y + 1.5 * u)
        if side in REACH:     # hands on a target (handlebars, steering wheel, desk): two-bone IK to that point
            tx_, ty_ = ctx.device_to_user(*REACH[side])
            dx_, dy_ = tx_ - S_[0], ty_ - S_[1]
            d_ = max(abs(upper - fore) + 0.5, min(upper + fore - 0.5, math.hypot(dx_, dy_)))
            base_ = math.atan2(dx_, dy_)
            al_ = math.acos(max(-1.0, min(1.0, (upper * upper + d_ * d_ - fore * fore) / (2 * upper * d_))))
            cands = []
            for sg in (1, -1):
                ua_ = base_ + sg * al_
                ex_, ey_ = limb_pts(S_[0], S_[1], ua_, upper)
                cands.append((ey_ + abs(ex_) * 0.2 * REACH.get('out', 0), ua_, ex_, ey_))
            _, ua, ex_, ey_ = max(cands)          # elbow bends down (natural grip)
            fa = math.atan2(S_[0] + dx_ * d_ / max(1e-6, math.hypot(dx_, dy_)) - ex_, S_[1] + dy_ * d_ / max(1e-6, math.hypot(dx_, dy_)) - ey_)
        E_ = limb_pts(S_[0], S_[1], ua, upper)
        Wr = limb_pts(E_[0], E_[1], fa, fore)
        M_ = along(E_, Wr, 0.35)
        bare_upper = O['shirtless']
        # skin arm underneath (visible for short sleeves / shirtless)
        if not long_sl or O['shirtless']:
            chain(ctx, [S_, along(S_, E_, 0.45), E_, M_, Wr], [limb_w * 1.15, limb_w * (1.0 if P.female else 1.16), limb_w * 0.76, limb_w * (0.9 if P.female else 0.98), limb_w * 0.6], skin, ow)
            if O['shirtless']:
                # deltoid / bicep shading
                bm = along(S_, E_, 0.45)
                fill_ellipse(ctx, bm[0], bm[1], limb_w * 0.3, limb_w * 0.5, shade(skin, 1.08), 0.6)
            ex2, ey2 = E_
            ctx.arc(ex2, ey2, limb_w * 0.22, 0, PI)
            ctx.set_line_width(max(0.6, ow * 0.5))
            col(ctx, shade(skin, 0.7), 0.6)
            ctx.stroke()
        if not O['shirtless']:
            if long_sl:
                cuff = along(E_, Wr, 0.86)
                _sf = 1.25 if fit == 'baggy' else (0.92 if fit == 'slim' else 1.0)
                chain(ctx, [S_, along(S_, E_, 0.42), E_, along(E_, cuff, 0.4), cuff], [limb_w * 1.3 * _sf, limb_w * 1.26 * _sf, limb_w * 1.0 * _sf, limb_w * 1.06 * _sf, limb_w * 0.9 * _sf], sleeve_c, ow, tex=O.get('tex', {}).get('jacket' if O['jacket'] else 'shirt'))
                # elbow folds
                for k in (-1, 1):
                    q = along(S_, E_, 0.9 + 0.05 * k)
                    dx_, dy_ = math.cos(ua), -math.sin(ua)
                    line(ctx, q[0] - dx_ * limb_w * 0.3, q[1] - dy_ * limb_w * 0.3, q[0] + dx_ * limb_w * 0.2,
                         q[1] + dy_ * limb_w * 0.2 + 0.3 * u, max(0.6, ow * 0.5), shade(sleeve_c, 0.65), 0.8)
                # cuff band
                chain(ctx, [cuff, along(E_, Wr, 0.95)], [limb_w * 0.95, limb_w * 0.9], shade(sleeve_c, 0.82), ow)
                chain(ctx, [along(E_, Wr, 0.94), Wr], [limb_w * 0.62, limb_w * 0.6], skin, ow)
            elif O['sleeves'] != 'tank':
                # natural T-shirt sleeve: round at the shoulder, straight open hem mid-upper-arm, slight flare
                sl = along(S_, E_, 0.66 if fit == 'baggy' else 0.52)
                dx_, dy_ = math.cos(ua), -math.sin(ua)
                w0 = limb_w * (0.78 if fit == 'baggy' else 0.66)
                w1 = limb_w * (0.86 if fit == 'baggy' else 0.7)
                pts_ = [(S_[0] + dx_ * w0, S_[1] + dy_ * w0), (sl[0] + dx_ * w1, sl[1] + dy_ * w1),
                        (sl[0] - dx_ * w1, sl[1] - dy_ * w1), (S_[0] - dx_ * w0, S_[1] - dy_ * w0)]
                fill_ellipse(ctx, S_[0], S_[1], w0 + ow, w0 + ow, OUTLINE)
                poly(ctx, [(x_ + dx_ * ow * (1 if i_ < 2 else -1), y_ + dy_ * ow * (1 if i_ < 2 else -1)) for i_, (x_, y_) in enumerate(pts_)], OUTLINE)
                # extend the outline a hair past the hem so the edge reads as cloth
                hx_, hy_ = limb_pts(sl[0], sl[1], ua, ow)
                poly(ctx, [(sl[0] + dx_ * (w1 + ow), sl[1] + dy_ * (w1 + ow)), (hx_ + dx_ * (w1 + ow), hy_ + dy_ * (w1 + ow)),
                           (hx_ - dx_ * (w1 + ow), hy_ - dy_ * (w1 + ow)), (sl[0] - dx_ * (w1 + ow), sl[1] - dy_ * (w1 + ow))], OUTLINE)
                fill_ellipse(ctx, S_[0], S_[1], w0, w0, sleeve_c)
                poly(ctx, pts_, sleeve_c)
                # fabric fold + hem
                q_ = along(S_, sl, 0.55)
                line(ctx, q_[0] - dx_ * w0 * 0.5, q_[1] - dy_ * w0 * 0.5, q_[0] + dx_ * w0 * 0.2, q_[1] + dy_ * w0 * 0.2 + 0.4 * u,
                     max(0.6, ow * 0.45), shade(sleeve_c, 0.72), 0.7)
                line(ctx, sl[0] - dx_ * w1 * 0.92, sl[1] - dy_ * w1 * 0.92, sl[0] + dx_ * w1 * 0.92, sl[1] + dy_ * w1 * 0.92,
                     max(0.8, ow * 0.6), shade(sleeve_c, 0.7), cap=cairo.LINE_CAP_BUTT)
        if O['watch'] and side == -1:
            # big, readable watch (user rule 2026-12-06): strap across the wrist, chunky case, white face with hands
            wx, wy = along(E_, Wr, 0.9)
            _wc = O['watch'] if isinstance(O['watch'], str) and O['watch'].startswith('#') else '#f2c14e'
            _dx, _dy = math.sin(fa), math.cos(fa)
            line(ctx, wx - _dy * limb_w * 0.62, wy + _dx * limb_w * 0.62, wx + _dy * limb_w * 0.62, wy - _dx * limb_w * 0.62,
                 limb_w * 0.62 + ow, OUTLINE, cap=cairo.LINE_CAP_BUTT)
            line(ctx, wx - _dy * limb_w * 0.6, wy + _dx * limb_w * 0.6, wx + _dy * limb_w * 0.6, wy - _dx * limb_w * 0.6,
                 limb_w * 0.62, shade(_wc, 0.8), cap=cairo.LINE_CAP_BUTT)
            fill_ellipse(ctx, wx, wy, limb_w * 0.78 + ow, limb_w * 0.78 + ow, OUTLINE)
            fill_ellipse(ctx, wx, wy, limb_w * 0.78, limb_w * 0.78, _wc)
            fill_ellipse(ctx, wx, wy, limb_w * 0.52, limb_w * 0.52, '#f8fbff')
            line(ctx, wx, wy, wx, wy - limb_w * 0.36, max(0.6, limb_w * 0.09), '#1b1b1b')
            line(ctx, wx, wy, wx + limb_w * 0.26, wy, max(0.6, limb_w * 0.09), '#1b1b1b')
            fill_ellipse(ctx, wx - limb_w * 0.3, wy - limb_w * 0.32, limb_w * 0.16, limb_w * 0.1, '#ffffff', 0.7)
        if 'armband' in O.get('acc', ()) and side == 1 and not back:
            # arm band on the upper arm (sports / tribal style band), colour from O['armband_c']
            bx_, by_ = along(S_, E_, 0.8 if not long_sl else 0.62)
            _dx, _dy = math.sin(ua), math.cos(ua)
            _bc = O.get('armband_c', '#e63946')
            _bw = limb_w * (1.5 if long_sl else 1.25)
            line(ctx, bx_ - _dy * _bw * 0.5, by_ + _dx * _bw * 0.5, bx_ + _dy * _bw * 0.5, by_ - _dx * _bw * 0.5,
                 limb_w * 0.95 + ow, OUTLINE, cap=cairo.LINE_CAP_BUTT)
            line(ctx, bx_ - _dy * _bw * 0.48, by_ + _dx * _bw * 0.48, bx_ + _dy * _bw * 0.48, by_ - _dx * _bw * 0.48,
                 limb_w * 0.95, _bc, cap=cairo.LINE_CAP_BUTT)
            line(ctx, bx_ - _dy * _bw * 0.4, by_ + _dx * _bw * 0.4 - limb_w * 0.12, bx_ + _dy * _bw * 0.4, by_ - _dx * _bw * 0.4 - limb_w * 0.12,
                 limb_w * 0.12, '#ffffff', 0.45)
        if O['gloves']:
            hx_, hy_ = limb_pts(Wr[0], Wr[1], fa, limb_w * 0.6)
            fill_ellipse(ctx, hx_, hy_, limb_w * 1.05 + ow, limb_w * 1.0 + ow, OUTLINE)
            fill_ellipse(ctx, hx_, hy_, limb_w * 1.05, limb_w * 1.0, O['gloves'])
            fill_ellipse(ctx, hx_ - limb_w * 0.3, hy_ - limb_w * 0.3, limb_w * 0.35, limb_w * 0.25, '#ffffff', 0.35)
            chain(ctx, [Wr, along(Wr, (hx_, hy_), 0.4)], [limb_w * 0.9, limb_w * 0.9], '#ffffff', ow)
        else:
            _g = 'open' if (action in ('hands_up', 'stumble', 'push', 'cheer', 'cheer_one', 'victory', 'waves', 'shrug', 'present', 'big_v') and abs(fa) > 1.3) else \
                ('point' if action == 'point' and abs(fa) > 0.9 else ('fist' if action in ('guard', 'punch', 'fistbump', 'knock') else 'relaxed'))
            hx_, hy_ = draw_hand(ctx, Wr[0], Wr[1], fa, limb_w, skin, ow, side=side, gesture=_g)
        hand_pos[side] = (hx_, hy_)

    # torso fill
    if O['dress']:
        ctx.move_to(-hipw * 1.08, hip_y - 2 * u)
        ctx.line_to(hipw * 1.08, hip_y - 2 * u)
        ctx.curve_to(hipw * 1.2, hip_y + 6 * u, hipw * 1.3, hip_y + 14 * u, hipw * 1.32, hip_y + 19 * u)
        ctx.line_to(-hipw * 1.32, hip_y + 19 * u)
        ctx.curve_to(-hipw * 1.3, hip_y + 14 * u, -hipw * 1.2, hip_y + 6 * u, -hipw * 1.08, hip_y - 2 * u)
        ctx.close_path()
        col(ctx, O['dress'])
        ctx.fill_preserve()
        ctx.set_line_width(ow * 1.4)
        col(ctx, OUTLINE)
        ctx.stroke()
        if O.get('tex', {}).get('dress') == 'satin':
            for k, a_ in ((-0.4, 0.25), (0.35, 0.15)):
                ctx.move_to(k * hipw, hip_y)
                ctx.curve_to(k * hipw * 1.05, hip_y + 7 * u, k * hipw * 1.15, hip_y + 12 * u, k * hipw * 1.2, hip_y + 18 * u)
                ctx.set_line_width(1.6 * u)
                col(ctx, '#ffffff', a_)
                ctx.stroke()
    torso_path()
    col(ctx, skin if O['shirtless'] else O['shirt'])
    ctx.fill_preserve()
    ctx.set_line_width(ow * 1.6)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    col(ctx, OUTLINE)
    ctx.stroke()
    if not O['jacket']:
        body_contours()
    _tx = O.get('tex', {})
    if _tx.get('shirt') == 'coogi':
        ctx.save()
        torso_path()
        ctx.clip()
        cols_ = ['#c1121f', '#ffd60a', '#1d3557', '#2a9d8f', '#f4a261', '#ffffff', '#6a4c93']
        for i in range(-8, 9):
            for j in range(-2, 12):
                xx = i * 3.2 * u + (j % 2) * 1.6 * u
                yy = sh_y + j * 3.4 * u
                poly(ctx, [(xx, yy - 1.8 * u), (xx + 1.8 * u, yy), (xx, yy + 1.8 * u), (xx - 1.8 * u, yy)], cols_[(i * 3 + j * 2) % len(cols_)], 0.95)
        ctx.restore()
    if _tx.get('shirt') == 'camo':
        ctx.save()
        torso_path()
        ctx.clip()
        _r = random.Random(77)
        for _ in range(60):
            _cc = ('#3f4a2a', '#7a6a45', '#1f2416', '#5b6b3a')[_r.randrange(4)]
            fill_ellipse(ctx, _r.uniform(-shw * 1.2, shw * 1.2), _r.uniform(sh_y - 4 * u, hip_y + 4 * u),
                         _r.uniform(2.0, 4.2) * u, _r.uniform(1.4, 2.8) * u, _cc, 0.9)
        ctx.restore()
    if _tx.get('shirt') in ('flannel', 'plaid'):
        # buffalo/pendleton-style plaid flannel, buttoned to the top
        ctx.save()
        torso_path()
        ctx.clip()
        dk = shade(O['shirt'], 0.55)
        for i in range(-10, 11):
            rect(ctx, i * 4.4 * u - 1.1 * u, sh_y - 6 * u, 2.2 * u, hip_y - sh_y + 10 * u, dk, 0.45)
        for j in range(0, 14):
            rect(ctx, -shw * 1.3, sh_y + j * 4.4 * u - 1.1 * u, shw * 2.6, 2.2 * u, dk, 0.45)
        for i in range(-10, 11):
            line(ctx, i * 4.4 * u + 2.2 * u, sh_y - 6 * u, i * 4.4 * u + 2.2 * u, hip_y + 4 * u, max(0.4, 0.22 * u), '#ffffff', 0.35)
        ctx.restore()
        if not back:
            for j in range(5):
                fill_ellipse(ctx, 0, sh_y + 3 * u + j * (hip_y - sh_y - 6 * u) / 4, 0.55 * u, 0.55 * u, '#f1f1f1')
    if _tx.get('shirt') == 'vest' and not back:
        # tactical vest over the tee: dark panels, straps, pouches
        vc = O.get('vest', '#2b2d42')
        for k in (-1, 1):
            poly(ctx, [(k * shw * 0.3, sh_y - 1 * u), (k * shw * 0.95, sh_y + 2 * u), (k * hipw * 1.02, hip_y),
                       (k * hipw * 0.12, hip_y), (k * shw * 0.12, sh_y + 10 * u)], vc)
            rect(ctx, k * hipw * 0.55 - 2.6 * u, hip_y - 10 * u, 5.2 * u, 5 * u, shade(vc, 1.35))
            line(ctx, k * shw * 0.95, sh_y + 6 * u, k * shw * 0.95, hip_y - 2 * u, 1.2 * u, '#111111', 0.8)
        rect(ctx, -hipw, sh_y + 16 * u, hipw * 2, 1.6 * u, '#111111', 0.75)
    if _tx.get('shirt') == 'hoodie' and not back:
        _py = hip_y - 11 * u
        rrect(ctx, -shw * 0.55, _py, shw * 1.1, 8 * u, 2.5 * u)
        col(ctx, shade(O['shirt'], 0.9))
        ctx.fill_preserve()
        ctx.set_line_width(max(0.6, ow * 0.6))
        col(ctx, OUTLINE, 0.6)
        ctx.stroke()
        for k in (-1, 1):
            line(ctx, k * 2.0 * u, sh_y - 1 * u, k * 2.4 * u, sh_y + 9 * u, max(0.7, 0.45 * u), '#f1f1f1')
            fill_ellipse(ctx, k * 2.4 * u, sh_y + 9.4 * u, 0.6 * u, 0.6 * u, '#cfcfcf')
        rect(ctx, -hipw, hip_y - 2.5 * u, hipw * 2, 2.5 * u, shade(O['shirt'], 0.8))
    if _tx.get('shirt') == 'barong' and not back:
        # barong Tagalog: sheer cream fabric, embroidered panels down the chest, button placket
        ctx.save()
        torso_path()
        ctx.clip()
        emb = shade(O['shirt'], 0.78)
        for k in (-1, 1):
            x_ = k * shw * 0.32
            line(ctx, x_ - k * 2 * u, sh_y + 2 * u, x_ - k * 2 * u, hip_y, max(0.5, 0.3 * u), emb, 0.9)
            line(ctx, x_ + k * 2 * u, sh_y + 2 * u, x_ + k * 2 * u, hip_y, max(0.5, 0.3 * u), emb, 0.9)
            j = sh_y + 4 * u
            while j < hip_y - 2 * u:
                ctx.move_to(x_, j); ctx.line_to(x_ + 1.4 * u, j + 1.4 * u); ctx.line_to(x_, j + 2.8 * u); ctx.line_to(x_ - 1.4 * u, j + 1.4 * u); ctx.close_path()
                ctx.set_line_width(max(0.4, 0.25 * u)); col(ctx, emb, 0.9); ctx.stroke()
                j += 4.2 * u
        ctx.restore()
        for jj in range(4):
            fill_ellipse(ctx, 0, sh_y + 3 * u + jj * 4 * u, 0.5 * u, 0.5 * u, '#d9cdb0')
    if _tx.get('shirt') == 'satin' or _tx.get('dress') == 'satin':
        ctx.save()
        torso_path()
        ctx.clip()
        g = cairo.LinearGradient(-shw, 0, shw, 0)
        g.add_color_stop_rgba(0, 1, 1, 1, 0)
        g.add_color_stop_rgba(0.35, 1, 1, 1, 0.22)
        g.add_color_stop_rgba(0.5, 1, 1, 1, 0)
        ctx.rectangle(-shw * 1.2, sh_y - 4 * u, shw * 2.4, hip_y - sh_y + 6 * u)
        ctx.set_source(g)
        ctx.fill()
        ctx.restore()
    if not O['shirtless'] and not back:
        # shirt folds
        for k in (-1, 1):
            ctx.move_to(k * shw * 0.55, hip_y - 6 * u)
            ctx.curve_to(k * shw * 0.4, hip_y - 3 * u, k * shw * 0.3, hip_y - 2 * u, k * shw * 0.15, hip_y - 1.5 * u)
            ctx.set_line_width(max(0.6, ow * 0.5))
            col(ctx, shade(O['shirt'], 0.75), 0.7)
            ctx.stroke()
    if O['shirtless'] and O.get('abs') and not back:
        # defined pecs + six-pack
        for k in (-1, 1):
            ctx.move_to(k * 0.6 * u, sh_y + 4 * u)
            ctx.curve_to(k * shw * 0.5, sh_y + 3 * u, k * shw * 0.85, sh_y + 7 * u, k * shw * 0.75, sh_y + 12 * u)
            ctx.curve_to(k * shw * 0.5, sh_y + 14 * u, k * shw * 0.2, sh_y + 13.5 * u, k * 0.6 * u, sh_y + 12.5 * u)
            ctx.set_line_width(0.75 * u); col(ctx, skin_d, 0.85); ctx.stroke()
        top_, bot_ = sh_y + 15 * u, hip_y - 3 * u
        for r_ in range(3):
            yy = top_ + (bot_ - top_) * r_ / 3
            hh = (bot_ - top_) / 3 * 0.82
            for k in (-1, 1):
                E_x = k * shw * 0.22
                ellipse(ctx, E_x, yy + hh / 2, shw * 0.18, hh / 2)
                col(ctx, shade(skin, 1.2), 0.7); ctx.fill_preserve()
                ctx.set_line_width(0.6 * u); col(ctx, skin_d, 0.85); ctx.stroke()
        line(ctx, 0, sh_y + 13 * u, 0, hip_y - 2 * u, 0.7 * u, skin_d, 0.85)
    elif O['shirtless']:
        # chest/abs hints
        line(ctx, 0, sh_y + 5 * u, 0, hip_y - 4 * u, 0.6 * u, skin_d, 0.6)
        for k in (-1, 1):
            ctx.arc(k * shw * 0.42, sh_y + 7 * u, shw * 0.36, 0.2 * PI, 0.8 * PI)
            ctx.set_line_width(0.6 * u)
            col(ctx, skin_d, 0.6)
            ctx.stroke()
    if O['jersey'] and not back:
        text(ctx, O['jersey'], 0, sh_y + 13 * u, 7 * u, '#ffffff', bold=True)
    elif not back and not O['shirtless'] and not O['dress'] and not O.get('trunks'):
        _gfx = O.get('graphic')
        if _gfx is None and STYLE['shade'] and not O['tie'] and not O['collar'] and not O['jacket']:
            _gfx = GRAPHICS[sum(ord(ch) for ch in str(O['shirt']) + str(O.get('tag'))) % len(GRAPHICS)]
        if _gfx:
            _gx = shw * 0.14 if O['tag'] else 0.0
            _gy = sh_y + (21 if O['chain'] or O['tag'] else 16) * u
            shirt_graphic(ctx, _gfx, _gx, _gy, 7.2 * u, O['shirt'], t)
    if O['stripe']:
        rect(ctx, -shw * 0.95, sh_y + 9 * u, shw * 1.9, 2.2 * u, O['stripe'])
    # belt / waist
    if not O['dress'] and not O['shirtless'] and fit != 'baggy':
        rect(ctx, -hipw, hip_y - 1.2 * u, hipw * 2, 2.6 * u, shade(O['pants'], 0.75))
    if O['trunks']:
        tc = O['trunks']
        ctx.move_to(-hipw * 1.05, hip_y - 3 * u)
        ctx.line_to(hipw * 1.05, hip_y - 3 * u)
        ctx.line_to(hipw * 1.25, hip_y + 13 * u)
        ctx.line_to(2 * u, hip_y + 13 * u)
        ctx.line_to(0, hip_y + 6 * u)
        ctx.line_to(-2 * u, hip_y + 13 * u)
        ctx.line_to(-hipw * 1.25, hip_y + 13 * u)
        ctx.close_path()
        col(ctx, tc)
        ctx.fill()
        rect(ctx, -hipw * 1.05, hip_y - 3 * u, hipw * 2.1, 3.2 * u, '#ffffff')
    # tie
    if O['tie'] and not back:
        poly(ctx, [(-1.2 * u, sh_y - 1 * u), (1.2 * u, sh_y - 1 * u), (2 * u, sh_y + 18 * u),
                   (0, sh_y + 21 * u), (-2 * u, sh_y + 18 * u)], O['tie'])
    # jacket
    if O['jacket']:
        jc = O['jacket']
        if back:
            torso_path(0.6 * u)
            col(ctx, jc)
            ctx.fill_preserve()
            ctx.set_line_width(ow * 1.6)
            col(ctx, OUTLINE)
            ctx.stroke()
            line(ctx, 0, sh_y, 0, hip_y, 0.5 * u, shade(jc, 0.8), 0.6)
        else:
            for k in (-1, 1):
                ctx.move_to(k * (shw + 0.6 * u), sh_y + 2 * u)
                ctx.curve_to(k * (shw + 0.6 * u), sh_y - 1.5 * u, k * shw * 0.6, sh_y - 2.6 * u,
                             k * shw * 0.28, sh_y - 2.6 * u)
                ctx.line_to(k * shw * 0.2, hip_y + 1.2 * u)
                ctx.line_to(k * (hipw + 0.8 * u), hip_y + 1.2 * u)
                _wy = sh_y + (hip_y - sh_y) * 0.64
                ctx.curve_to(k * (hipw * 0.98 + 0.6 * u), hip_y - 5 * u, k * (hipw * (0.86 if bw < 1.08 else 0.95) + 0.6 * u), _wy + 3 * u,
                             k * (hipw * (0.86 if bw < 1.08 else 0.95) + 0.6 * u), _wy)
                ctx.curve_to(k * (shw * 0.9 + 0.6 * u), _wy - 8 * u, k * (shw + 0.6 * u), sh_y + 8 * u, k * (shw + 0.6 * u), sh_y + 2 * u)
                ctx.close_path()
                col(ctx, jc)
                ctx.fill_preserve()
                ctx.set_line_width(ow * 1.4)
                col(ctx, OUTLINE)
                ctx.stroke()
                _jt = O.get('tex', {}).get('jacket')
                if _jt == 'leather':
                    ctx.move_to(k * shw * 0.75, sh_y + 3 * u)
                    ctx.curve_to(k * shw * 0.85, sh_y + 12 * u, k * hipw * 0.85, hip_y - 10 * u, k * hipw * 0.8, hip_y - 2 * u)
                    ctx.set_line_width(1.1 * u)
                    col(ctx, '#ffffff', 0.18)
                    ctx.stroke()
                    ctx.move_to(k * shw * 0.22, sh_y + 12 * u)
                    ctx.line_to(k * shw * 0.2, hip_y)
                    ctx.set_line_width(max(0.6, ow * 0.6))
                    ctx.set_dash([0.6 * u, 0.4 * u])
                    col(ctx, '#c9ccd1', 0.9)
                    ctx.stroke()
                    ctx.set_dash([])
                elif _jt == 'wool':
                    for j in range(5):
                        xx = k * (shw * 0.35 + j * shw * 0.13)
                        line(ctx, xx, sh_y + 2 * u, xx * 0.95, hip_y, max(0.4, ow * 0.3), shade(jc, 1.3), 0.3)
                # lapel
                poly(ctx, [(k * shw * 0.28, sh_y - 2.2 * u), (k * shw * 0.55, sh_y + 0.5 * u),
                           (k * shw * 0.3, sh_y + 12 * u), (k * shw * 0.2, sh_y + 12 * u)],
                     shade(jc, 0.78))
    elif O['collar'] and not back:
        for k in (-1, 1):
            poly(ctx, [(0, sh_y + 1 * u), (k * 4.5 * u, sh_y - 2.6 * u), (k * 5.5 * u, sh_y + 2.4 * u)],
                 shade(O['shirt'], 0.88))

    # arms
    draw_arm(-1, uL, fL)
    draw_arm(1, uR, fR)

    # props in hands
    if ex.get('candle_hand'):
        side = 1 if ex['candle_hand'] == 'R' else -1
        hx_, hy_ = hand_pos[side]
        rect(ctx, hx_ - 1.2 * u, hy_ - 7 * u, 2.4 * u, 7 * u, '#fff4d6')
        fl = 1 + 0.15 * math.sin(t * 23 + phase * 7)
        radial_glow(ctx, hx_, hy_ - 9 * u, 9 * u, '#ffcc66', 0.55)
        fill_ellipse(ctx, hx_, hy_ - 9 * u, 1.2 * u, 2.4 * u * fl, '#ffb703')
        fill_ellipse(ctx, hx_, hy_ - 8.6 * u, 0.6 * u, 1.2 * u * fl, '#fff1c1')
    if ex.get('sign') and sign_text:
        lx, ly = hand_pos[-1]
        rx, ry = hand_pos[1]
        sw = max(abs(rx - lx) + 10 * u, 34 * u)
        cxs = (lx + rx) / 2
        fill_rrect(ctx, cxs - sw / 2, min(ly, ry) - 15 * u, sw, 14 * u, 1.5 * u, '#fdf6e3')
        sz = fit_size(ctx, sign_text, sw - 3 * u, 6 * u)
        text(ctx, sign_text, cxs, min(ly, ry) - 8 * u, sz, '#c1121f')
    if ex.get('gavel'):
        hx_, hy_ = hand_pos[1]
        ua = arms[3]
        gx, gy = limb_pts(hx_, hy_, ua, 7 * u)
        line(ctx, hx_, hy_, gx, gy, 1.4 * u, '#6b3e1f')
        ctx.save()
        ctx.translate(gx, gy)
        ctx.rotate(-ua)
        fill_rrect(ctx, -5 * u, -2.2 * u, 10 * u, 4.4 * u, 1.2 * u, '#7a4520')
        ctx.restore()
    if ex.get('gun'):
        gside = ex['gun']
        hx_, hy_ = hand_pos[gside]
        fa = arms[3] if gside > 0 else arms[1]
        ang = math.atan2(math.cos(fa), math.sin(fa))
        ctx.save(); ctx.translate(hx_, hy_); ctx.rotate(ang)
        dn = 1 if math.cos(ang) >= 0 else -1          # keep the grip pointing toward the floor
        gm = GUN_COLOR.get('c', '#2b2d33')
        ctx.scale(1.35, 1.35)
        fill_rrect(ctx, -2.2 * u, -1.6 * u * dn - (0 if dn > 0 else 0), 11.5 * u, 3.0 * u, 0.6 * u, OUTLINE)
        fill_rrect(ctx, -1.8 * u, -1.3 * u, 10.8 * u, 2.4 * u, 0.5 * u, gm)            # slide + barrel
        rect(ctx, -1.2 * u, -1.2 * u, 9.6 * u, 0.6 * u, '#ffffff', 0.35)                 # chrome glint
        ctx.save(); ctx.scale(1, dn)
        poly(ctx, [(-1.6 * u, 0.9 * u), (2.2 * u, 0.9 * u), (1.4 * u, 6.2 * u), (-2.4 * u, 5.8 * u)], OUTLINE)
        poly(ctx, [(-1.2 * u, 1.0 * u), (1.8 * u, 1.0 * u), (1.1 * u, 5.7 * u), (-2.0 * u, 5.4 * u)], GUN_COLOR.get('grip', '#5c3a21'))
        ctx.arc(3.0 * u, 1.7 * u, 1.1 * u, 0, PI); ctx.set_line_width(0.5 * u); col(ctx, gm); ctx.stroke()
        ctx.restore()
        fill_ellipse(ctx, 0, 0, 1.9 * u, 1.9 * u, P.skin)                                  # fist wraps the grip
        ctx.restore()
    if prop and prop in PROP_DRAW:
        pside = ex.get('hold') or ex.get('gun') or 1
        PROP_DRAW[prop](ctx, hand_pos[pside][0], hand_pos[pside][1], u, t, pside, P)
    if ex.get('phone') or ex.get('phone1'):
        if ex.get('phone'):
            px_ = (hand_pos[-1][0] + hand_pos[1][0]) / 2
            py_ = (hand_pos[-1][1] + hand_pos[1][1]) / 2 - 2 * u
        else:
            px_, py_ = hand_pos[-1][0], hand_pos[-1][1] - 3 * u
        fill_rrect(ctx, px_ - 3.4 * u, py_ - 6 * u, 6.8 * u, 11 * u, 1.2 * u, '#15151a')
        fill_rrect(ctx, px_ - 2.8 * u, py_ - 5.3 * u, 5.6 * u, 9.4 * u, 0.8 * u, '#7fd3ff')
        rect(ctx, px_ - 2.2 * u, py_ - 4 * u, 4.4 * u, 1 * u, '#ffffff', 0.8)
        rect(ctx, px_ - 2.2 * u, py_ - 2.2 * u, 3.2 * u, 0.8 * u, '#ff3d8b', 0.9)
        if not back:
            radial_glow(ctx, px_, py_ - 8 * u, 14 * u, '#7fd3ff', 0.18)
    if ex.get('pen'):
        hx_, hy_ = hand_pos[1]
        line(ctx, hx_, hy_, hx_ - 3 * u, hy_ + 4 * u, 0.9 * u, '#1d3557')
    if ex.get('mic') and back:
        hx_, hy_ = hand_pos[-1]
        line(ctx, hx_, hy_, hx_ + 1 * u, hy_ - 6 * u, 1.8 * u, '#222222')
        fill_ellipse(ctx, hx_ + 1 * u, hy_ - 7.5 * u, 2.2 * u, 2.6 * u, '#9aa0a6')

    if O.get('hood') and not O['shirtless']:
        hc_ = O['jacket'] or O['shirt']
        fill_rrect(ctx, -shw * 0.62 - ow, sh_y - 6.5 * u - ow, shw * 1.24 + 2 * ow, 8 * u + 2 * ow, 4 * u, OUTLINE)
        fill_rrect(ctx, -shw * 0.62, sh_y - 6.5 * u, shw * 1.24, 8 * u, 4 * u, hc_)
    # ---------------------------------------------------- neck & chain
    nw = 3.6 * u * (1 + (bw - 1) * 0.6)
    _ny0 = head_cy + head_ry * 0.55
    _nh = (neck_y - _ny0) + 3 * u
    rect(ctx, -nw - ow * 0.8, _ny0, nw * 2 + ow * 1.6, _nh, OUTLINE)
    rect(ctx, -nw, _ny0, nw * 2, _nh, skin_d)
    if not back and not O['shirtless'] and not O['jacket'] and not O['dress']:
        # crew neckline
        ctx.arc(0, sh_y - 2.4 * u, nw * 1.25, 0, PI)
        col(ctx, skin_d)
        ctx.fill()
    if O.get('bigchain') and not back:
        # heavy gold link chain + big diamond-encrusted medallion that sparkles
        gold, gd = '#f5c542', '#a8780d'
        drop = 17 * u
        pts_ = []
        for i in range(25):
            a_ = i / 24.0
            px_ = (-nw * 1.5) * (1 - a_) + (nw * 1.5) * a_
            py_ = sh_y - 2 * u + math.sin(a_ * PI) * drop
            pts_.append((px_, py_))
        for i, (px_, py_) in enumerate(pts_):
            fill_ellipse(ctx, px_, py_, 1.25 * u, 0.95 * u, gold if i % 2 else '#ffd96a')
            ellipse(ctx, px_, py_, 1.25 * u, 0.95 * u); ctx.set_line_width(0.35 * u); col(ctx, gd); ctx.stroke()
        cyp = sh_y - 2 * u + drop + 6.2 * u
        R_ = 5.6 * u
        fill_ellipse(ctx, 0, cyp, R_ * 1.08, R_ * 1.08, gd)
        fill_ellipse(ctx, 0, cyp, R_, R_, gold)
        rng_ = random.Random(5)
        for k_ in range(22):                      # pave diamonds
            ang = k_ * 2.399; rr = R_ * 0.82 * math.sqrt((k_ + 0.5) / 22)
            dx_, dy_ = math.cos(ang) * rr, math.sin(ang) * rr
            tw_k = 0.55 + 0.45 * math.sin(t * 7 + k_ * 1.7 + phase)
            fill_ellipse(ctx, dx_, cyp + dy_, 0.62 * u, 0.62 * u, '#eaf6ff')
            fill_ellipse(ctx, dx_ - 0.15 * u, cyp + dy_ - 0.15 * u, 0.25 * u, 0.25 * u, '#ffffff', tw_k)
        ellipse(ctx, 0, cyp, R_, R_); ctx.set_line_width(0.6 * u); col(ctx, gd); ctx.stroke()
        for k_ in range(3):
            ph_ = (t * 1.3 + k_ * 0.33 + phase) % 1.0
            sparkle(ctx, (k_ - 1) * R_ * 0.8, cyp - R_ * (0.2 + 0.5 * k_ % 2), (0.6 + 2.6 * math.sin(ph_ * PI)) * u, '#ffffff', 0.95)
    elif O['chain'] and not back:
        cc = '#f2c14e' if O['chain'] == 'gold' else '#d9dde3'
        # big visible chain (user rule 2026-12-06): dark outline, thick links, a glint
        ctx.move_to(-nw * 1.45, sh_y - 2 * u)
        ctx.curve_to(-nw * 1.6, sh_y + 11 * u, nw * 1.6, sh_y + 11 * u, nw * 1.45, sh_y - 2 * u)
        ctx.set_line_width(2.4 * u); col(ctx, OUTLINE, 0.9); ctx.stroke_preserve()
        ctx.set_line_width(1.8 * u); col(ctx, cc)
        ctx.set_dash([1.5 * u, 0.55 * u])
        ctx.stroke()
        ctx.set_dash([])
        sparkle(ctx, nw * 0.7, sh_y + 6.5 * u, (0.8 + 0.8 * abs(math.sin(t * 2.5 + phase))) * u, '#ffffff', 0.9)
        if O['pendant']:
            pt = O['pendant']
            psz = 5.2 * u
            pw = max(text_w(ctx, pt, psz) + 3.5 * u, 11 * u)
            fill_rrect(ctx, -pw / 2, sh_y + 8.5 * u, pw, 8.5 * u, 1.8 * u, cc)
            rrect(ctx, -pw / 2, sh_y + 8.5 * u, pw, 8.5 * u, 1.8 * u)
            ctx.set_line_width(0.5 * u)
            col(ctx, shade(cc, 0.6))
            ctx.stroke()
            text(ctx, pt, 0, sh_y + 10 * u, psz, '#3a2a00')
            sparkle(ctx, pw / 2 - 0.5 * u, sh_y + 7 * u,
                    (1.2 + math.sin(t * 6 + phase) * 0.8) * u, '#ffffff', 0.9)
    if 'crossbody' in O.get('acc', ()):
        # crossbody bag strap: from one shoulder diagonally down to the opposite hip
        sx0, sy0 = shw * 0.55, sh_y + 0.5 * u
        sx1, sy1 = -shw * 0.75, hip_y - 1.0 * u
        line(ctx, sx0, sy0, sx1, sy1, 3.4 * u + ow, OUTLINE)
        line(ctx, sx0, sy0, sx1, sy1, 3.4 * u, '#1a1a1a')
        fill_rrect(ctx, sx0 * 0.3 - 1.6 * u, sy0 + (sy1 - sy0) * 0.35 - 1.4 * u, 3.2 * u, 2.8 * u, 0.5 * u, '#9a9a9a')
    if 'epaulette_captain' in O.get('acc', ()) and not back:
        # captain shoulder boards: black board along each shoulder, 4 gold bars at the outer end, gold button inside
        for sd in (-1, 1):
            x0, x1 = sd * shw * 0.3, sd * shw * 1.02
            bx, bw_ = min(x0, x1), abs(x1 - x0)
            by_, bh_ = sh_y - 1.2 * u, 3.6 * u
            fill_rrect(ctx, bx - ow * 0.5, by_ - ow * 0.5, bw_ + ow, bh_ + ow, 1.0 * u, OUTLINE)
            fill_rrect(ctx, bx, by_, bw_, bh_, 0.9 * u, '#111111')
            step = bw_ * 0.13
            for k in range(4):
                gx = x1 - sd * (bw_ * 0.12 + k * step)
                rect(ctx, gx - bw_ * 0.035, by_ + 0.45 * u, bw_ * 0.07, bh_ - 0.9 * u, '#f2c14e')
            fill_ellipse(ctx, x0 + sd * bw_ * 0.16, by_ + bh_ / 2, 0.8 * u, 0.8 * u, '#f2c14e')
    if 'gold_buttons' in O.get('acc', ()) and not back:
        for k in range(5):
            yy = sh_y + 4 * u + k * (hip_y - sh_y - 7 * u) / 4
            fill_ellipse(ctx, 0, yy, 0.9 * u, 0.9 * u, '#d4a017')
            fill_ellipse(ctx, -0.25 * u, yy - 0.25 * u, 0.35 * u, 0.35 * u, '#fff3b0')
    if O['tag'] and O['trunks'] and not back:
        tsz = 2.6 * u
        text(ctx, O['tag'], 0, hip_y - 1.4 * u, tsz, '#111111')
    elif O['tag'] and not back:
        tg = O['tag']
        _ts = TAG_SCALE
        tsz = 3.6 * u * _ts
        tw_ = max(text_w(ctx, tg, tsz) + 3 * u * _ts, 10 * u)
        tx = -shw * 0.55 - tw_ / 2 if True else 0
        tx = -tw_ / 2 + (-shw * 0.45 if O['chain'] else -shw * 0.35)
        ty = sh_y + 15 * u if O['chain'] else sh_y + 6 * u
        if O.get('bigchain'):            # keep the medallion clear: name tag goes to the waist
            tx, ty = -shw * 0.8 - tw_ / 2, hip_y - 4 * u
        if _ts > 1.0:                    # big readable tag: centred on the chest, under the chain
            tx = -tw_ / 2
            ty = sh_y + (15 if O['chain'] else 7) * u
        fill_rrect(ctx, tx, ty, tw_, 7 * u * _ts, 1 * u, '#ffffff')
        ctx.set_line_width(0.5 * u); col(ctx, '#111111'); rrect(ctx, tx, ty, tw_, 7 * u * _ts, 1 * u); ctx.stroke()
        rect(ctx, tx, ty, tw_, 2.2 * u * _ts, '#c1121f')
        text(ctx, tg, tx + tw_ / 2, ty + 4.6 * u * _ts, tsz, '#111111')

    # ---------------------------------------------------- uniform accessories
    _acc = O.get('acc', ())
    if 'duty_belt' in _acc:
        bwid = hipw * 2.35
        by_ = hip_y - 3.2 * u
        rect(ctx, -bwid / 2 - ow * 0.6, by_ - ow * 0.6, bwid + ow * 1.2, 4.2 * u + ow * 1.2, OUTLINE)
        rect(ctx, -bwid / 2, by_, bwid, 4.2 * u, '#141414')
        fill_rrect(ctx, -2.2 * u, by_ + 0.4 * u, 4.4 * u, 3.4 * u, 0.6 * u, '#c9ccd1')
        gs = -1 if facing == 'l' else 1
        hx = gs * bwid * 0.42
        # holster with pistol grip
        fill_rrect(ctx, hx - 2.6 * u, by_ + 1.5 * u, 5.2 * u, 11 * u, 1.2 * u, '#0d0d0d')
        fill_rrect(ctx, hx - 1.6 * u, by_ - 3.2 * u, 3.4 * u, 5.4 * u, 0.8 * u, '#2a2a2a')
        rect(ctx, hx - 2.6 * u, by_ + 3.5 * u, 5.2 * u, 1.0 * u, '#3a3a3a')
        # radio + cuff pouch on the other side
        fill_rrect(ctx, -gs * bwid * 0.38 - 2 * u, by_ + 1 * u, 4 * u, 6.5 * u, 0.8 * u, '#1f1f1f')
        line(ctx, -gs * bwid * 0.38 + 1 * u, by_ + 1 * u, -gs * bwid * 0.38 + 1 * u, by_ - 4 * u, 0.7 * u, '#1f1f1f')
        fill_rrect(ctx, -gs * bwid * 0.18 - 1.6 * u, by_ + 0.8 * u, 3.2 * u, 3.6 * u, 0.6 * u, '#262626')
    if 'badge' in _acc and not back:
        bx_ = shw * 0.68
        star(ctx, bx_, sh_y + 9 * u, 3.4 * u, 1.8 * u, 7, 0, '#f2c14e')
        fill_ellipse(ctx, bx_, sh_y + 9 * u, 1.1 * u, 1.1 * u, '#b8860b')
        # shoulder radio mic
        fill_rrect(ctx, -bx_ * 0.9 - 1.2 * u, sh_y + 1.5 * u, 2.4 * u, 3.6 * u, 0.6 * u, '#1a1a1a')
    if 'fbi' in _acc:
        if back:
            text(ctx, 'FBI', 0, sh_y + 16 * u, 9 * u, '#ffd60a')
        else:
            text(ctx, 'FBI', shw * 0.4, sh_y + 9 * u, 3.6 * u, '#ffd60a')

    # ---------------------------------------------------- head
    draw_garments(ctx, O, P, u, sh_y, hip_y, shw, hipw, nw, ow, t, back, LF)
    hood_up = O.get('hood_up') and not O['shirtless']
    if hood_up:
        hc_ = O['jacket'] or O['shirt']
        fill_ellipse(ctx, 0, head_cy - head_ry * 0.1, head_rx * 1.38 + ow, head_ry * 1.3 + ow, OUTLINE)
        fill_ellipse(ctx, 0, head_cy - head_ry * 0.1, head_rx * 1.38, head_ry * 1.3, hc_)
        poly(ctx, [(-head_rx * 1.3, head_cy + head_ry * 0.3), (head_rx * 1.3, head_cy + head_ry * 0.3),
                   (shw * 0.75, sh_y + 2 * u), (-shw * 0.75, sh_y + 2 * u)], hc_)
    draw_head(ctx, P, O, 0, head_cy, head_rx, head_ry, facing, t, expr, phase, gaze, talk)
    if ex.get('think') and not back:
        # thinking: knuckles resting under the chin, drawn over the big head so the gesture reads
        _fo = {'front': 0.0, 'l': -1.0, 'r': 1.0}.get(facing, 0.0)
        _sd = -1.0 if _fo < 0 else 1.0
        _hx = _fo * head_rx * 0.3 + _sd * head_rx * 0.22
        _hy = head_cy + head_ry * 0.93
        _fx, _fy = _hx + _sd * head_rx * 0.3, _hy + head_ry * 0.55
        try:
            _sc = sleeve_c if long_sl and not O['shirtless'] else skin
        except NameError:
            _sc = P.skin
        chain(ctx, [(_fx, _fy), along((_fx, _fy), (_hx, _hy), 0.5), (_hx, _hy)], [limb_w * 1.05, limb_w * 1.0, limb_w * 0.9], _sc, ow)
        draw_hand(ctx, _hx, _hy, math.atan2(_hx - _fx, _hy - _fy), limb_w, P.skin, ow, side=_sd, gesture='fist')
    if ex.get('mic') and not back:
        # mic held just below the chin, grill pointed at the mouth
        _fo = {'front': 0.0, 'l': -0.28, 'r': 0.28}.get(facing, 0.0)
        hx_, hy_ = hand_pos[-1]
        # aim point: in front of the mouth but below the chin, so the face stays clear
        _tx = _fo * head_rx * 1.1 + (-1.2 * u if _fo == 0 else 0)
        _ty = head_cy + head_ry + 4.2 * u
        _ax, _ay = _tx - hx_, _ty - hy_
        _al = max(1e-3, math.hypot(_ax, _ay))
        # the handle follows the wrist: blend the forearm line with the aim at the mouth
        _fa = arms[1]
        _fx, _fy = math.sin(_fa), math.cos(_fa)
        _ux, _uy = 0.25 * _fx + 0.75 * _ax / _al, 0.25 * _fy + 0.75 * _ay / _al
        _ul = max(1e-3, math.hypot(_ux, _uy))
        _ux, _uy = _ux / _ul, _uy / _ul
        _L = 9.5 * u
        gx_, gy_ = hx_ + _ux * _L, hy_ + _uy * _L
        _miny = head_cy + head_ry + 3.6 * u  # keep the grill off the chin
        if gy_ < _miny:
            gy_ = _miny
        _bx, _by = hx_ - _ux * 2.5 * u, hy_ - _uy * 2.5 * u
        # handle (tapered), then the gripping fist, then the grill on top so it is never hidden
        _nx, _ny = -_uy, _ux
        _w0, _w1 = 1.1 * u, 1.7 * u
        _hx2, _hy2 = gx_ - _ux * 2.2 * u, gy_ - _uy * 2.2 * u
        _pts = [(_bx + _nx * _w0, _by + _ny * _w0), (_hx2 + _nx * _w1, _hy2 + _ny * _w1),
                (_hx2 - _nx * _w1, _hy2 - _ny * _w1), (_bx - _nx * _w0, _by - _ny * _w0)]
        line(ctx, _bx, _by, _hx2, _hy2, 2 * _w1 + 2 * ow, OUTLINE)
        poly(ctx, _pts, '#1e1e22')
        line(ctx, _bx + _nx * _w0 * 0.4, _by + _ny * _w0 * 0.4, _hx2 + _nx * _w1 * 0.4, _hy2 + _ny * _w1 * 0.4, 0.45 * u, '#5a5f66', 0.8)
        fill_ellipse(ctx, hx_, hy_, limb_w * 0.62 + ow, limb_w * 0.55 + ow, OUTLINE)
        fill_ellipse(ctx, hx_, hy_, limb_w * 0.62, limb_w * 0.55, skin)
        for _k in (-1, 0, 1):
            line(ctx, hx_ - limb_w * 0.35, hy_ + _k * limb_w * 0.22, hx_ + limb_w * 0.2, hy_ + _k * limb_w * 0.22, max(0.5, ow * 0.4), shade(skin, 0.7), 0.7)
        _gr = 3.3 * u
        fill_ellipse(ctx, gx_, gy_, _gr + ow, _gr + ow, OUTLINE)
        fill_ellipse(ctx, gx_, gy_, _gr, _gr, '#a9afb6')
        ctx.save(); ellipse(ctx, gx_, gy_, _gr, _gr); ctx.clip()
        for _k in range(-3, 4):
            line(ctx, gx_ - _gr, gy_ + _k * 0.9 * u, gx_ + _gr, gy_ + _k * 0.9 * u, 0.3 * u, '#6b7178', 0.7)
            line(ctx, gx_ + _k * 0.9 * u, gy_ - _gr, gx_ + _k * 0.9 * u, gy_ + _gr, 0.3 * u, '#6b7178', 0.5)
        ctx.restore()
        fill_ellipse(ctx, gx_ - 1.1 * u, gy_ - 1.2 * u, 1.0 * u, 0.75 * u, '#ffffff', 0.6)
    if hood_up and not back:
        ctx.save()
        ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        ellipse(ctx, 0, head_cy - head_ry * 0.1, head_rx * 1.38, head_ry * 1.3)
        ellipse(ctx, 0, head_cy + head_ry * 0.12, head_rx * 0.98, head_ry * 1.02)
        col(ctx, O['jacket'] or O['shirt'])
        ctx.fill()
        ellipse(ctx, 0, head_cy + head_ry * 0.12, head_rx * 0.98, head_ry * 1.02)
        ctx.set_line_width(ow * 1.4)
        col(ctx, OUTLINE)
        ctx.stroke()
        ellipse(ctx, 0, head_cy + head_ry * 0.12, head_rx * 1.1, head_ry * 1.12)
        ctx.set_line_width(ow)
        col(ctx, shade(O['jacket'] or O['shirt'], 0.7), 0.7)
        ctx.stroke()
        ctx.restore()
    elif hood_up and back:
        ellipse(ctx, 0, head_cy - head_ry * 0.1, head_rx * 1.38, head_ry * 1.3)
        col(ctx, O['jacket'] or O['shirt'])
        ctx.fill()
    ctx.restore()
    return dict(head=(x, y + head_cy), u=u)


def draw_head(ctx, P, O, cx, cy, rx, ry, facing, t, expr, phase, gaze, talk):
    skin = P.skin
    skin_d = shade(skin, 0.82)
    back = facing == 'back'
    fo = _FO_OVR[0] if _FO_OVR[0] is not None else {'front': 0.0, 'back': 0.0, 'l': -0.28, 'r': 0.28}[facing]
    u = rx / 8.2
    # ears
    for k in (-1, 1):
        if fo * k > 0.1:
            continue  # ear on the turned-toward side is hidden in 3/4 view
        ex_ = cx + k * rx * (0.97 if fo == 0 else 0.86)
        _o = max(0.6, 0.5 * u * INK_K)
        _es = getattr(P, 'ear_style', None)
        if _es in ('pointy', 'elf'):
            # pointed ear: rounded lobe, tip sweeping up and out (elf ears longer)
            _L = 0.55 if _es == 'elf' else 0.32
            ctx.move_to(ex_ - k * rx * 0.05, cy + ry * 0.28)
            ctx.curve_to(ex_ + k * rx * 0.22, cy + ry * 0.3, ex_ + k * rx * 0.2, cy - ry * 0.05, ex_ + k * rx * (0.12 + _L), cy - ry * (0.18 + _L * 0.5))
            ctx.curve_to(ex_ + k * rx * 0.02, cy - ry * 0.15, ex_ - k * rx * 0.08, cy - ry * 0.1, ex_ - k * rx * 0.05, cy + ry * 0.28)
            ctx.close_path(); col(ctx, skin); ctx.fill_preserve(); ctx.set_line_width(_o * 1.6); col(ctx, OUTLINE); ctx.stroke()
            fill_ellipse(ctx, ex_ + k * rx * 0.05, cy + ry * 0.05, rx * 0.06, ry * 0.12, skin_d)
        else:
            _sz = EAR_STYLES.get(_es, 1.0)
            fill_ellipse(ctx, ex_, cy + ry * 0.05, rx * 0.2 * _sz + _o, ry * 0.24 * _sz + _o, OUTLINE)
            fill_ellipse(ctx, ex_, cy + ry * 0.05, rx * 0.2 * _sz, ry * 0.24 * _sz, skin)
            fill_ellipse(ctx, ex_ + (k * rx * 0.03), cy + ry * 0.05, rx * 0.1 * _sz, ry * 0.14 * _sz, skin_d)
        if P.earrings and not back:
            ec = '#f2c14e' if 'gold' in P.earrings else '#e8eef7'
            if 'hoop' in P.earrings:
                ctx.arc(ex_, cy + ry * 0.36, rx * 0.12, 0, 2 * PI)
                ctx.set_line_width(0.7 * u)
                col(ctx, ec)
                ctx.stroke()
            else:
                fill_ellipse(ctx, ex_, cy + ry * 0.3, rx * 0.07, rx * 0.07, ec)
    # head shape
    ctx.save()
    _tw, _ck, _cky, _jx, _jy, _cw, _chy = FACE_SHAPES.get(getattr(P, 'face_shape', None) or 'oval', FACE_SHAPES['oval'])
    ctx.move_to(cx, cy - ry)
    ctx.curve_to(cx + rx * _tw, cy - ry, cx + rx * _ck, cy + ry * _cky, cx + rx * _jx, cy + ry * _jy)
    ctx.curve_to(cx + rx * (_jx - 0.22 + _cw * 0.4), cy + ry * (_chy - 0.07), cx + rx * _cw, cy + ry * _chy, cx, cy + ry * _chy)
    ctx.curve_to(cx - rx * _cw, cy + ry * _chy, cx - rx * (_jx - 0.22 + _cw * 0.4), cy + ry * (_chy - 0.07), cx - rx * _jx, cy + ry * _jy)
    ctx.curve_to(cx - rx * _ck, cy + ry * _cky, cx - rx * _tw, cy - ry, cx, cy - ry)
    ctx.close_path()
    col(ctx, skin)
    ctx.fill_preserve()
    ctx.set_line_width(max(0.6, 0.5 * u * INK_K) * 1.6)
    col(ctx, OUTLINE)
    ctx.stroke_preserve()
    ctx.clip()
    # side shading
    g = cairo.LinearGradient(cx - rx, cy, cx + rx, cy)
    r_, g_, b_ = shade(skin, 0.78)
    g.add_color_stop_rgba(0, r_, g_, b_, 0.0)
    g.add_color_stop_rgba(0.75, r_, g_, b_, 0.0)
    g.add_color_stop_rgba(1, r_, g_, b_, 0.45)
    ctx.rectangle(cx - rx * 1.2, cy - ry * 1.2, rx * 2.4, ry * 2.4)
    ctx.set_source(g)
    ctx.fill()
    ctx.restore()

    if not back and not MEASURE['on']:
        fb_ = _dev_box(ctx, cx - rx * 0.95, cy - ry * 0.75, cx + rx * 0.95, cy + ry * 1.05)
        FACE_BOXES.append(fb_)
    if AUDIT['on'] and not back:
        if fb_[0] < SAFE_BOX[0] or fb_[1] < SAFE_BOX[1] or fb_[2] > SAFE_BOX[2] or fb_[3] > SAFE_BOX[3]:
            SAFE_HITS.append('<face %d,%d>' % (round(fb_[0], -1), round(fb_[1], -1)))
    hc = P.hair_color
    # ------------------------------------------------ hair on head
    hair = P.hair
    _xh = hair
    hair, _hl_over = HAIR_BASE.get(hair, (hair, None))
    if back:
        if hair == 'bald':
            fill_ellipse(ctx, cx - rx * 0.3, cy - ry * 0.55, rx * 0.35, ry * 0.18, '#ffffff', 0.18)
        else:
            ctx.save()
            ellipse(ctx, cx, cy - ry * 0.05, rx * 1.02, ry * 1.0)
            ctx.clip()
            top = cy + ry * (0.45 if hair not in ('fade', 'short', 'gray_short') else 0.2)
            rect(ctx, cx - rx * 1.2, cy - ry * 1.2, rx * 2.4, top - (cy - ry * 1.2), hc)
            if hair == 'fade':
                vgrad(ctx, cx - rx * 1.2, top - ry * 0.4, rx * 2.4, ry * 0.6,
                      [(0, hc, 1), (1, hc, 0)])
            if hair in ('cornrows',):
                for i in range(-3, 4):
                    line(ctx, cx + i * rx * 0.25, cy - ry, cx + i * rx * 0.25, top, 0.6 * u, shade(hc, 1.5), 0.6)
            ctx.restore()
            if hair == 'bun':
                fill_ellipse(ctx, cx, cy - ry * 0.95, rx * 0.4, ry * 0.3, hc)
            if hair == 'ponytail':
                fill_ellipse(ctx, cx, cy + ry * 0.3, rx * 0.25, ry * 0.7, hc)
    else:
        if hair == 'bald':
            fill_ellipse(ctx, cx - rx * 0.3 + fo * rx, cy - ry * 0.62, rx * 0.38, ry * 0.17, '#ffffff', 0.28)
            fill_ellipse(ctx, cx - rx * 0.05 + fo * rx, cy - ry * 0.78, rx * 0.12, ry * 0.06, '#ffffff', 0.35)
        elif hair == 'long_sidepart':
            # crown + deep side part, swoop across forehead, face-framing strands
            ow_ = max(0.6, 0.5 * u * INK_K)
            part_x = cx - rx * 0.38 + fo * rx * 0.5
            def crown():
                ctx.move_to(cx - rx * 1.12, cy + ry * 0.55)
                ctx.curve_to(cx - rx * 1.25, cy - ry * 0.6, cx - rx * 0.9, cy - ry * 1.2, part_x, cy - ry * 1.12)
                ctx.curve_to(cx + rx * 0.6, cy - ry * 1.2, cx + rx * 1.28, cy - ry * 0.6, cx + rx * 1.12, cy + ry * 0.75)
                ctx.line_to(cx + rx * 0.86, cy + ry * 0.7)
                ctx.curve_to(cx + rx * 0.92, cy - ry * 0.05, cx + rx * 0.5, cy - ry * 0.45, cx - rx * 0.05, cy - ry * 0.48)
                ctx.curve_to(cx - rx * 0.5, cy - ry * 0.6, part_x - rx * 0.2, cy - ry * 0.9, part_x, cy - ry * 0.98)
                ctx.curve_to(cx - rx * 0.75, cy - ry * 0.7, cx - rx * 0.88, cy - ry * 0.1, cx - rx * 0.86, cy + ry * 0.55)
                ctx.close_path()
            crown()
            col(ctx, hc)
            ctx.fill_preserve()
            ctx.set_line_width(ow_ * 1.3)
            col(ctx, OUTLINE)
            ctx.stroke()
            # part line + shine
            line(ctx, part_x, cy - ry * 1.1, part_x + rx * 0.05, cy - ry * 0.98, 0.5 * u, shade(hc, 0.5))
            ctx.move_to(cx + rx * 0.05, cy - ry * 0.95)
            ctx.curve_to(cx + rx * 0.45, cy - ry * 0.98, cx + rx * 0.75, cy - ry * 0.7, cx + rx * 0.85, cy - ry * 0.3)
            ctx.set_line_width(1.2 * u)
            col(ctx, shade(hc, 2.4), 0.35)
            ctx.stroke()
        elif hair in ('short', 'fade', 'gray_short', 'cornrows', 'long', 'locs', 'braids_long',
                      'afro', 'bun', 'ponytail', 'curly', 'waves', 'buzz', 'edgeup', 'jheri', 'waves_long',
                      'sidepart', 'pixie', 'long_bangs'):
            ctx.save()
            ellipse(ctx, cx, cy - ry * 0.05, rx * 1.03, ry * 1.0)
            ctx.clip()
            hl = {'short': 0.42, 'fade': 0.42, 'gray_short': 0.45, 'cornrows': 0.5, 'long': 0.55,
                  'locs': 0.55, 'braids_long': 0.55, 'afro': 0.5, 'bun': 0.5, 'ponytail': 0.5,
                  'curly': 0.5, 'waves': 0.42, 'buzz': 0.44, 'edgeup': 0.4, 'jheri': 0.5, 'waves_long': 0.6,
                  'sidepart': 0.46, 'pixie': 0.5, 'long_bangs': 0.4}[hair]
            if _hl_over is not None:
                hl = _hl_over
            ctx.move_to(cx - rx * 1.2, cy - ry * 1.2)
            ctx.line_to(cx + rx * 1.2, cy - ry * 1.2)
            ctx.line_to(cx + rx * 1.2, cy - ry * 0.05)
            ctx.line_to(cx + rx * 0.92, cy - ry * 0.05)
            ctx.curve_to(cx + rx * 0.8, cy - ry * (hl + 0.05), cx + rx * 0.5 + fo * rx, cy - ry * hl,
                         cx + fo * rx * 0.5, cy - ry * hl)
            ctx.curve_to(cx - rx * 0.5 + fo * rx, cy - ry * hl, cx - rx * 0.8, cy - ry * (hl + 0.05),
                         cx - rx * 0.92, cy - ry * 0.05)
            ctx.line_to(cx - rx * 1.2, cy - ry * 0.05)
            ctx.close_path()
            col(ctx, hc)
            ctx.fill()
            if hair == 'buzz':
                rng_ = random.Random(7)
                for k in range(40):
                    bx_ = cx + rng_.uniform(-rx, rx)
                    by_ = cy - ry * rng_.uniform(0.5, 1.0)
                    fill_ellipse(ctx, bx_, by_, 0.25 * u, 0.25 * u, shade(hc, 0.55) if sum(hx(hc)) > 1.8 else shade(hc, 1.6), 0.5)
            if hair == 'edgeup':
                # crisp line-up: squared temples and sideburns
                for k in (-1, 1):
                    ctx.move_to(cx + k * rx * 0.95, cy - ry * 0.05)
                    ctx.line_to(cx + k * rx * 0.72, cy - ry * 0.05)
                    ctx.line_to(cx + k * rx * 0.7, cy - ry * 0.32)
                    ctx.line_to(cx + k * rx * 0.5, cy - ry * 0.4)
                    ctx.line_to(cx + k * rx * 0.95, cy - ry * 0.5)
                    ctx.close_path()
                    col(ctx, hc)
                    ctx.fill()
                line(ctx, cx - rx * 0.5, cy - ry * 0.4, cx + rx * 0.5, cy - ry * 0.4, 0.45 * u, shade(hc, 0.4), 0.9)
            if hair == 'fade':
                for k in (-1, 1):
                    g = cairo.LinearGradient(cx + k * rx * 0.75, 0, cx + k * rx * 1.0, 0)
                    r_, g_, b_ = hx(skin)
                    g.add_color_stop_rgba(0, r_, g_, b_, 0)
                    g.add_color_stop_rgba(1, r_, g_, b_, 0.55)
                    ctx.rectangle(cx + min(k * rx * 0.75, k * rx * 1.05), cy - ry * 0.7, rx * 0.3, ry * 0.7)
                    ctx.set_source(g)
                    ctx.fill()
            if hair == 'sidepart':
                # neat side part: part line on the left, combed swoop to the right with shine
                px_ = cx - rx * 0.42 + fo * rx * 0.5
                line(ctx, px_, cy - ry * 1.05, px_ + rx * 0.08, cy - ry * 0.5, 0.45 * u, shade(hc, 1.9), 0.5)
                for j in range(3):
                    ctx.move_to(px_ + rx * 0.12, cy - ry * (0.62 + j * 0.13))
                    ctx.curve_to(cx + rx * 0.2, cy - ry * (0.8 + j * 0.1), cx + rx * 0.6, cy - ry * (0.7 + j * 0.08), cx + rx * 0.9, cy - ry * (0.35 + j * 0.1))
                    ctx.set_line_width(0.5 * u)
                    col(ctx, shade(hc, 1.8), 0.22)
                    ctx.stroke()
            if hair == 'pixie':
                # short cropped cut with a soft side-swept fringe
                ctx.move_to(cx - rx * 0.95, cy - ry * 0.35)
                ctx.curve_to(cx - rx * 0.6, cy - ry * 0.75, cx + rx * 0.1, cy - ry * 0.55, cx + rx * 0.55 + fo * rx * 0.4, cy - ry * 0.3)
                ctx.curve_to(cx + rx * 0.2, cy - ry * 0.6, cx - rx * 0.4, cy - ry * 0.95, cx - rx * 0.95, cy - ry * 0.7)
                ctx.close_path()
                col(ctx, hc)
                ctx.fill()
            if hair == 'long_bangs':
                # full straight bangs across the forehead
                ctx.move_to(cx - rx * 0.92, cy - ry * 0.1)
                for k in range(9):
                    xx_ = cx - rx * 0.92 + (k + 0.5) * rx * 1.84 / 9 + fo * rx * 0.3
                    ctx.line_to(xx_, cy - ry * (0.28 + 0.06 * (k % 2)))
                ctx.line_to(cx + rx * 0.92, cy - ry * 0.1)
                ctx.line_to(cx + rx * 0.92, cy - ry * 0.8)
                ctx.line_to(cx - rx * 0.92, cy - ry * 0.8)
                ctx.close_path()
                col(ctx, hc)
                ctx.fill()
                for k in range(8):
                    xx_ = cx - rx * 0.8 + k * rx * 0.23 + fo * rx * 0.3
                    line(ctx, xx_, cy - ry * 0.75, xx_ + rx * 0.03, cy - ry * 0.33, 0.3 * u, shade(hc, 1.5), 0.22)
            if hair == 'cornrows':
                for i in range(-3, 4):
                    line(ctx, cx + i * rx * 0.22 + fo * rx * 0.5, cy - ry * 0.5,
                         cx + i * rx * 0.3, cy - ry * 1.1, 0.6 * u, shade(hc, 1.6), 0.55)
            if hair == 'waves':
                for i in range(3):
                    ctx.arc(cx + fo * rx * 0.5, cy + ry * 0.2, ry * (0.75 + i * 0.12), 1.2 * PI, 1.8 * PI)
                    ctx.set_line_width(0.5 * u)
                    col(ctx, shade(hc, 1.6), 0.5)
                    ctx.stroke()
            if hair == 'curly':
                for i in range(7):
                    fill_ellipse(ctx, cx - rx * 0.8 + i * rx * 0.27, cy - ry * hl, rx * 0.2, ry * 0.15, hc)
            ctx.restore()
            if hair == 'bun':
                fill_ellipse(ctx, cx, cy - ry * 1.02, rx * 0.42, ry * 0.3, hc)
            if hair == 'curly':
                for i in range(6):
                    fill_ellipse(ctx, cx - rx * 0.75 + i * rx * 0.3, cy - ry * 0.95, rx * 0.22, ry * 0.17, hc)
            if hair == 'pixie':
                for k in (-1, 1):
                    rrect(ctx, cx + k * rx * 0.93 - rx * 0.2, cy - ry * 0.55, rx * 0.4, ry * 0.85, rx * 0.18)
                    col(ctx, hc)
                    ctx.fill()
            if hair in ('long', 'long_bangs', 'locs', 'braids_long'):
                for k in (-1, 1):
                    rrect(ctx, cx + k * rx * 0.98 - rx * 0.22, cy - ry * 0.4, rx * 0.44, ry * (2.3 if hair == 'long_bangs' else 1.2), rx * 0.2)
                    col(ctx, hc)
                    ctx.fill()
            if hair == 'waves_long':
                # long layered waves falling past the shoulders, with light streaks
                for k in (-1, 1):
                    ctx.move_to(cx + k * rx * 0.75, cy - ry * 0.6)
                    ctx.curve_to(cx + k * rx * 1.45, cy - ry * 0.2, cx + k * rx * 1.25, cy + ry * 1.2, cx + k * rx * 1.6, cy + ry * 2.3)
                    ctx.curve_to(cx + k * rx * 1.2, cy + ry * 2.45, cx + k * rx * 0.95, cy + ry * 2.2, cx + k * rx * 0.85, cy + ry * 1.9)
                    ctx.curve_to(cx + k * rx * 0.95, cy + ry * 1.0, cx + k * rx * 0.7, cy + ry * 0.4, cx + k * rx * 0.88, cy - ry * 0.05)
                    ctx.close_path()
                    col(ctx, hc)
                    ctx.fill_preserve()
                    ctx.set_line_width(max(0.8, 0.45 * u))
                    col(ctx, OUTLINE, 0.8)
                    ctx.stroke()
                    for j in range(3):
                        ctx.move_to(cx + k * rx * (1.0 + j * 0.12), cy - ry * 0.1)
                        ctx.curve_to(cx + k * rx * (1.3 + j * 0.1), cy + ry * 0.6, cx + k * rx * (1.0 + j * 0.12), cy + ry * 1.3,
                                     cx + k * rx * (1.25 + j * 0.1), cy + ry * 2.1)
                        ctx.set_line_width(max(0.6, 0.35 * u))
                        col(ctx, shade(hc, 1.35), 0.7)
                        ctx.stroke()
            if hair == 'jheri':
                # wet-look jheri curl: glossy ringlets hanging past the ears to the neck
                for k in (-1, 1):
                    for j in range(6):
                        for m in range(2):
                            fill_ellipse(ctx, cx + k * rx * (0.9 + m * 0.2), cy - ry * 0.45 + j * ry * 0.2,
                                         rx * 0.19, ry * 0.12, hc)
                    for j in range(5):
                        fill_ellipse(ctx, cx + k * rx * 1.02, cy - ry * 0.42 + j * ry * 0.21, rx * 0.07, ry * 0.035, '#ffffff', 0.5)
                for i in range(7):
                    fill_ellipse(ctx, cx - rx * 0.85 + i * rx * 0.28, cy - ry * 0.95, rx * 0.2, ry * 0.15, hc)
                for i in range(4):
                    fill_ellipse(ctx, cx - rx * 0.5 + i * rx * 0.33, cy - ry * 0.98, rx * 0.06, ry * 0.03, '#ffffff', 0.55)

    if _xh in HAIR_BASE:
        hair_front(ctx, _xh, hc, cx, cy, rx, ry, fo, t, phase, back, u, P.skin)

    # hats
    hat = O.get('hat') if O else None
    if hat:
        kind, hcol = hat[0], hat[1]
        kind = HAT_ALIAS.get(kind, kind)
        _hw = max(0.8, rx * 0.035)

        def _hout(a=0.9):           # outline the current path like the rest of the chibi art, keep the path
            ctx.set_line_width(_hw); col(ctx, OUTLINE, a); ctx.stroke_preserve()
        if kind == 'beanie_pom':
            kind = 'beanie'
            _pom = True
        else:
            _pom = False
        if kind == 'beanie':
            ctx.save()
            ctx.move_to(cx - rx * 1.05, cy - ry * 0.35)
            ctx.curve_to(cx - rx * 1.05, cy - ry * 1.45, cx + rx * 1.05, cy - ry * 1.45, cx + rx * 1.05, cy - ry * 0.35)
            ctx.close_path()
            col(ctx, hcol)
            ctx.fill()
            fill_rrect(ctx, cx - rx * 1.08, cy - ry * 0.55, rx * 2.16, ry * 0.3, ry * 0.1, shade(hcol, 0.8))
            for i in range(16):
                xx = cx - rx * 1.0 + i * rx * 2.0 / 15
                line(ctx, xx, cy - ry * 0.55, xx, cy - ry * 0.26, max(0.4, rx * 0.02), shade(hcol, 0.6), 0.6)
                line(ctx, xx, cy - ry * 0.6, xx + rx * 0.05 * (1 if xx > cx else -1), cy - ry * (0.62 + 0.4 * (1 - ((xx - cx) / rx) ** 2)), max(0.4, rx * 0.02), shade(hcol, 1.2), 0.35)
            ctx.restore()
            if _pom:
                _pc = hat[2] if len(hat) > 2 else '#ffffff'
                fill_ellipse(ctx, cx, cy - ry * 1.3, rx * 0.3 + _hw, rx * 0.3 + _hw, OUTLINE, 0.85)
                fill_ellipse(ctx, cx, cy - ry * 1.3, rx * 0.3, rx * 0.3, _pc)
                for a_ in range(10):
                    an = a_ * 0.628
                    line(ctx, cx + math.cos(an) * rx * 0.12, cy - ry * 1.3 + math.sin(an) * rx * 0.12,
                         cx + math.cos(an) * rx * 0.28, cy - ry * 1.3 + math.sin(an) * rx * 0.28, max(0.5, rx * 0.025), shade(_pc, 0.8), 0.6)
        elif kind == 'police':
            # peaked police cap: crown, band, badge, black visor
            ctx.move_to(cx - rx * 1.05, cy - ry * 0.55)
            ctx.curve_to(cx - rx * 1.35, cy - ry * 1.55, cx + rx * 1.35, cy - ry * 1.55, cx + rx * 1.05, cy - ry * 0.55)
            ctx.close_path()
            col(ctx, OUTLINE)
            ctx.set_line_width(max(1.0, rx * 0.06))
            ctx.stroke_preserve()
            col(ctx, hcol)
            ctx.fill()
            fill_rrect(ctx, cx - rx * 1.07, cy - ry * 0.78, rx * 2.14, ry * 0.26, ry * 0.06, '#0d0d0d')
            if not back:
                star(ctx, cx + fo * rx * 0.5, cy - ry * 1.02, rx * 0.2, rx * 0.11, 7, 0, '#f2c14e')
                ellipse(ctx, cx + fo * rx * 0.9, cy - ry * 0.52, rx * (1.0 if fo == 0 else 0.85), ry * 0.13)
                col(ctx, '#0a0a0a')
                ctx.fill()
        elif kind in ('cap', 'cap_text'):
            ctx.move_to(cx - rx * 1.02, cy - ry * 0.4)
            ctx.curve_to(cx - rx * 1.02, cy - ry * 1.35, cx + rx * 1.02, cy - ry * 1.35, cx + rx * 1.02, cy - ry * 0.4)
            ctx.close_path()
            col(ctx, hcol)
            ctx.fill()
            if not back:
                d = 1 if fo >= 0 else -1
                ellipse(ctx, cx + fo * rx * 1.6, cy - ry * 0.42, rx * (0.95 if fo == 0 else 0.8), ry * 0.16)
                col(ctx, shade(hcol, 0.75))
                ctx.fill()
            for k in (-0.45, 0.0, 0.45):
                ctx.move_to(cx + k * rx * 0.3, cy - ry * 1.12)
                ctx.curve_to(cx + k * rx * 0.9, cy - ry * 0.95, cx + k * rx * 1.6, cy - ry * 0.6, cx + k * rx * 1.9, cy - ry * 0.42)
                ctx.set_line_width(max(0.5, rx * 0.03))
                col(ctx, shade(hcol, 1.5), 0.6)
                ctx.stroke()
            fill_ellipse(ctx, cx, cy - ry * 1.12, rx * 0.1, ry * 0.06, shade(hcol, 1.3))
            if kind == 'cap_text' and not back and len(hat) > 2:
                # lettered front panel, e.g. the old-english word on a plain black cap (no team logos)
                _fs = rx * (0.42 if len(hat[2]) <= 4 else 2.3 / max(5, len(hat[2])))
                text(ctx, hat[2], cx + fo * rx * 0.35, cy - ry * 0.8, _fs, hat[3] if len(hat) > 3 else '#ffffff',
                     family=hat[4] if len(hat) > 4 else 'UnifrakturMaguntia')
        elif kind == 'bandana':
            ctx.move_to(cx - rx * 1.04, cy - ry * 0.3)
            ctx.curve_to(cx - rx * 1.04, cy - ry * 1.3, cx + rx * 1.04, cy - ry * 1.3, cx + rx * 1.04, cy - ry * 0.3)
            ctx.close_path()
            col(ctx, hcol)
            ctx.fill()
            for i in range(5):
                fill_ellipse(ctx, cx - rx * 0.6 + i * rx * 0.3, cy - ry * 0.7, rx * 0.06, rx * 0.06, '#ffffff', 0.8)
            # knot
            kx = cx - rx * 0.9 if not back else cx
            poly(ctx, [(kx, cy - ry * 0.55), (kx - rx * 0.5, cy - ry * 0.2), (kx - rx * 0.2, cy - ry * 0.75)], hcol)
        elif kind == 'kangol':
            ctx.move_to(cx - rx * 1.12, cy - ry * 0.42)
            ctx.curve_to(cx - rx * 1.15, cy - ry * 1.42, cx + rx * 1.15, cy - ry * 1.42, cx + rx * 1.12, cy - ry * 0.42)
            ctx.close_path()
            col(ctx, hcol)
            ctx.fill_preserve()
            ctx.set_line_width(max(0.6, 0.5 * u * INK_K) * 1.2)
            col(ctx, OUTLINE)
            ctx.stroke()
            fill_ellipse(ctx, cx, cy - ry * 0.42, rx * 1.3, ry * 0.13, shade(hcol, 0.8))
            ctx.save()
            ctx.move_to(cx - rx * 1.12, cy - ry * 0.42)
            ctx.curve_to(cx - rx * 1.15, cy - ry * 1.42, cx + rx * 1.15, cy - ry * 1.42, cx + rx * 1.12, cy - ry * 0.42)
            ctx.close_path(); ctx.clip()
            for i in range(5):
                ctx.move_to(cx - rx * 1.0, cy - ry * (0.55 + i * 0.16))
                ctx.curve_to(cx - rx * 0.4, cy - ry * (0.6 + i * 0.16), cx + rx * 0.4, cy - ry * (0.6 + i * 0.16), cx + rx * 1.0, cy - ry * (0.55 + i * 0.16))
                ctx.set_line_width(max(0.4, rx * 0.025))
                col(ctx, shade(hcol, 1.25), 0.5)
                ctx.stroke()
            ctx.restore()
        elif kind == 'cap_back':
            ctx.move_to(cx - rx * 1.03, cy - ry * 0.4)
            ctx.curve_to(cx - rx * 1.03, cy - ry * 1.38, cx + rx * 1.03, cy - ry * 1.38, cx + rx * 1.03, cy - ry * 0.4)
            ctx.close_path()
            col(ctx, hcol)
            ctx.fill_preserve()
            ctx.set_line_width(max(0.6, 0.5 * u * INK_K) * 1.2)
            col(ctx, OUTLINE)
            ctx.stroke()
            if not back:
                # back opening + strap now on the forehead
                ctx.arc(cx, cy - ry * 0.4, rx * 0.32, PI, 2 * PI)
                ctx.close_path()
                col(ctx, shade(P.hair_color if P.hair != 'bald' else P.skin, 1.0))
                ctx.fill()
                rect(ctx, cx - rx * 0.34, cy - ry * 0.46, rx * 0.68, ry * 0.07, shade(hcol, 0.6))
                fill_rrect(ctx, cx - rx * 0.1, cy - ry * 0.5, rx * 0.2, ry * 0.12, rx * 0.03, '#c9ccd1')
            else:
                fill_ellipse(ctx, cx, cy - ry * 0.4, rx * 0.95, ry * 0.16, shade(hcol, 0.75))
            fill_ellipse(ctx, cx, cy - ry * 1.15, rx * 0.1, ry * 0.06, shade(hcol, 1.3))
        elif kind == 'cap_tilt':
            ctx.save()
            ctx.translate(cx, cy - ry * 0.6)
            ctx.rotate(0.28)
            ctx.move_to(-rx * 1.03, ry * 0.2)
            ctx.curve_to(-rx * 1.03, -ry * 0.8, rx * 1.03, -ry * 0.8, rx * 1.03, ry * 0.2)
            ctx.close_path()
            col(ctx, hcol)
            ctx.fill_preserve()
            ctx.set_line_width(max(0.6, 0.5 * u * INK_K) * 1.2)
            col(ctx, OUTLINE)
            ctx.stroke()
            if not back:
                ellipse(ctx, rx * 0.95, ry * 0.18, rx * 0.75, ry * 0.15)
                col(ctx, shade(hcol, 0.7))
                ctx.fill_preserve()
                col(ctx, OUTLINE)
                ctx.set_line_width(max(0.6, 0.5 * u * INK_K))
                ctx.stroke()
            for k in (-0.45, 0.0, 0.45):
                ctx.move_to(k * rx * 0.3, -ry * 0.55)
                ctx.curve_to(k * rx * 0.9, -ry * 0.35, k * rx * 1.6, -ry * 0.05, k * rx * 1.9, ry * 0.15)
                ctx.set_line_width(max(0.5, rx * 0.03))
                col(ctx, shade(hcol, 1.5), 0.6)
                ctx.stroke()
            ctx.restore()
        elif kind == 'bandana_front':
            ctx.move_to(cx - rx * 1.05, cy - ry * 0.28)
            ctx.curve_to(cx - rx * 1.05, cy - ry * 1.3, cx + rx * 1.05, cy - ry * 1.3, cx + rx * 1.05, cy - ry * 0.28)
            ctx.close_path()
            col(ctx, hcol)
            ctx.fill()
            for k in (-1, 1):
                ctx.move_to(cx + k * rx * 0.08, cy - ry * 1.0)
                ctx.curve_to(cx + k * rx * 0.35, cy - ry * 1.32, cx + k * rx * 0.62, cy - ry * 1.3, cx + k * rx * 0.7, cy - ry * 1.18)
                ctx.curve_to(cx + k * rx * 0.55, cy - ry * 1.12, cx + k * rx * 0.3, cy - ry * 1.05, cx + k * rx * 0.1, cy - ry * 0.9)
                ctx.close_path()
                col(ctx, hcol)
                ctx.fill()
            fill_ellipse(ctx, cx, cy - ry * 1.0, rx * 0.28, ry * 0.2, hcol)
            # paisley print
            ctx.save()
            ctx.move_to(cx - rx * 1.05, cy - ry * 0.28)
            ctx.curve_to(cx - rx * 1.05, cy - ry * 1.3, cx + rx * 1.05, cy - ry * 1.3, cx + rx * 1.05, cy - ry * 0.28)
            ctx.close_path()
            ctx.clip()
            for i, (px_, py_) in enumerate(((-0.65, -0.45), (-0.2, -0.75), (0.3, -0.5), (0.7, -0.62), (0.0, -0.98), (-0.55, -0.85), (0.55, -0.95))):
                ctx.save()
                ctx.translate(cx + px_ * rx, cy + py_ * ry)
                ctx.rotate(0.6 + i * 0.9)
                ctx.move_to(0, -rx * 0.13)
                ctx.curve_to(rx * 0.14, -rx * 0.12, rx * 0.12, rx * 0.12, 0, rx * 0.1)
                ctx.curve_to(-rx * 0.1, rx * 0.05, -rx * 0.05, -rx * 0.06, rx * 0.05, -rx * 0.22)
                ctx.close_path()
                ctx.set_line_width(max(0.5, rx * 0.025))
                col(ctx, '#ffffff', 0.95)
                ctx.stroke()
                fill_ellipse(ctx, rx * 0.02, rx * 0.0, rx * 0.03, rx * 0.03, '#ffffff', 0.95)
                ctx.restore()
            for i in range(14):
                a_ = i * 0.7
                fill_ellipse(ctx, cx + math.cos(a_) * rx * 0.85, cy - ry * 0.4 - abs(math.sin(a_)) * ry * 0.6, rx * 0.025, rx * 0.025, '#ffffff', 0.9)
            ctx.restore()
            # band edge
            ctx.move_to(cx - rx * 1.05, cy - ry * 0.3)
            ctx.curve_to(cx - rx * 0.5, cy - ry * 0.42, cx + rx * 0.5, cy - ry * 0.42, cx + rx * 1.05, cy - ry * 0.3)
            ctx.set_line_width(max(0.6, rx * 0.04))
            col(ctx, '#ffffff', 0.7)
            ctx.stroke()
        elif kind == 'fedora':
            fill_ellipse(ctx, cx, cy - ry * 0.55, rx * 1.55, ry * 0.2, hcol)
            fill_rrect(ctx, cx - rx * 0.85, cy - ry * 1.35, rx * 1.7, ry * 0.85, rx * 0.3, hcol)
            rect(ctx, cx - rx * 0.85, cy - ry * 0.75, rx * 1.7, ry * 0.15, shade(hcol, 0.6))
        else:
            draw_headgear(ctx, kind, hat, hcol, cx, cy, rx, ry, fo, back, t, phase, _hout, _hw)

    if back:
        return

    # ------------------------------------------------ face features
    fx = cx + fo * rx
    # expression params
    e = expr
    if talk:
        e = e
    if expr == 'pain':
        expr = 'pain'
    brow_tilt = {'pain': 0.4, 'happy': -0.05, 'neutral': 0, 'sad': 0.35, 'shock': -0.15, 'angry': -0.4,
                 'cheer': -0.1, 'talk': 0, 'serious': -0.15, 'worried': 0.3}.get(e, 0)
    brow_raise = {'shock': 0.1, 'happy': 0.03, 'cheer': 0.05, 'sad': 0.02, 'worried': 0.04}.get(e, 0)
    eye_open = {'pain': 0.12, 'shock': 1.25, 'angry': 0.8, 'sad': 0.85, 'happy': 0.9, 'cheer': 0.8, 'serious': 0.85}.get(e, 1.0)
    _REF = STYLE.get('face') == 'ref'
    if not _REF:
        # blink
        bl = (t * 0.33 + phase * 0.37) % 1.0
        if bl < 0.045:
            eye_open *= 0.1
        ey = cy + ry * 0.04
        esx = rx * 0.38
        _ek = STYLE.get('eye', 1.22) if STYLE['head'] > 1.0 else 1.0
        erx = rx * 0.21 * _ek
        ery = ry * 0.125 * eye_open * _ek
        gx, gy = gaze if gaze else (fo * 1.2, 0)
        for k in (-1, 1):
            exx = fx + k * esx * (1 - abs(fo) * 0.35 * (1 if fo * k < 0 else -0.2))
            # white
            fill_ellipse(ctx, exx, ey, erx, max(ery, 0.3 * u), '#ffffff')
            if ery > 0.6 * u:
                ctx.save()
                ellipse(ctx, exx, ey, erx, ery)
                ctx.clip()
                ix = exx + gx * erx * 0.4
                iy = ey + gy * ery * 0.4
                _ir = 0.72 if STYLE['head'] > 1.5 else 0.55
                fill_ellipse(ctx, ix, iy, erx * _ir, erx * _ir, P.eye)
                fill_ellipse(ctx, ix, iy + erx * 0.08, erx * _ir * 0.75, erx * _ir * 0.6, shade(P.eye, 1.35), 0.5)
                fill_ellipse(ctx, ix, iy, erx * _ir * 0.5, erx * _ir * 0.5, '#0b0b0b')
                fill_ellipse(ctx, ix - erx * 0.22, iy - erx * 0.24, erx * 0.17, erx * 0.17, '#ffffff')
                if STYLE['head'] > 1.5:
                    fill_ellipse(ctx, ix + erx * 0.2, iy + erx * 0.2, erx * 0.08, erx * 0.08, '#ffffff', 0.9)
                # upper lid shade
                rect(ctx, exx - erx, ey - ery * 1.1, erx * 2, ery * 0.35, skin_d, 0.5)
                ctx.restore()
            # upper lid line
            ctx.save()
            ctx.translate(exx, ey)
            ctx.scale(erx, max(ery, 0.3 * u))
            ctx.arc(0, 0, 1, 1.08 * PI, 1.92 * PI)
            ctx.restore()
            ctx.set_line_width(0.8 * u * (1.3 if P.lashes else 1))
            col(ctx, '#1a0f0a')
            ctx.stroke()
            if P.lashes:
                for j in range(3):
                    a0 = 1.2 * PI + j * 0.25 * PI
                    px_ = exx + math.cos(a0) * erx
                    py_ = ey + math.sin(a0) * max(ery, 0.3 * u)
                    line(ctx, px_, py_, px_ + math.cos(a0) * 1.2 * u, py_ + math.sin(a0) * 1.2 * u, 0.4 * u, '#1a0f0a')
            # brows
            by = cy - ry * (0.2 + brow_raise)
            inner = exx - k * erx * 0.9
            outer = exx + k * erx * 1.1
            bi = by + brow_tilt * ry * 0.12 * (1)
            bo = by - brow_tilt * ry * 0.05
            if e == 'sad' or e == 'worried':
                bi, bo = by - ry * 0.06, by + ry * 0.03
            ctx.move_to(inner, bi)
            ctx.curve_to(lerp(inner, outer, 0.4), min(bi, bo) - ry * 0.05, lerp(inner, outer, 0.7),
                         min(bi, bo) - ry * 0.04, outer, bo)
            ctx.set_line_width(1.5 * u * P.brow * (0.7 if STYLE['head'] > 1.5 else 1.0))
            ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            col(ctx, '#d9d9d9' if P.hair == 'gray_short' and P.age > 0 else shade(P.hair_color if P.hair != 'bald' else '#1a1110', 0.9))
            ctx.stroke()
        if P.glasses:
            for k in (-1, 1):
                exx = fx + k * esx
                rrect(ctx, exx - erx * 1.35, ey - ry * 0.17, erx * 2.7, ry * 0.33, 1.2 * u)
                ctx.set_line_width(0.7 * u)
                col(ctx, '#222222')
                ctx.stroke()
            line(ctx, fx - esx + erx * 1.35, ey, fx + esx - erx * 1.35, ey, 0.6 * u, '#222222')
        # nose
        ny = cy + ry * 0.33
        nx = fx + fo * rx * 0.25
        ctx.move_to(nx - rx * 0.03, cy + ry * 0.05)
        ctx.curve_to(nx + fo * rx * 0.3, ny - ry * 0.05, nx + rx * 0.14 * (1 if fo >= 0 else -1), ny, nx, ny + ry * 0.05)
        ctx.set_line_width(0.7 * u)
        col(ctx, shade(skin, 0.68))
        ctx.stroke()
        ellipse(ctx, nx, ny, rx * 0.2, ry * 0.08)
        col(ctx, shade(skin, 0.9))
        ctx.fill()
        fill_ellipse(ctx, nx - rx * 0.1, ny + ry * 0.02, rx * 0.05, ry * 0.03, shade(skin, 0.5))
        fill_ellipse(ctx, nx + rx * 0.1, ny + ry * 0.02, rx * 0.05, ry * 0.03, shade(skin, 0.5))
    else:
        ey, esx, erx = _face_ref_upper(ctx, P, O, cx, cy, rx, ry, fo, fx, t, e, phase, gaze, u, skin)
    # facial hair
    bc = P.beard_color
    if P.facial in FACIAL_EXTRA:
        draw_facial_extra(ctx, P.facial, bc, cx, cy, rx, ry, fx, u, 'under')
    if P.facial in ('goatee', 'beard', 'mustache', 'gray_beard', 'stubble', 'thin_mustache'):
        if P.facial in ('beard', 'gray_beard'):
            ctx.save()
            ctx.move_to(cx - rx * 0.86, cy + ry * 0.3)
            ctx.curve_to(cx - rx * 0.8, cy + ry * 1.12, cx + rx * 0.8, cy + ry * 1.12, cx + rx * 0.86, cy + ry * 0.3)
            ctx.line_to(cx + rx * 0.72, cy + ry * 0.62)
            ctx.curve_to(cx + rx * 0.45, cy + ry * 0.85, cx - rx * 0.45, cy + ry * 0.85, cx - rx * 0.72, cy + ry * 0.62)
            ctx.close_path()
            col(ctx, bc, 0.92)
            ctx.fill()
            ctx.restore()
        if P.facial == 'stubble':
            ctx.save()
            ctx.move_to(cx - rx * 0.8, cy + ry * 0.35)
            ctx.curve_to(cx - rx * 0.7, cy + ry * 1.05, cx + rx * 0.7, cy + ry * 1.05, cx + rx * 0.8, cy + ry * 0.35)
            ctx.close_path()
            col(ctx, bc, 0.25)
            ctx.fill()
            ctx.restore()
        if P.facial in ('goatee', 'beard', 'mustache', 'gray_beard'):
            # mustache
            ctx.move_to(fx - rx * 0.3, cy + ry * 0.58)
            ctx.curve_to(fx - rx * 0.2, cy + ry * 0.47, fx + rx * 0.2, cy + ry * 0.47, fx + rx * 0.3, cy + ry * 0.58)
            ctx.set_line_width(1.0 * u)
            col(ctx, bc)
            ctx.stroke()
        if P.facial == 'thin_mustache':
            # thin pencil mustache with a faint chin shadow
            if not _REF:
                ctx.move_to(fx - rx * 0.27, cy + ry * 0.53)
                ctx.curve_to(fx - rx * 0.16, cy + ry * 0.45, fx + rx * 0.16, cy + ry * 0.45, fx + rx * 0.27, cy + ry * 0.53)
                ctx.set_line_width(0.5 * u)
                col(ctx, bc, 0.85)
                ctx.stroke()
            fill_ellipse(ctx, fx, cy + ry * 0.93, rx * 0.12, ry * 0.05, bc, 0.35)
        if P.facial == 'goatee':
            ctx.move_to(fx - rx * 0.16, cy + ry * 0.88)
            ctx.curve_to(fx - rx * 0.14, cy + ry * 1.02, fx + rx * 0.14, cy + ry * 1.02, fx + rx * 0.16, cy + ry * 0.88)
            ctx.close_path()
            col(ctx, bc)
            ctx.fill()
            line(ctx, fx - rx * 0.31, cy + ry * 0.6, fx - rx * 0.2, cy + ry * 0.86, 0.5 * u, bc, 0.8)
            line(ctx, fx + rx * 0.31, cy + ry * 0.6, fx + rx * 0.2, cy + ry * 0.86, 0.5 * u, bc, 0.8)
    if not _REF:
        # mouth
        my = cy + ry * 0.68
        mw = rx * 0.34
        lip = P.lips
        open_amt = 0
        lv_ = LIP['fn'](P) if LIP['fn'] else None   # lip sync: real voice loudness drives the mouth
        if lv_ is not None:
            open_amt = 0.15 + 0.75 * lv_ if lv_ > 0.06 else 0
            e = 'talk' if lv_ > 0.06 else ('neutral' if e in ('shock', 'cheer', 'talk', 'pain') else e)
        elif e in ('shock',):
            open_amt = 0.9
        elif e == 'pain':
            open_amt = 0.45
        elif e in ('cheer',):
            open_amt = 0.8
        elif e == 'talk' or talk:
            open_amt = 0.35 + 0.35 * abs(math.sin(t * 11 + phase))
        elif e == 'angry':
            open_amt = 0.25
        if open_amt > 0.05:
            if e == 'shock':
                fill_ellipse(ctx, fx, my + ry * 0.03, mw * 0.55, ry * 0.12 * open_amt + 0.5 * u, '#4a1414')
                ellipse(ctx, fx, my + ry * 0.03, mw * 0.55, ry * 0.12 * open_amt + 0.5 * u)
                ctx.set_line_width(1.0 * u)
                col(ctx, lip)
                ctx.stroke()
            else:
                ctx.save()
                ctx.move_to(fx - mw, my)
                ctx.curve_to(fx - mw * 0.5, my - ry * 0.03, fx + mw * 0.5, my - ry * 0.03, fx + mw, my)
                ctx.curve_to(fx + mw * 0.6, my + ry * 0.22 * open_amt, fx - mw * 0.6, my + ry * 0.22 * open_amt, fx - mw, my)
                ctx.close_path()
                col(ctx, '#4a1414')
                ctx.fill_preserve()
                ctx.clip()
                rect(ctx, fx - mw, my - ry * 0.05, mw * 2, ry * 0.07, '#ffffff')
                fill_ellipse(ctx, fx, my + ry * 0.2 * open_amt, mw * 0.5, ry * 0.07, '#c45a5a')
                ctx.restore()
                ctx.move_to(fx - mw, my)
                ctx.curve_to(fx - mw * 0.5, my - ry * 0.03, fx + mw * 0.5, my - ry * 0.03, fx + mw, my)
                ctx.curve_to(fx + mw * 0.6, my + ry * 0.22 * open_amt, fx - mw * 0.6, my + ry * 0.22 * open_amt, fx - mw, my)
                ctx.close_path()
                ctx.set_line_width(0.9 * u)
                col(ctx, lip)
                ctx.stroke()
        else:
            curve = {'happy': 0.09, 'neutral': 0.0, 'sad': -0.07, 'serious': -0.02, 'worried': -0.05,
                     'angry': -0.04}.get(e, 0.0)
            # upper lip
            ctx.move_to(fx - mw, my - curve * ry * 0.4)
            ctx.curve_to(fx - mw * 0.4, my - ry * 0.07, fx - mw * 0.1, my - ry * 0.06, fx, my - ry * 0.045)
            ctx.curve_to(fx + mw * 0.1, my - ry * 0.06, fx + mw * 0.4, my - ry * 0.07, fx + mw, my - curve * ry * 0.4)
            ctx.curve_to(fx + mw * 0.3, my + curve * ry * 0.9, fx - mw * 0.3, my + curve * ry * 0.9, fx - mw, my - curve * ry * 0.4)
            ctx.close_path()
            col(ctx, shade(lip, 0.85))
            ctx.fill()
            # lower lip
            ctx.move_to(fx - mw * 0.85, my - curve * ry * 0.3)
            ctx.curve_to(fx - mw * 0.4, my + ry * 0.11 + curve * ry * 0.5, fx + mw * 0.4, my + ry * 0.11 + curve * ry * 0.5,
                         fx + mw * 0.85, my - curve * ry * 0.3)
            ctx.curve_to(fx + mw * 0.3, my + curve * ry * 0.9, fx - mw * 0.3, my + curve * ry * 0.9, fx - mw * 0.85,
                         my - curve * ry * 0.3)
            ctx.close_path()
            col(ctx, lip)
            ctx.fill()
            # mouth line
            ctx.move_to(fx - mw, my - curve * ry * 0.4)
            ctx.curve_to(fx - mw * 0.3, my + curve * ry * 0.9, fx + mw * 0.3, my + curve * ry * 0.9, fx + mw, my - curve * ry * 0.4)
            ctx.set_line_width(0.6 * u)
            col(ctx, shade(lip, 0.55))
            ctx.stroke()
    else:
        _face_ref_mouth(ctx, P, cx, cy, rx, ry, fo, fx, t, e, phase, talk, u, skin)
        if P.facial == 'thin_mustache':
            # pencil mustache sits just above the ref mouth (drawn after it so the grin does not hide it)
            ctx.move_to(fx - rx * 0.25, cy + ry * 0.5)
            ctx.curve_to(fx - rx * 0.14, cy + ry * 0.42, fx + rx * 0.14, cy + ry * 0.42, fx + rx * 0.25, cy + ry * 0.5)
            ctx.set_line_width(0.3 * u)
            col(ctx, P.beard_color, 0.9)
            ctx.stroke()
    if P.facial in FACIAL_EXTRA:
        draw_facial_extra(ctx, P.facial, P.beard_color, cx, cy, rx, ry, fx, u, 'over')
    acc = O.get('acc', ()) if O else ()
    if 'shades' in acc:
        for k in (-1, 1):
            exx = fx + k * esx
            rrect(ctx, exx - erx * 1.5, ey - ry * 0.2, erx * 3.0, ry * 0.36, 1.6 * u)
            col(ctx, '#0d0d12')
            ctx.fill()
            poly(ctx, [(exx - erx * 1.0, ey - ry * 0.16), (exx - erx * 0.5, ey - ry * 0.16), (exx - erx * 1.1, ey + ry * 0.12),
                       (exx - erx * 1.4, ey + ry * 0.12)], '#ffffff', 0.35)
        line(ctx, fx - esx + erx * 1.5, ey - ry * 0.08, fx + esx - erx * 1.5, ey - ry * 0.08, 0.9 * u, '#0d0d12')
        for k in (-1, 1):       # temple arms back to the ears (thick enough to read on a phone)
            ax0, ax1 = fx + k * (esx + erx * 1.5), cx + k * rx * 1.02
            line(ctx, ax0, ey - ry * 0.1, ax1, ey - ry * 0.04, 1.5 * u, '#0d0d12')
            line(ctx, ax1, ey - ry * 0.04, ax1 + k * 0.6 * u, ey + ry * 0.05, 1.3 * u, '#0d0d12')
    if 'cigar' in acc:
        mx_ = fx + rx * 0.3
        my_ = cy + ry * 0.7
        ctx.save()
        ctx.translate(mx_, my_)
        ctx.rotate(0.15)
        fill_rrect(ctx, 0, -0.9 * u, 6.5 * u, 1.8 * u, 0.8 * u, '#5a3a22')
        rect(ctx, 1.2 * u, -0.9 * u, 1.0 * u, 1.8 * u, '#c9a227')
        glow = 0.6 + 0.4 * math.sin(t * 4 + phase)
        fill_ellipse(ctx, 6.5 * u, 0, 0.6 * u, 0.9 * u, '#ff7a1a', glow)
        ctx.restore()
        for k in range(3):
            tt = (t * 0.35 + k / 3) % 1.0
            sx_ = mx_ + 7 * u + math.sin(tt * 6 + k) * 2 * u
            sy_ = my_ - tt * 14 * u
            fill_ellipse(ctx, sx_, sy_, (1 + tt * 2.5) * u, (0.8 + tt * 1.8) * u, '#d9d9d9', 0.35 * (1 - tt))
    # cheeks
    if e in ('happy', 'cheer') and not _REF:
        for k in (-1, 1):
            fill_ellipse(ctx, fx + k * rx * 0.55, cy + ry * 0.42, rx * 0.16, ry * 0.07, '#ff7b7b', 0.18)
    if e in ('sad',):
        # tear
        tt = (t * 0.6 + phase) % 1.0
        fill_ellipse(ctx, fx - esx, ey + ry * 0.15 + tt * ry * 0.4, rx * 0.05, rx * 0.08, '#9fd3ff', 0.85 * (1 - tt))


# ---------------------------------------------------------------- reference-style face (2026-12-03)
# Clean editorial flat illustration: almond eyes with a heavy upper-lid line, solid tapered brows,
# line-drawn nose, wide open smile with bright white teeth, outlined lips, smile lines, soft blush.
def _face_ref_upper(ctx, P, O, cx, cy, rx, ry, fo, fx, t, e, phase, gaze, u, skin):
    INKD = '#1c1210'
    smile = e in ('happy', 'cheer', 'neutral', 'talk')
    op = {'shock': 1.35, 'angry': 0.6, 'sad': 0.78, 'pain': 0.25, 'worried': 1.08, 'serious': 0.85}.get(e, 0.88 if smile else 1.0)
    bl = (t * 0.33 + phase * 0.37) % 1.0
    if bl < 0.045:
        op *= 0.08
    ey = cy + ry * 0.06
    esx = rx * 0.37
    erx = rx * 0.2
    ery = ry * 0.115 * op * getattr(P, 'eye_h', 1.0)
    gx, gy = gaze if gaze else (fo * 1.2, 0)
    for k in (-1, 1):
        exx = fx + k * esx * (1 - abs(fo) * 0.35 * (1 if fo * k < 0 else -0.2))
        o_ = exx + k * erx      # outer corner
        i_ = exx - k * erx      # inner corner
        _ms = getattr(P, 'eye_style', None)
        if _ms in MANGA_EYES:
            _manga_eye(ctx, _ms, exx, ey, erx, op, k, P, gx, gy, u, t, phase, e, skin, ry)
        else:
            # crease above the eye
            ctx.move_to(i_ + k * erx * 0.2, ey - ery * 1.6 - ry * 0.03)
            ctx.curve_to(exx - k * erx * 0.2, ey - ery * 2.6 - ry * 0.04, exx + k * erx * 0.5, ey - ery * 2.5 - ry * 0.04, o_, ey - ery * 1.2 - ry * 0.02)
            ctx.set_line_width(0.3 * u); col(ctx, shade(skin, 0.62), 0.35); ctx.stroke()
            def almond():
                ctx.new_path()
                ctx.move_to(i_, ey + ery * 0.15)
                ctx.curve_to(i_ + k * erx * 0.45, ey - ery * 1.55, o_ - k * erx * 0.55, ey - ery * 1.6, o_, ey - ery * 0.1)
                ctx.curve_to(o_ - k * erx * 0.4, ey + ery * 1.05, i_ + k * erx * 0.45, ey + ery * 1.1, i_, ey + ery * 0.15)
                ctx.close_path()
            if ery > 0.35 * u:
                almond(); col(ctx, '#fbf8f4'); ctx.fill()
                ctx.save(); almond(); ctx.clip()
                ix = exx + gx * erx * 0.35; iy = ey + gy * ery * 0.3 - ery * 0.1
                ir = max(ery * 1.15, erx * 0.5)
                fill_ellipse(ctx, ix, iy, ir, ir, shade(P.eye, 0.75))
                fill_ellipse(ctx, ix, iy, ir * 0.55, ir * 0.55, '#0a0605')
                fill_ellipse(ctx, ix - ir * 0.35, iy - ir * 0.35, ir * 0.22, ir * 0.22, '#ffffff', 0.9)
                ctx.restore()
            # heavy upper lid (+ small outer flick)
            ctx.new_path()
            ctx.move_to(i_, ey + ery * 0.15)
            ctx.curve_to(i_ + k * erx * 0.45, ey - ery * 1.55, o_ - k * erx * 0.55, ey - ery * 1.6, o_, ey - ery * 0.1)
            ctx.line_to(o_ + k * erx * 0.18, ey - ery * 0.45)
            ctx.set_line_width(0.6 * u * (1.3 if P.lashes else 1)); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.set_line_join(cairo.LINE_JOIN_ROUND); col(ctx, INKD); ctx.stroke()
            # light lower lid
            ctx.move_to(o_ - k * erx * 0.1, ey + ery * 0.2)
            ctx.curve_to(o_ - k * erx * 0.4, ey + ery * 1.05, i_ + k * erx * 0.45, ey + ery * 1.1, i_ + k * erx * 0.1, ey + ery * 0.4)
            ctx.set_line_width(0.3 * u); col(ctx, INKD, 0.4); ctx.stroke()
            if False:     # smile squint under the eye
                ctx.move_to(exx - k * erx * 0.6, ey + ery * 1.5 + ry * 0.03)
                ctx.curve_to(exx - k * erx * 0.1, ey + ery * 2.0 + ry * 0.04, exx + k * erx * 0.5, ey + ery * 1.8 + ry * 0.04, o_, ey + ery * 1.1 + ry * 0.03)
                ctx.set_line_width(0.35 * u); col(ctx, shade(skin, 0.7), 0.7); ctx.stroke()
        # solid tapered brow
        tilt = {'angry': 0.17, 'serious': 0.06, 'sad': -0.13, 'worried': -0.14, 'shock': -0.04, 'pain': -0.1}.get(e, 0.0)
        by = ey - ry * (0.24 + {'shock': 0.09, 'worried': 0.04, 'angry': -0.035, 'serious': -0.01}.get(e, 0.0))
        bi_x, bo_x = exx - k * erx * 1.05, exx + k * erx * 1.25
        bi_y, bo_y = by + tilt * ry, by + ry * 0.02 - tilt * ry * 0.3
        th = ry * 0.042 * P.brow
        ctx.new_path()
        ctx.move_to(bi_x, bi_y + th * 0.6)
        ctx.curve_to(lerp(bi_x, bo_x, 0.35), bi_y - th * 1.4, lerp(bi_x, bo_x, 0.7), min(bi_y, bo_y) - th * 1.5, bo_x, bo_y)
        ctx.curve_to(lerp(bi_x, bo_x, 0.7), min(bi_y, bo_y) - th * 0.4, lerp(bi_x, bo_x, 0.35), bi_y - th * 0.1, bi_x, bi_y + th * 0.6)
        ctx.close_path()
        bcol = '#d9d9d9' if P.hair == 'gray_short' and P.age > 0 else shade(P.hair_color if P.hair != 'bald' else '#1a1110', 0.85)
        col(ctx, bcol); ctx.fill_preserve(); ctx.set_line_width(0.2 * u); col(ctx, INKD, 0.5); ctx.stroke()
        if P.lashes and getattr(P, 'eye_style', None) not in MANGA_EYES:
            for j in range(2):
                a0 = (1.25 + j * 0.18) * PI if k < 0 else (1.75 - j * 0.18) * PI
                px_ = o_ - k * erx * (0.05 + j * 0.25); py_ = ey - ery * (0.3 + j * 0.7)
                line(ctx, px_, py_, px_ + k * 1.1 * u, py_ - 1.0 * u, 0.45 * u, INKD)
    if e in ('angry', 'pain', 'worried'):     # furrow lines between the brows
        for k in (-1, 1):
            bx_ = fx + k * rx * 0.07
            line(ctx, bx_, ey - ry * 0.23, bx_ + k * rx * 0.02, ey - ry * 0.13, 0.4 * u, shade(skin, 0.55), 0.8)
    if P.glasses:
        _gc = P.glasses if isinstance(P.glasses, str) and P.glasses.startswith('#') else '#1b1b1b'
        for k in (-1, 1):
            exx = fx + k * esx
            fill_rrect(ctx, exx - erx * 1.45, ey - ry * 0.15, erx * 2.9, ry * 0.3, 1.4 * u, '#dff3ff', 0.18)   # lens tint
            rrect(ctx, exx - erx * 1.45, ey - ry * 0.15, erx * 2.9, ry * 0.3, 1.4 * u)
            ctx.set_line_width(1.0 * u); col(ctx, _gc); ctx.stroke()
            # temple arm from the outer frame corner back to the ear, with the hook
            ax0, ax1 = exx + k * erx * 1.45, cx + k * rx * 1.02
            line(ctx, ax0, ey - ry * 0.1, ax1, ey - ry * 0.05, 1.1 * u, _gc)
            line(ctx, ax1, ey - ry * 0.05, ax1 + k * 0.5 * u, ey + ry * 0.04, 1.0 * u, _gc)
        line(ctx, fx - esx + erx * 1.45, ey - ry * 0.02, fx + esx - erx * 1.45, ey - ry * 0.02, 0.85 * u, _gc)
    # line-drawn nose: one bridge line + soft wings + base
    nx = fx + fo * rx * 0.28; ny = cy + ry * 0.36
    NW = getattr(P, 'nose_w', 1.0); BR = getattr(P, 'bridge', 1.0)
    sd = 1 if fo >= 0 else -1
    nl = shade(skin, 0.52)
    ctx.move_to(nx - sd * rx * 0.07, ey + ry * 0.04)
    ctx.curve_to(nx - sd * rx * 0.08, ey + ry * 0.14 * BR, nx - sd * rx * 0.1 * NW, ny - ry * 0.12, nx - sd * rx * 0.12 * NW, ny - ry * 0.05)
    ctx.set_line_width(0.35 * u); col(ctx, nl, 0.6); ctx.stroke()
    for k in (-1, 1):
        ctx.move_to(nx + k * rx * 0.11 * NW, ny - ry * 0.05)
        ctx.curve_to(nx + k * rx * 0.15 * NW, ny + ry * 0.0, nx + k * rx * 0.12 * NW, ny + ry * 0.05, nx + k * rx * 0.06 * NW, ny + ry * 0.045)
        ctx.set_line_width(0.38 * u); col(ctx, nl, 0.85); ctx.stroke()
        fill_ellipse(ctx, nx + k * rx * 0.06 * NW, ny + ry * 0.03, rx * 0.032 * NW, ry * 0.015, shade(skin, 0.45), 0.8)
    ctx.move_to(nx - rx * 0.06, ny + ry * 0.065)
    ctx.curve_to(nx - rx * 0.02, ny + ry * 0.085, nx + rx * 0.02, ny + ry * 0.085, nx + rx * 0.06, ny + ry * 0.065)
    ctx.set_line_width(0.45 * u); col(ctx, nl, 0.8); ctx.stroke()
    if getattr(P, 'age', 0) >= 1:          # SENIOR (user 2026-12-11 "all kind of age"): crow's feet, eye bags, forehead lines
        wl = shade(skin, 0.62)
        ctx.set_line_width(0.42 * u)
        for k in (-1, 1):
            exx = fx + k * esx * (1 - abs(fo) * 0.35 * (1 if fo * k < 0 else -0.2))
            ox = exx + k * erx * 1.25
            for d in (-0.05, 0.0, 0.05):
                ctx.move_to(ox, ey + ry * d * 0.6); ctx.line_to(ox + k * rx * 0.09, ey + ry * d * 1.5)
            col(ctx, wl, 0.75); ctx.stroke()
            ctx.move_to(exx - erx * 0.8, ey + ry * 0.16)
            ctx.curve_to(exx - erx * 0.3, ey + ry * 0.21, exx + erx * 0.3, ey + ry * 0.21, exx + erx * 0.8, ey + ry * 0.16)
            col(ctx, wl, 0.55); ctx.stroke()
        for dy, w in ((-0.36, 0.34), (-0.28, 0.27)):
            ctx.move_to(fx - rx * w, cy + ry * dy + ry * 0.02)
            ctx.curve_to(fx - rx * w * 0.4, cy + ry * dy - ry * 0.015, fx + rx * w * 0.4, cy + ry * dy - ry * 0.015, fx + rx * w, cy + ry * dy + ry * 0.02)
            col(ctx, wl, 0.5); ctx.stroke()
    return ey, esx, erx


def _face_ref_mouth(ctx, P, cx, cy, rx, ry, fo, fx, t, e, phase, talk, u, skin):
    INKD = '#1c1210'
    lv = LIP['fn'](P) if LIP['fn'] else None   # lip sync value (0..1) from the real voice, None = not lip-synced
    if lv is not None:
        talk = False
    lip = P.lips
    my = cy + ry * 0.66
    LF = getattr(P, 'lip_full', 1.0)
    _lf, _lw, _lb = LIP_STYLES.get(getattr(P, 'lip_style', None), (1.0, 1.0, 1.0))
    LF *= _lf
    smile = e in ('happy', 'cheer', 'neutral', 'talk')
    if e == 'shock' and lv is None:
        fill_ellipse(ctx, fx, my + ry * 0.05, rx * 0.17, ry * 0.13, '#4a1414')
        rect(ctx, fx - rx * 0.12, my - ry * 0.07, rx * 0.24, ry * 0.05, '#ffffff')
        ellipse(ctx, fx, my + ry * 0.05, rx * 0.17, ry * 0.13); ctx.set_line_width(1.1 * u); col(ctx, shade(lip, 0.8)); ctx.stroke()
        return
    if smile or talk or e == 'cheer' or (lv is not None and lv > 0.06):
        mw = rx * (0.4 if e == 'cheer' else 0.36) * (0.9 + 0.1 * LF) * _lw
        open_ = {'cheer': 0.2, 'happy': 0.15, 'neutral': 0.11}.get(e, 0.13)
        if lv is not None:
            open_ = 0.05 + 0.24 * lv if lv > 0.06 else 0.05
        if talk:
            open_ = 0.11 + 0.1 * abs(math.sin(t * 11 + phase))
        lift = ry * 0.05      # corners up
        if not smile and e != 'cheer':     # talking while angry / sad / serious: flat or down-turned corners, no grin
            lift = {'angry': -0.05, 'sad': -0.06, 'pain': -0.05, 'worried': -0.05}.get(e, -0.02) * ry
            mw *= 0.7
        top_y = my - ry * 0.035
        def mouth_path():
            ctx.new_path()
            ctx.move_to(fx - mw, top_y - lift)
            ctx.curve_to(fx - mw * 0.45, top_y - ry * 0.02, fx + mw * 0.45, top_y - ry * 0.02, fx + mw, top_y - lift)
            ctx.curve_to(fx + mw * 0.75, my + ry * open_ * 0.9, fx - mw * 0.75, my + ry * open_ * 0.9, fx - mw, top_y - lift)
            ctx.close_path()
        # smile lines from the nose wings to just outside the mouth corners
        for k in ((-1, 1) if (smile or e == 'cheer') else ()):
            ctx.move_to(fx + k * rx * 0.27, cy + ry * 0.36)
            ctx.curve_to(fx + k * (mw + rx * 0.12), cy + ry * 0.44, fx + k * (mw + rx * 0.12), my - ry * 0.02, fx + k * (mw + rx * 0.06), my + ry * 0.05)
            ctx.set_line_width(0.32 * u); col(ctx, shade(skin, 0.66), 0.5); ctx.stroke()
        mouth_path(); col(ctx, '#6e2626'); ctx.fill()
        ctx.save(); mouth_path(); ctx.clip()
        # upper teeth: bright white band with faint separations
        ctx.new_path()
        ctx.move_to(fx - mw, top_y - lift)
        ctx.curve_to(fx - mw * 0.45, top_y - ry * 0.02, fx + mw * 0.45, top_y - ry * 0.02, fx + mw, top_y - lift)
        ctx.line_to(fx + mw, top_y + ry * 0.02)
        ctx.curve_to(fx + mw * 0.5, my + ry * open_ * 0.55, fx - mw * 0.5, my + ry * open_ * 0.55, fx - mw, top_y + ry * 0.02)
        ctx.close_path(); col(ctx, '#ffffff'); ctx.fill()
        for j in (-2, -1, 1, 2):
            xx = fx + j * mw * 0.24
            line(ctx, xx, top_y - ry * 0.01, xx, top_y + ry * 0.05, 0.25 * u, '#d9d2cc', 0.8)
        line(ctx, fx, top_y - ry * 0.015, fx, top_y + ry * 0.055, 0.25 * u, '#d9d2cc', 0.8)
        fill_ellipse(ctx, fx, my + ry * open_ * 0.75, mw * 0.45, ry * 0.05, '#c2575a', 0.9)    # tongue
        ctx.restore()
        mouth_path(); ctx.set_line_width(0.45 * u); col(ctx, INKD, 0.9); ctx.stroke()
        # upper lip (thin) and fuller lower lip
        ctx.new_path()
        ctx.move_to(fx - mw * 1.02, top_y - lift)
        ctx.curve_to(fx - mw * 0.5, top_y - ry * 0.07 * LF, fx - mw * 0.12, top_y - ry * 0.075 * LF, fx, top_y - ry * (0.075 - 0.02 * _lb) * LF)
        ctx.curve_to(fx + mw * 0.12, top_y - ry * 0.075 * LF, fx + mw * 0.5, top_y - ry * 0.07 * LF, fx + mw * 1.02, top_y - lift)
        ctx.curve_to(fx + mw * 0.45, top_y - ry * 0.02, fx - mw * 0.45, top_y - ry * 0.02, fx - mw * 1.02, top_y - lift)
        ctx.close_path(); col(ctx, shade(lip, 0.9)); ctx.fill_preserve(); ctx.set_line_width(0.45 * u); col(ctx, INKD, 0.7); ctx.stroke()
        ctx.new_path()
        ctx.move_to(fx - mw * 0.8, my + ry * open_ * 0.6)
        ctx.curve_to(fx - mw * 0.5, my + ry * (open_ + 0.1 * LF), fx + mw * 0.5, my + ry * (open_ + 0.1 * LF), fx + mw * 0.8, my + ry * open_ * 0.6)
        ctx.curve_to(fx + mw * 0.6, my + ry * open_ * 0.85, fx - mw * 0.6, my + ry * open_ * 0.85, fx - mw * 0.8, my + ry * open_ * 0.6)
        ctx.close_path(); col(ctx, lip); ctx.fill_preserve(); ctx.set_line_width(0.45 * u); col(ctx, INKD, 0.6); ctx.stroke()
        fill_ellipse(ctx, fx, my + ry * (open_ + 0.05), mw * 0.22, ry * 0.015, '#ffffff', 0.35)
        _lip_finish(ctx, P, fx, my + ry * (open_ + 0.05), top_y - ry * 0.05 * LF, mw, ry, lip)
        # chin dimple
        ctx.move_to(fx - rx * 0.08, my + ry * (open_ + 0.2)); ctx.curve_to(fx - rx * 0.03, my + ry * (open_ + 0.23), fx + rx * 0.03, my + ry * (open_ + 0.23), fx + rx * 0.08, my + ry * (open_ + 0.2))
        ctx.set_line_width(0.4 * u); col(ctx, shade(skin, 0.7), 0.6); ctx.stroke()
        # blush
        for k in (-1, 1):
            fill_ellipse(ctx, fx + k * rx * 0.56, cy + ry * 0.4, rx * 0.17 * (1 + 2 * (STYLE.get('blush', 0.2) - 0.2)), ry * 0.075 * (1 + 2 * (STYLE.get('blush', 0.2) - 0.2)), '#ff8fa3', STYLE.get('blush', 0.2))
        return
    if STYLE.get('blush', 0.2) > 0.2:
        for k in (-1, 1):
            fill_ellipse(ctx, fx + k * rx * 0.56, cy + ry * 0.4, rx * 0.2, ry * 0.09, '#ff8fa3', STYLE.get('blush', 0.2) * 0.8)
    # closed mouth (serious / sad / angry / worried / pain)
    mw = rx * 0.26 * (0.9 + 0.1 * LF) * _lw
    c = {'sad': -0.08, 'worried': -0.06, 'angry': -0.07, 'serious': -0.025, 'pain': -0.06}.get(e, 0.0)
    ctx.new_path()
    ctx.move_to(fx - mw, my + (-c) * ry * 0.0 - c * ry * 0.5)
    ctx.curve_to(fx - mw * 0.4, my - ry * 0.055, fx - mw * 0.1, my - ry * 0.06, fx, my - ry * 0.04)
    ctx.curve_to(fx + mw * 0.1, my - ry * 0.06, fx + mw * 0.4, my - ry * 0.055, fx + mw, my - c * ry * 0.5)
    ctx.curve_to(fx + mw * 0.4, my + c * ry * 0.6, fx - mw * 0.4, my + c * ry * 0.6, fx - mw, my - c * ry * 0.5)
    ctx.close_path(); col(ctx, shade(lip, 0.85)); ctx.fill()
    ctx.new_path()
    ctx.move_to(fx - mw * 0.85, my - c * ry * 0.4)
    ctx.curve_to(fx - mw * 0.4, my + ry * 0.1 * LF + c * ry * 0.4, fx + mw * 0.4, my + ry * 0.1 * LF + c * ry * 0.4, fx + mw * 0.85, my - c * ry * 0.4)
    ctx.curve_to(fx + mw * 0.4, my + c * ry * 0.6, fx - mw * 0.4, my + c * ry * 0.6, fx - mw * 0.85, my - c * ry * 0.4)
    ctx.close_path(); col(ctx, lip); ctx.fill()
    ctx.move_to(fx - mw * 1.05, my - c * ry * 0.5)
    ctx.curve_to(fx - mw * 0.35, my + c * ry * 0.6, fx + mw * 0.35, my + c * ry * 0.6, fx + mw * 1.05, my - c * ry * 0.5)
    ctx.set_line_width(0.65 * u); col(ctx, INKD); ctx.stroke()


# ---------------------------------------------------------------- crowd helper
def crowd_person(rng):
    skin = rng.choice(SKIN_TONES)
    # all hairstyles (user 2026-12-06): men's and women's lists, unisex styles either way
    female = rng.random() < 0.5
    hair = rng.choice(CROWD_HAIR_F if female else CROWD_HAIR_M)
    P = Person(skin, hair, rng.choice(HAIR_COLORS[:5]), female=female,
               facial=(None if female else rng.choice([None, None, 'goatee', 'mustache', 'stubble', 'beard'])),
               build=rng.uniform(0.95, 1.2))
    jac = rng.choice([None, None, '#1d3557', '#6a040f', '#2b2d42', '#3a5a40', '#7b2cbf', '#e76f51'])
    O = outfit(shirt=rng.choice(['#f1faee', '#e63946', '#457b9d', '#ffb703', '#2a9d8f', '#8338ec', '#fb5607', '#ffffff', '#111111']),
               pants=rng.choice(['#1d3557', '#2b2d42', '#3d405b', '#0b090a', '#5e548e']),
               shoes=rng.choice(['#e63946', '#ffffff', '#ffb703', '#06d6a0', '#118ab2', '#111111']),
               jacket=jac, sleeves=rng.choice(['short', 'long']),
               hat=rng.choice([None, None, None, ('cap', rng.choice(['#e63946', '#111111', '#1d3557'])),
                               ('beanie', rng.choice(['#ffb703', '#2a9d8f']))]),
               chain=rng.choice([None, None, 'gold']))
    O['tex'] = {}
    if rng.random() < 0.55:
        O['tex']['pants'] = 'denim'
    if not O['jacket'] and rng.random() < 0.3:
        O['tex']['shirt'] = 'hoodie'; O['sleeves'] = 'long'
        if rng.random() < 0.4:
            O['hood_up'] = True
    if O['hat'] and O['hat'][0] == 'cap':
        O['hat'] = (rng.choice(['cap', 'cap_back', 'cap_tilt']), O['hat'][1])
    if rng.random() < 0.3:                      # wider headgear + footwear variety
        O['hat'] = (rng.choice(CROWD_HATS), rng.choice(['#e63946', '#1d3557', '#f2c14e', '#2a9d8f', '#6a4c93', '#ffffff', '#111111']))
    O['footwear'] = rng.choice(['sneakers', 'sneakers', 'sneakers', 'sandals', 'flipflops', 'leather', 'boots_leather'])
    if rng.random() < 0.45:                     # pastel crowd members
        import pastels as _PS
        O = _PS.pastel_outfit(O, str(rng.random()))
    # face variety (user rule 2026-12-06): every face shape, lip shape, ears, more facial hair; cute eyes sometimes
    P.face_shape = rng.choice(['oval', 'round', 'square', 'heart', 'diamond', 'oblong', 'triangle', 'rectangle'])
    P.lip_style = rng.choice([None, 'thin', 'full', 'wide', 'small', 'heart', 'bow'] + (['pouty', 'full'] if female else []))
    P.ear_style = rng.choice([None, None, None, 'small', 'big'])
    if female and rng.random() < 0.4:
        P.lip_finish = rng.choice(['gloss', 'matte', 'shimmer'])
    if rng.random() < 0.2:
        P.eye_style = rng.choice(['sparkle', 'big_round', 'doe', 'happy_arc', 'shoujo'])
    if not female and rng.random() < 0.35:
        P.facial = rng.choice(['chevron', 'handlebar', 'horseshoe', 'pencil', 'soul_patch', 'chin_strap', 'circle', 'van_dyke',
                               'anchor', 'balbo', 'short_boxed', 'full_beard', 'lumberjack', 'designer_stubble', 'sideburns'])
    return P, O


CROWD_HAIR_M = ['short', 'fade', 'bald', 'buzz', 'edgeup', 'waves', 'cornrows', 'curly', 'afro', 'locs', 'sidepart', 'crew_cut',
                'caesar', 'undercut', 'pompadour', 'quiff', 'faux_hawk', 'slick_back', 'curtains', 'spiky', 'twists', 'flat_top',
                'high_top', 'curly_top', 'comb_over', 'man_bun', 'top_knot', 'mullet', 'locs_up', 'wolf_cut', 'receding']
CROWD_HAIR_F = ['long_sidepart', 'long_bangs', 'waves_long', 'bun', 'ponytail', 'pixie', 'curly', 'afro', 'braids_long', 'locs',
                'bob', 'bob_bangs', 'wavy_bob', 'lob', 'long_middle', 'half_up', 'hime', 'shag', 'curly_long', 'pigtails',
                'two_braids', 'side_braid', 'high_ponytail', 'space_buns', 'afro_puffs', 'bantu_knots', 'messy_bun',
                'finger_waves', 'curtain_bangs_long']
CROWD_HATS = ['cap', 'trucker', 'visor', 'beanie', 'beanie_pom', 'beret', 'bucket', 'fedora', 'kangol', 'flatcap', 'cowboy',
              'sunhat', 'salakot', 'headband', 'bandana', 'headwrap']


# ---------------------------------------------------------------- cars
def draw_car(ctx, x, y, L, color, facing=1, t=0.0, kind='sedan', speed=0.0, occupants=(),
             lights=True, brake=False, sirens=False, window_tint=0.25):
    """x = center, y = ground. facing +1 right. occupants: list of (P, O, seat_frac, facing, expr)."""
    hh = L * 0.30
    ctx.save()
    ctx.translate(x, y)
    s = facing
    # shadow
    fill_ellipse(ctx, 0, 0, L * 0.52, L * 0.035, '#000000', 0.45)
    body_c = color
    # lower body
    def X(v):
        return s * v * L
    body = [(-0.5, -0.06), (-0.5, -0.17), (-0.46, -0.21), (-0.25, -0.225), (-0.16, -0.37), (0.19, -0.372),
            (0.3, -0.225), (0.47, -0.205), (0.5, -0.15), (0.5, -0.06)]
    if kind == 'cadillac':
        body = [(-0.5, -0.06), (-0.5, -0.19), (-0.44, -0.215), (-0.23, -0.22), (-0.14, -0.36), (0.17, -0.36),
                (0.27, -0.22), (0.48, -0.21), (0.5, -0.15), (0.5, -0.06)]
    if kind == 'police':
        body = [(-0.5, -0.06), (-0.5, -0.17), (-0.46, -0.21), (-0.22, -0.225), (-0.14, -0.33), (0.16, -0.335),
                (0.27, -0.225), (0.47, -0.205), (0.5, -0.15), (0.5, -0.06)]
    pts = [(X(a), b * L) for a, b in body]
    poly(ctx, pts, body_c)
    # window area (cabin glass)
    win = [(-0.145, -0.355), (0.175, -0.357), (0.265, -0.228), (-0.225, -0.228)]
    if kind == 'cadillac':
        win = [(-0.13, -0.345), (0.16, -0.345), (0.245, -0.225), (-0.21, -0.225)]
    wpts = [(X(a), b * L) for a, b in win]
    poly(ctx, wpts, '#26303f')
    # occupants inside window
    if occupants:
        ctx.save()
        poly(ctx, wpts)
        ctx.clip()
        for occ in occupants:
            P, O, seat, fc, ex = occ[:5]
            dy = occ[5] if len(occ) > 5 else 0.0
            act = occ[6] if len(occ) > 6 else 'stand'
            px = X(seat)
            ph = L * 0.34
            draw_person(ctx, P, O, px, -0.292 * L + ph * 0.915 + dy * L, ph, facing=fc, t=t, action=act, expr=ex,
                        upper_only=True)
        ctx.restore()
    poly(ctx, wpts, '#9fc3e6', window_tint)
    # glass highlight
    ctx.save()
    poly(ctx, wpts)
    ctx.clip()
    off = (t * 0.2) % 1.0
    poly(ctx, [(X(-0.3 + off * 0.6), -0.34 * L), (X(-0.24 + off * 0.6), -0.34 * L), (X(-0.32 + off * 0.6), -0.2 * L),
               (X(-0.38 + off * 0.6), -0.2 * L)], '#ffffff', 0.25)
    ctx.restore()
    # pillar between doors
    line(ctx, X(0.03), -0.36 * L, X(0.035), -0.228 * L, L * 0.012, shade(body_c, 0.7))
    # door lines & handles
    line(ctx, X(0.03), -0.225 * L, X(0.03), -0.08 * L, L * 0.003, shade(body_c, 0.6))
    line(ctx, X(-0.22), -0.225 * L, X(-0.24), -0.08 * L, L * 0.003, shade(body_c, 0.6))
    for hxp in (-0.06, 0.18):
        fill_rrect(ctx, X(hxp) - L * 0.015, -0.19 * L, L * 0.03, L * 0.008, L * 0.003, shade(body_c, 1.4))
    # trim stripe
    line(ctx, X(-0.49), -0.15 * L, X(0.49), -0.15 * L, L * 0.006, shade(body_c, 1.35), 0.7)
    # body highlight
    line(ctx, X(-0.45), -0.205 * L, X(0.45), -0.2 * L, L * 0.006, '#ffffff', 0.25)
    # headlight & taillight
    fill_rrect(ctx, X(0.485) - L * 0.02, -0.18 * L, L * 0.035, L * 0.03, L * 0.008, '#fff7cc')
    tl_c = '#ff2a2a' if brake else '#b3001b'
    fill_rrect(ctx, X(-0.5) - L * 0.0, -0.18 * L, L * 0.02 * s if s > 0 else L * 0.02, L * 0.03, L * 0.005, tl_c)
    if brake:
        radial_glow(ctx, X(-0.5), -0.165 * L, L * 0.08, '#ff2a2a', 0.5)
    if lights:
        # beam
        g = cairo.LinearGradient(X(0.5), 0, X(1.1), 0)
        g.add_color_stop_rgba(0, 1, 0.97, 0.8, 0.35)
        g.add_color_stop_rgba(1, 1, 0.97, 0.8, 0.0)
        poly(ctx, [(X(0.5), -0.17 * L), (X(1.15), -0.25 * L), (X(1.15), -0.02 * L), (X(0.5), -0.15 * L)])
        ctx.set_source(g)
        ctx.fill()
    if kind == 'bmw':
        # kidney grille hint
        fill_rrect(ctx, X(0.493) - L * 0.006, -0.165 * L, L * 0.012, L * 0.04, L * 0.004, '#9aa0a6')
    if kind == 'cadillac':
        line(ctx, X(-0.5), -0.11 * L, X(0.5), -0.11 * L, L * 0.01, '#c9ccd1')
    if kind == 'police':
        rect(ctx, X(-0.3) if s > 0 else X(0.3), -0.2 * L, 0.6 * L, 0.06 * L, '#ffffff')
        bar_x = X(0.0)
        on = int(t * 6) % 2
        fill_rrect(ctx, bar_x - L * 0.08, -0.395 * L, L * 0.08, L * 0.025, L * 0.006, '#ff1f3d' if on else '#661020')
        fill_rrect(ctx, bar_x, -0.395 * L, L * 0.08, L * 0.025, L * 0.006, '#1f6dff' if not on else '#102866')
        radial_glow(ctx, bar_x - L * 0.04 if on else bar_x + L * 0.04, -0.35 * L, L * 0.3,
                    '#ff1f3d' if on else '#1f6dff', 0.45)
    # wheels
    for wx in (-0.32, 0.32):
        cxw = X(wx)
        r = L * 0.075
        fill_ellipse(ctx, cxw, -r * 0.95, r * 1.18, r * 1.1, shade(body_c, 0.45))
        fill_ellipse(ctx, cxw, -r * 0.95, r, r, '#111111')
        fill_ellipse(ctx, cxw, -r * 0.95, r * 0.6, r * 0.6, '#b8bec6')
        ang = -s * speed * t / r
        for k in range(5):
            a = ang + k * 2 * PI / 5
            line(ctx, cxw, -r * 0.95, cxw + math.cos(a) * r * 0.55, -r * 0.95 + math.sin(a) * r * 0.55, r * 0.1, '#6c737c')
        fill_ellipse(ctx, cxw, -r * 0.95, r * 0.15, r * 0.15, '#e8ecf1')
    ctx.restore()
    return [(x + px, y + py) for px, py in wpts]


# ---------------------------------------------------------------- frame chrome
THEME = dict(gold='#f2c14e', red='#c1121f', black='#0b0b0b', white='#fdf0d5')


MARQUEE_COLORS = ['#ff3d8b', '#3ae0ff', '#ffd60a', '#06d6a0', '#ff7a1a', '#c77dff', '#ffffff', '#ff4d4d']


def marquee(ctx, w, h, inset, size, t=0.0, speed=90.0, word=None, sep='  •  ', inset_y=None):
    """Draw `word` repeating around a rectangle (clockwise), each letter a different color."""
    if word is None:
        word = os.environ.get('BRAND', 'gangstashorts')
    iy = inset if inset_y is None else inset_y
    x0, y0, x1, y1 = inset, iy, w - inset, h - iy
    per = 2 * (x1 - x0) + 2 * (y1 - y0)
    set_font(ctx, size, True)
    unit = word + sep
    adv = [ctx.text_extents(ch).x_advance if ch != ' ' else size * 0.35 for ch in unit]
    ulen = sum(adv)
    reps = max(1, int(per // ulen))
    scale = per / (reps * ulen)
    pos = (t * speed) % per
    k = 0
    for r in range(reps):
        for i, ch in enumerate(unit):
            a = adv[i] * scale
            sp = (pos + (r * ulen + sum(adv[:i]) + adv[i] / 2) * scale) % per
            if sp < x1 - x0:
                px, py, ang = x0 + sp, y0, 0
            elif sp < (x1 - x0) + (y1 - y0):
                px, py, ang = x1, y0 + sp - (x1 - x0), PI / 2
            elif sp < 2 * (x1 - x0) + (y1 - y0):
                px, py, ang = x1 - (sp - (x1 - x0) - (y1 - y0)), y1, PI
            else:
                px, py, ang = x0, y1 - (sp - 2 * (x1 - x0) - (y1 - y0)), 3 * PI / 2
            if ch.strip():
                ctx.save()
                ctx.translate(px, py)
                ctx.rotate(ang)
                c = MARQUEE_COLORS[(i + int(t * 3)) % len(MARQUEE_COLORS)] if ch != '•' else '#ffffff'
                ext = ctx.text_extents(ch)
                ctx.move_to(-ext.x_advance / 2, size * 0.36)
                ctx.text_path(ch)
                ctx.set_line_width(max(2.0, size * 0.16))
                ctx.set_line_join(cairo.LINE_JOIN_ROUND)
                col(ctx, '#000000')
                ctx.stroke_preserve()
                col(ctx, c)
                ctx.fill()
                ctx.restore()
            k += 1


def border(ctx, t, theme=THEME, loop_text=True):
    if loop_text == 'flush':
        return border_flush(ctx, t, theme, sy=FLUSH['sy'])
    if loop_text:
        return border_marquee(ctx, t, theme)
    return border_classic(ctx, t, theme)


SAFE_X = 128      # centre of the side bands: inside the area phones show (TikTok/Reels/Shorts crop ~97 px per side)
SAFE_Y = 52


def border_marquee(ctx, t, theme=THEME):
    """Phone-safe looping border: translucent dark bands with gold edges and big outlined letters."""
    g, r = theme['gold'], theme['red']
    bw = 60
    bands = [(SAFE_X - bw / 2, 0, bw, H), (W - SAFE_X - bw / 2, 0, bw, H),
             (0, SAFE_Y - bw / 2, W, bw), (0, H - SAFE_Y - bw / 2, W, bw)]
    for (x, y, w_, h_) in bands:
        rect(ctx, x, y, w_, h_, '#000000', 0.72)
    for (x0, y0, x1, y1) in ((SAFE_X - bw / 2, 0, SAFE_X - bw / 2, H), (SAFE_X + bw / 2, 0, SAFE_X + bw / 2, H),
                             (W - SAFE_X - bw / 2, 0, W - SAFE_X - bw / 2, H), (W - SAFE_X + bw / 2, 0, W - SAFE_X + bw / 2, H),
                             (0, SAFE_Y - bw / 2, W, SAFE_Y - bw / 2), (0, SAFE_Y + bw / 2, W, SAFE_Y + bw / 2),
                             (0, H - SAFE_Y - bw / 2, W, H - SAFE_Y - bw / 2), (0, H - SAFE_Y + bw / 2, W, H - SAFE_Y + bw / 2)):
        line(ctx, x0, y0, x1, y1, 4, g, cap=cairo.LINE_CAP_BUTT)
    for (x0, y0, x1, y1) in ((SAFE_X + bw / 2 + 5, 0, SAFE_X + bw / 2 + 5, H), (W - SAFE_X - bw / 2 - 5, 0, W - SAFE_X - bw / 2 - 5, H)):
        line(ctx, x0, y0, x1, y1, 3, r, cap=cairo.LINE_CAP_BUTT)
    marquee(ctx, W, H, SAFE_X, 40, t, inset_y=SAFE_Y)
    for cx_, cy_ in ((SAFE_X, SAFE_Y), (W - SAFE_X, SAFE_Y), (SAFE_X, H - SAFE_Y), (W - SAFE_X, H - SAFE_Y)):
        star(ctx, cx_, cy_, 36, 15, 8, t * 0.8, g)
        fill_ellipse(ctx, cx_, cy_, 13, 13, r)


FLUSH = {'sy': 90}


def border_flush(ctx, t, theme=THEME, sx=158, sy=90):
    """Solid border from the frame edge inward; looping letters sit inside the phone-visible part."""
    g, r, k = theme['gold'], theme['red'], theme['black']
    ctx.save()
    ctx.rectangle(0, 0, W, H)
    rrect(ctx, sx, sy, W - 2 * sx, H - 2 * sy, 22)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    col(ctx, k)
    ctx.fill()
    ctx.restore()
    # gold edge right on the frame + inner gold/red trims
    ctx.rectangle(3, 3, W - 6, H - 6)
    ctx.set_line_width(6)
    col(ctx, g)
    ctx.stroke()
    rrect(ctx, sx - 8, sy - 8, W - 2 * (sx - 8), H - 2 * (sy - 8), 26)
    ctx.set_line_width(4)
    col(ctx, r)
    ctx.stroke()
    rrect(ctx, sx, sy, W - 2 * sx, H - 2 * sy, 22)
    ctx.set_line_width(4)
    col(ctx, g)
    ctx.stroke()
    marquee(ctx, W, H, 124, 40, t, inset_y=46)
    for cx_, cy_ in ((124, 46), (W - 124, 46), (124, H - 46), (W - 124, H - 46)):
        star(ctx, cx_, cy_, 34, 14, 8, t * 0.8, g)
        fill_ellipse(ctx, cx_, cy_, 12, 12, r)


def border_classic(ctx, t, theme=THEME):
    g, r, k = theme['gold'], theme['red'], theme['black']
    m = 22
    # outer frame
    ctx.save()
    ctx.rectangle(0, 0, W, H)
    rrect(ctx, m + 18, m + 18, W - 2 * (m + 18), H - 2 * (m + 18), 26)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    col(ctx, k)
    ctx.fill()
    ctx.restore()
    # gold & red bands
    rrect(ctx, m, m, W - 2 * m, H - 2 * m, 34)
    ctx.set_line_width(10)
    col(ctx, g)
    ctx.stroke()
    rrect(ctx, m + 14, m + 14, W - 2 * (m + 14), H - 2 * (m + 14), 28)
    ctx.set_line_width(5)
    col(ctx, r)
    ctx.stroke()
    rrect(ctx, m + 24, m + 24, W - 2 * (m + 24), H - 2 * (m + 24), 24)
    ctx.set_line_width(2.5)
    col(ctx, g)
    ctx.stroke()
    # moving diamonds along band
    per = 2 * (W + H) - 8 * m
    n = 26
    for i in range(n):
        d = ((i / n) + t * 0.05) % 1.0 * per
        if d < W - 2 * m:
            px, py = m + d, m
        elif d < W - 2 * m + H - 2 * m:
            px, py = W - m, m + d - (W - 2 * m)
        elif d < 2 * (W - 2 * m) + H - 2 * m:
            px, py = W - m - (d - (W - 2 * m + H - 2 * m)), H - m
        else:
            px, py = m, H - m - (d - (2 * (W - 2 * m) + H - 2 * m))
        star(ctx, px, py, 9, 4, 4, PI / 4, r if i % 2 else '#ffffff')
    # corner medallions
    for cx_, cy_ in ((m + 6, m + 6), (W - m - 6, m + 6), (m + 6, H - m - 6), (W - m - 6, H - m - 6)):
        star(ctx, cx_, cy_, 30, 13, 8, t * 0.8, g)
        fill_ellipse(ctx, cx_, cy_, 11, 11, r)
        sparkle(ctx, cx_, cy_, 8 + 3 * math.sin(t * 5), '#ffffff')


TITLE_Y = {'y': 150}


def title_bar(ctx, s, t, y=None, appear=0.0):
    y = TITLE_Y['y'] if y is None else y
    p = ease_out_back(clamp((t - appear) / 0.5))
    # ANDINGTV has a thick animated name frame: keep the title pill inside it (user 2026-12-06: 'you cut the writing')
    _mw = 560 if os.environ.get('BRAND', '').upper() == 'ANDINGTV' else 760
    sz = fit_size(ctx, s, _mw, 58)
    tw = text_w(ctx, s, sz) + 90
    ctx.save()
    ctx.translate(W / 2, y)
    ctx.scale(p, p)
    fill_rrect(ctx, -tw / 2 + 6, -48 + 8, tw, 96, 48, '#000000', 0.5)
    fill_rrect(ctx, -tw / 2, -48, tw, 96, 48, THEME['black'])
    rrect(ctx, -tw / 2, -48, tw, 96, 48)
    ctx.set_line_width(5)
    col(ctx, THEME['gold'])
    ctx.stroke()
    rrect(ctx, -tw / 2 + 9, -39, tw - 18, 78, 39)
    ctx.set_line_width(2)
    col(ctx, THEME['red'])
    ctx.stroke()
    text(ctx, s, 0, 0, sz, THEME['gold'], outline='#000000', ow=3)
    ctx.restore()


def trivia_badge(ctx, t, x=180, y=262):
    p = ease_out_back(clamp(t / 0.6))
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(p, p)
    ctx.rotate(-0.18 + 0.05 * math.sin(t * 3))
    star(ctx, 0, 0, 92, 70, 16, t * 0.6, THEME['red'])
    star(ctx, 0, 0, 80, 62, 16, -t * 0.6, THEME['gold'])
    fill_ellipse(ctx, 0, 0, 60, 60, THEME['black'])
    text(ctx, 'TRIVIA', 0, 0, 30, THEME['gold'])
    ctx.restore()


# ---------------------------------------------------------------- subtitles
def build_sub_lines(words, max_words=4, max_chars=22):
    lines = []
    cur = []
    for i, w in enumerate(words):
        cur.append(i)
        txt = ' '.join(words[j]['w'] for j in cur)
        end_punct = w['w'][-1] in '.,?!' and not w['w'].endswith('"Keffe')
        nxt = words[i + 1]['w'] if i + 1 < len(words) else ''
        keep_together = w['w'] in ('"Keffe',) or nxt.startswith('D"')
        if (end_punct or len(cur) >= max_words or len(txt) >= max_chars) and not keep_together:
            lines.append(cur)
            cur = []
    if cur:
        lines.append(cur)
    out = []
    for k, idx in enumerate(lines):
        s = words[idx[0]]['s'] - 0.05
        e = words[idx[-1]]['e'] + 0.35
        if k + 1 < len(lines):
            e = min(e, words[lines[k + 1][0]]['s'] - 0.03)
        out.append(dict(idx=idx, s=max(0, s), e=e))
    return out


def clean_word(w):
    return w.replace('"', '')


def subtitles(ctx, words, lines, tg, y=1428):
    cur = None
    for ln in lines:
        if ln['s'] <= tg < ln['e']:
            cur = ln
            break
    if not cur:
        return
    ws = [clean_word(words[i]['w']) for i in cur['idx']]
    size = 66
    full = ' '.join(ws)
    size = fit_size(ctx, full, 720, size)
    total = text_w(ctx, full, size)
    y = face_clear_y(ctx, W / 2 - total / 2 - 40, W / 2 + total / 2 + 40, [y, y - 430, y + 300, y - 700, y - 220], size * 1.8)
    sp = text_w(ctx, ' ', size)
    pop = ease_out_back(clamp((tg - cur['s']) / 0.18))
    ctx.save()
    ctx.translate(W / 2, y)
    ctx.scale(0.85 + 0.15 * pop, 0.85 + 0.15 * pop)
    pad = 34
    fill_rrect(ctx, -total / 2 - pad, -size * 0.85, total + 2 * pad, size * 1.7, 30, '#000000', 0.72)
    rrect(ctx, -total / 2 - pad, -size * 0.85, total + 2 * pad, size * 1.7, 30)
    ctx.set_line_width(3)
    col(ctx, THEME['gold'], 0.9)
    ctx.stroke()
    x = -total / 2
    for i, wd in zip(cur['idx'], ws):
        active = words[i]['s'] - 0.02 <= tg
        c = THEME['gold'] if (words[i]['s'] <= tg < words[i]['e'] + 0.12) else ('#ffffff' if active else '#d0d0d0')
        wv = text(ctx, wd, x, 0, size, c, align='left', outline='#000000', ow=5)
        x += wv + sp
    ctx.restore()


# ---------------------------------------------------------------- 2.5D wrapper (cute big heads, shading, shadows, parallax)

_BBOX_CACHE = {}
SAFE = dict(left=165, right=W - 165, top=200, bottom=H - 110)


def _person_bbox(P, O, h, facing, action, expr, kw):
    """Ink box of a figure drawn at (0, 0), measured once per look/pose/size (union over a few phases)."""
    key = (id(P), id(O), round(h), facing, action, STYLE['head'], STYLE['legs'], STYLE.get('norm', 1.0))
    if key in _BBOX_CACHE:
        return _BBOX_CACHE[key]
    x0 = y0 = 1e9; x1 = y1 = -1e9
    kw2 = {k_: v_ for k_, v_ in kw.items() if k_ not in ('phase',)}
    for tt in (0.0, 0.4, 0.8, 1.3):
        rs = cairo.RecordingSurface(cairo.CONTENT_COLOR_ALPHA, None)
        c2 = cairo.Context(rs)
        MEASURE['on'] = True
        try:
            _draw_person_flat(c2, P, O, 0.0, 0.0, h, facing, tt, action, expr, **kw2)
        except Exception:
            pass
        MEASURE['on'] = False
        ex_, ey_, ew_, eh_ = rs.ink_extents()
        if ew_ > 0:
            x0 = min(x0, ex_); y0 = min(y0, ey_); x1 = max(x1, ex_ + ew_); y1 = max(y1, ey_ + eh_)
    if x0 > x1:
        x0, x1, y0, y1 = -h * 0.3, h * 0.3, -h, h * 0.05
    _BBOX_CACHE[key] = (x0, y0, x1, y1)
    return _BBOX_CACHE[key]


def _keep_in_frame(ctx, P, O, x, y, h, facing, action, expr, kw):
    """Nudge a figure so its whole body (with the current camera zoom) stays inside the frame."""
    bx0, by0, bx1, by1 = _person_bbox(P, O, h, facing, action, expr, kw)
    pad = h * 0.02
    dl = ctx.user_to_device(x + bx0 - pad, y + by0 - pad)
    dr = ctx.user_to_device(x + bx1 + pad, y + by1 + pad)
    zx = max(1e-3, (dr[0] - dl[0]) / max(1e-3, (bx1 - bx0 + 2 * pad)))
    zy = max(1e-3, (dr[1] - dl[1]) / max(1e-3, (by1 - by0 + 2 * pad)))
    sx = 0.0
    if dr[0] - dl[0] <= SAFE['right'] - SAFE['left']:
        if dl[0] < SAFE['left']:
            sx = (SAFE['left'] - dl[0]) / zx
        elif dr[0] > SAFE['right']:
            sx = (SAFE['right'] - dr[0]) / zx
    sy = 0.0
    if dr[1] > SAFE['bottom']:
        sy = (SAFE['bottom'] - dr[1]) / zy
    elif dl[1] < SAFE['top'] and dr[1] - dl[1] <= SAFE['bottom'] - SAFE['top']:
        sy = (SAFE['top'] - dl[1]) / zy
    return x + sx, y + sy


_draw_person_flat = draw_person


# EXTRA ANGLES (user 2026-12-11 "all kinds of angle facing"): half-side (slight turn) and side profile (strong turn,
# narrower body) on top of front / back / 3-4 l / 3-4 r.  facing = 'hl' 'hr' (half-side), 'sl' 'sr' (side profile).
FACING_EXT = {'hl': ('l', -0.14, 0.96), 'hr': ('r', 0.14, 0.96), 'sl': ('l', -0.46, 0.86), 'sr': ('r', 0.46, 0.86)}
_FO_OVR = [None]


def draw_person(ctx, P, O, x, y, h, facing='front', t=0.0, action='stand', expr='neutral', **kw):
    ext = FACING_EXT.get(facing)
    if not ext:
        return _draw_person_25d(ctx, P, O, x, y, h, facing, t, action, expr, **kw)
    base, fo, sq = ext
    prev = _FO_OVR[0]; _FO_OVR[0] = fo
    ctx.save(); ctx.translate(x, 0); ctx.scale(sq, 1); ctx.translate(-x, 0)
    try:
        return _draw_person_25d(ctx, P, O, x, y, h, base, t, action, expr, **kw)
    finally:
        ctx.restore(); _FO_OVR[0] = prev


def _draw_person_25d(ctx, P, O, x, y, h, facing='front', t=0.0, action='stand', expr='neutral', **kw):
    h = h * getattr(P, 'height', 1.0)
    if not STYLE['shade']:
        return _draw_person_flat(ctx, P, O, x, y, h, facing, t, action, expr, **kw)
    k = h / 450.0
    x = x + STYLE['fg_dx'] * k
    y = y + STYLE['fg_dy'] * k
    if STYLE.get('safe', True):
        x, y = _keep_in_frame(ctx, P, O, x, y, h, facing, action, expr, kw)
    # soft ground shadow
    ctx.save()
    g = cairo.RadialGradient(x, y, 0, x, y, h * 0.3)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.45)
    g.add_color_stop_rgba(1, 0, 0, 0, 0.0)
    ctx.translate(0, y); ctx.scale(1, 0.22); ctx.translate(0, -y)
    ctx.set_source(g); ctx.arc(x, y, h * 0.3, 0, 2 * math.pi); ctx.fill()
    ctx.restore()
    ctx.push_group()
    _draw_person_flat(ctx, P, O, x, y, h, facing, t, action, expr, **kw)
    pat = ctx.pop_group()
    ctx.set_source(pat); ctx.paint()
    # volume shading: light from the upper left, shadow on the right, rim light on the left edge
    sh = cairo.LinearGradient(x - h * 0.22, y - h, x + h * 0.22, y)
    sh.add_color_stop_rgba(0.0, 1, 0.95, 0.8, 0.16)
    sh.add_color_stop_rgba(0.45, 1, 1, 1, 0.0)
    sh.add_color_stop_rgba(1.0, 0, 0, 0.05, 0.30)
    ctx.set_source(sh); ctx.mask(pat)

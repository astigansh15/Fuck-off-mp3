"""Cow-world mode: every character is a cute cartoon cow (same bodies, outfits, poses and rules).
Import this BEFORE batch2_common / scene helpers so their `from engine import *` picks up the patches.
  make_cow(fur, spot, ...)  -> Person drawn with a cow head
  glow='#c77dff'            -> pulsing glow aura (featured artist)
crowd_person() is patched to return cows, so crowds/juries/scrollers are cows too."""
import math
import random
MOUTH = {"v": None}
MOUTH2 = {"v": None}
import cairo
import engine as E
from engine import (clamp, col, shade, mix, fill_ellipse, ellipse, radial_glow, sparkle, OUTLINE, PI,
                    FACE_BOXES, MEASURE, _dev_box)

SX, SY = 1.12, 0.82  # cow bodies: a little wider and shorter (round, cute); the head is kept unsquashed
ROUND = 1.2  # cows are chubbier / rounder than people (user: 'a little roundish cute')
COW_LEGS = 0.5
import os as _os0
DOG = _os0.environ.get('WORLD', '') == 'dog' or _os0.environ.get('DOG_ALL') == '1'  # dog world: same rules, dog heads

FURS = [('#ffffff', '#2b2b2b'), ('#fff7ea', '#6b4226'), ('#f3e3c3', '#8a5a2b'), ('#ffffff', '#3a3a3a'),
        ('#8a5a2b', '#5a3618'), ('#2f2f2f', '#ffffff'), ('#e9d8b8', '#a0522d')]


def make_cow(fur='#ffffff', spot='#2b2b2b', muzzle='#f7b6c8', female=False, glow=None, build=1.0,
             lashes=None, seed=1, horn='#f6e7c1', bow=None, hair=None, hair_color='#141010', facial=None,
             glasses=False, age=0, beard_color=None):
    """hair / facial follow the real person (bald -> no hair, goatee -> goatee on the muzzle)."""
    P = E.Person(fur, hair or 'tuft', hair_color, facial=facial, female=female, build=build * ROUND, glasses=glasses, age=age,
                 beard_color=beard_color, lashes=bool(lashes if lashes is not None else female))
    P.species = 'cow'
    P.spot = spot
    P.muzzle = muzzle
    P.glow = glow
    P.seed = seed
    P.horn = horn
    P.bow = bow
    return P


def _lum(c):
    r, g, b = E.hx(c)
    return 0.299 * r + 0.587 * g + 0.114 * b


def cow_from_skin(skin, hue=None, **kw):
    """Fur follows the character's skin tone (ethnicity from publicly documented background):
    darker skin -> darker fur. With hue=(light, dark) the fur is that colour family at the same depth
    (e.g. the featured artist's glowing purple)."""
    d = clamp((0.85 - _lum(skin)) / 0.65)          # 0 = very light skin, 1 = very dark skin
    if hue:
        fur = mix(hue[0], hue[1], d)
    else:
        fur = mix('#fff8ee', skin, 0.85)
    spot = shade(fur, 0.62 if d > 0.5 else 0.45) if not hue else mix(fur, '#10002b', 0.45)
    muzzle = mix('#f7b6c8', shade(fur, 0.9), 0.15 + 0.45 * d)
    return make_cow(fur, spot, muzzle, **kw)


def _spots(ctx, cx, cy, rx, ry, c, seed):
    rng = random.Random(seed)
    for _ in range(3):
        sx = cx + rng.uniform(-0.9, 0.9) * rx
        sy = cy + rng.uniform(-0.9, 0.2) * ry
        if abs(sx - cx) < rx * 0.35 and sy > cy - ry * 0.4:
            sx += rx * 0.6 * (1 if sx >= cx else -1)
        ctx.save()
        ctx.translate(sx, sy)
        ctx.rotate(rng.uniform(0, PI))
        ctx.move_to(rx * 0.3, 0)
        n = 7
        for k in range(1, n + 1):
            a = 2 * PI * k / n
            r = rx * (0.22 + rng.uniform(0, 0.12))
            ctx.line_to(math.cos(a) * r, math.sin(a) * r * 0.8)
        ctx.close_path()
        col(ctx, c)
        ctx.fill()
        ctx.restore()


def _blaze(P):
    return mix(P.skin, '#ffffff', 0.78)


def _dog_face_fur(ctx, P, cx, cy, rx, ry, fo):
    """shih-tzu style coat: coloured sides + darker eye patches, a white blaze down the forehead into the snout"""
    bz = _blaze(P)
    fx = cx + fo * rx
    for k in (-1, 1):   # darker patches around the eyes
        fill_ellipse(ctx, fx + k * rx * 0.38, cy - ry * 0.1, rx * 0.3, ry * 0.27, P.spot, 0.55)
    ctx.move_to(fx - rx * 0.16, cy - ry * 1.0)
    ctx.curve_to(fx - rx * 0.1, cy - ry * 0.4, fx - rx * 0.34, cy + ry * 0.1, fx - rx * 0.62, cy + ry * 0.9)
    ctx.line_to(fx + rx * 0.62, cy + ry * 0.9)
    ctx.curve_to(fx + rx * 0.34, cy + ry * 0.1, fx + rx * 0.1, cy - ry * 0.4, fx + rx * 0.16, cy - ry * 1.0)
    ctx.close_path(); col(ctx, bz); ctx.fill()
    rng = random.Random(getattr(P, 'seed', 1))
    for _ in range(14):   # soft fur strokes
        a = rng.uniform(-1, 1); x0 = fx + a * rx * 0.8; y0 = cy - ry * rng.uniform(0.2, 0.9)
        ctx.move_to(x0, y0); ctx.line_to(x0 + a * rx * 0.08, y0 + ry * 0.14)
        ctx.set_line_width(max(1, rx * 0.025)); col(ctx, shade(P.skin, 0.8), 0.5); ctx.stroke()


def _dog_ears(ctx, P, cx, cy, rx, ry, fo, t, phase, lw):
    """long, fluffy, hanging ears framing the face"""
    sw = math.sin(t * 2.0 + phase * 5) * 0.05
    ec = P.spot if _lum(P.spot) < _lum(P.skin) else shade(P.skin, 0.8)
    for k in (-1, 1):
        if fo * k > 0.15:
            continue
        ctx.save(); ctx.translate(cx + k * rx * 0.86, cy - ry * 0.45); ctx.rotate(k * (0.12 + sw))
        ctx.move_to(0, 0)
        ctx.curve_to(k * rx * 0.45, -ry * 0.05, k * rx * 0.5, ry * 0.7, k * rx * 0.3, ry * 1.05)
        for j in range(4):   # wavy fur tips
            xa = k * (rx * 0.3 - j * rx * 0.13)
            ctx.curve_to(xa - k * rx * 0.03, ry * 1.15, xa - k * rx * 0.1, ry * 1.0, xa - k * rx * 0.13, ry * (1.06 - j * 0.02))
        ctx.curve_to(-k * rx * 0.25, ry * 0.6, -k * rx * 0.12, ry * 0.15, 0, 0)
        ctx.close_path()
        col(ctx, ec); ctx.fill_preserve(); ctx.set_line_width(lw); col(ctx, OUTLINE); ctx.stroke()
        for j in range(3):
            ctx.move_to(k * rx * (0.05 + j * 0.1), ry * 0.25); ctx.line_to(k * rx * (0.02 + j * 0.1), ry * 0.85)
            ctx.set_line_width(lw * 0.5); col(ctx, shade(ec, 0.7), 0.7); ctx.stroke()
        ctx.restore()


def _dog_snout(ctx, P, fx, my, rx, ry, lw):
    bz = _blaze(P)
    ellipse(ctx, fx, my, rx * 0.6, ry * 0.36)
    col(ctx, bz); ctx.fill_preserve(); ctx.set_line_width(lw * 0.8); col(ctx, shade(bz, 0.8)); ctx.stroke()
    # big black button nose
    ny = my - ry * 0.1
    ctx.move_to(fx - rx * 0.2, ny - ry * 0.06)
    ctx.curve_to(fx - rx * 0.2, ny - ry * 0.16, fx + rx * 0.2, ny - ry * 0.16, fx + rx * 0.2, ny - ry * 0.06)
    ctx.curve_to(fx + rx * 0.2, ny + ry * 0.06, fx + rx * 0.06, ny + ry * 0.12, fx, ny + ry * 0.12)
    ctx.curve_to(fx - rx * 0.06, ny + ry * 0.12, fx - rx * 0.2, ny + ry * 0.06, fx - rx * 0.2, ny - ry * 0.06)
    ctx.close_path(); col(ctx, '#141012'); ctx.fill()
    fill_ellipse(ctx, fx - rx * 0.07, ny - ry * 0.07, rx * 0.06, ry * 0.03, '#ffffff', 0.6)
    ctx.move_to(fx, ny + ry * 0.12); ctx.line_to(fx, my + ry * 0.17)
    ctx.set_line_width(lw * 0.8); col(ctx, OUTLINE); ctx.stroke()


def cow_head(ctx, P, O, cx, cy, rx, ry, facing, t, expr, phase, gaze, talk):
    fur, spot = P.skin, P.spot
    back = facing == 'back'
    fo = {'front': 0.0, 'back': 0.0, 'l': -0.22, 'r': 0.22}.get(facing, 0.0)
    u = rx / 8.2
    lw = max(1.0, 0.5 * u) * 1.6
    fx = cx + fo * rx
    if P.glow:
        radial_glow(ctx, cx, cy, rx * 2.7, P.glow, 0.45 + 0.15 * math.sin(t * 3 + phase))
    # horns (cows only)
    for k in (() if DOG else (-1, 1)):
        ctx.move_to(cx + k * rx * 0.28, cy - ry * 0.72)
        ctx.curve_to(cx + k * rx * 0.55, cy - ry * 1.0, cx + k * rx * 0.75, cy - ry * 1.15, cx + k * rx * 0.82, cy - ry * 1.32)
        ctx.curve_to(cx + k * rx * 0.95, cy - ry * 1.1, cx + k * rx * 0.85, cy - ry * 0.85, cx + k * rx * 0.62, cy - ry * 0.66)
        ctx.close_path()
        col(ctx, P.horn); ctx.fill_preserve(); ctx.set_line_width(lw); col(ctx, OUTLINE); ctx.stroke()
    # ears (floppy, sideways)
    wig = math.sin(t * 2.2 + phase * 5) * 0.08
    for k in (() if DOG else (-1, 1)):
        if fo * k > 0.15:
            continue
        ctx.save()
        ctx.translate(cx + k * rx * 1.0, cy - ry * 0.32)
        ctx.rotate(k * (0.35 + wig))
        ellipse(ctx, k * rx * 0.2, 0, rx * 0.42, ry * 0.19)
        col(ctx, fur); ctx.fill_preserve(); ctx.set_line_width(lw); col(ctx, OUTLINE); ctx.stroke()
        fill_ellipse(ctx, k * rx * 0.24, 0, rx * 0.28, ry * 0.1, P.muzzle)
        ctx.restore()
    if P.hair in ('long', 'long_sidepart', 'locs', 'braids_long'):
        hcl = P.hair_color
        for k in (-1, 1):
            E.fill_rrect(ctx, cx + k * rx * 0.88 - rx * 0.2, cy - ry * 0.7, rx * 0.4, ry * 1.6, rx * 0.18, OUTLINE)
            E.fill_rrect(ctx, cx + k * rx * 0.88 - rx * 0.2 + lw, cy - ry * 0.7 + lw, rx * 0.4 - 2 * lw, ry * 1.6 - 2 * lw, rx * 0.16, hcl)
    # head
    ctx.save()
    ctx.move_to(cx, cy - ry * 0.95)
    ctx.curve_to(cx + rx * 1.0, cy - ry * 0.95, cx + rx * 0.98, cy + ry * 0.1, cx + rx * 0.86, cy + ry * 0.45)
    ctx.curve_to(cx + rx * 0.8, cy + ry * 0.7, cx + rx * 0.5, cy + ry * 0.82, cx, cy + ry * 0.82)
    ctx.curve_to(cx - rx * 0.5, cy + ry * 0.82, cx - rx * 0.8, cy + ry * 0.7, cx - rx * 0.86, cy + ry * 0.45)
    ctx.curve_to(cx - rx * 0.98, cy + ry * 0.1, cx - rx * 1.0, cy - ry * 0.95, cx, cy - ry * 0.95)
    ctx.close_path()
    col(ctx, fur)
    ctx.fill_preserve()
    ctx.set_line_width(lw)
    col(ctx, OUTLINE)
    ctx.stroke_preserve()
    ctx.clip()
    if DOG:
        _dog_face_fur(ctx, P, cx, cy, rx, ry, fo)
    else:
        _spots(ctx, cx, cy, rx, ry, spot, getattr(P, 'seed', 1))
    hair = P.hair
    hc = '#d9d9d9' if (hair == 'gray_short' and P.age > 0) else P.hair_color
    if hair not in ('bald', 'tuft'):
        _hy = ry * (0.36 if hair not in ('afro', 'curly') else 0.42)
        ellipse(ctx, cx, cy - ry * 0.98, rx * 0.8, _hy)
        col(ctx, hc); ctx.fill_preserve(); ctx.set_line_width(lw * 0.9); col(ctx, shade(hc, 0.62)); ctx.stroke()
        if hair in ('waves', 'cornrows'):
            for k in range(-3, 4):
                ctx.move_to(cx + k * rx * 0.18, cy - ry * 1.0); ctx.line_to(cx + k * rx * 0.2, cy - ry * 0.68)
                ctx.set_line_width(lw * 0.6); col(ctx, shade(hc, 1.6) if _lum(hc) < 0.3 else shade(hc, 0.7)); ctx.stroke()
        if hair == 'fade':
            fill_ellipse(ctx, cx, cy - ry * 0.66, rx * 0.8, ry * 0.06, hc, 0.35)
    g = cairo.LinearGradient(cx - rx, cy, cx + rx, cy)
    r_, g_, b_ = shade(fur, 0.75)
    g.add_color_stop_rgba(0, r_, g_, b_, 0.0)
    g.add_color_stop_rgba(0.72, r_, g_, b_, 0.0)
    g.add_color_stop_rgba(1, r_, g_, b_, 0.4)
    ctx.rectangle(cx - rx * 1.2, cy - ry * 1.2, rx * 2.4, ry * 2.4)
    ctx.set_source(g)
    ctx.fill()
    ctx.restore()
    if DOG:
        _dog_ears(ctx, P, cx, cy, rx, ry, fo, t, phase, lw)
    if hair == 'tuft':
        for k in (-1, 0, 1):
            fill_ellipse(ctx, cx + k * rx * 0.13, cy - ry * 0.92, rx * 0.12, ry * 0.11, shade(fur, 0.88))
    elif hair == 'bald':
        fill_ellipse(ctx, cx - rx * 0.25, cy - ry * 0.72, rx * 0.2, ry * 0.08, '#ffffff', 0.35)
    elif hair in ('afro', 'curly'):
        R = rx * (0.3 if hair == 'afro' else 0.2)
        for k in range(-3, 4):
            a = -PI / 2 + k * 0.32
            fill_ellipse(ctx, cx + math.cos(a) * rx * 0.62, cy - ry * 0.55 + math.sin(a) * ry * 0.5, R + lw, R + lw, OUTLINE)
        for k in range(-3, 4):
            a = -PI / 2 + k * 0.32
            fill_ellipse(ctx, cx + math.cos(a) * rx * 0.62, cy - ry * 0.55 + math.sin(a) * ry * 0.5, R, R, hc)
    elif hair in ('bun', 'ponytail'):
        fill_ellipse(ctx, cx, cy - ry * 1.12, rx * 0.25 + lw, rx * 0.25 + lw, OUTLINE)
        fill_ellipse(ctx, cx, cy - ry * 1.12, rx * 0.25, rx * 0.25, hc)
    if getattr(P, 'bow', None):
        for k in (-1, 1):
            ctx.move_to(cx + rx * 0.45, cy - ry * 0.78)
            ctx.line_to(cx + rx * 0.45 + k * rx * 0.28, cy - ry * 0.95)
            ctx.line_to(cx + rx * 0.45 + k * rx * 0.28, cy - ry * 0.6)
            ctx.close_path()
            col(ctx, P.bow); ctx.fill_preserve(); ctx.set_line_width(lw * 0.7); col(ctx, OUTLINE); ctx.stroke()
        fill_ellipse(ctx, cx + rx * 0.45, cy - ry * 0.78, rx * 0.08, rx * 0.08, shade(P.bow, 0.8))
    if back:
        return
    if not MEASURE['on']:
        FACE_BOXES.append(_dev_box(ctx, cx - rx * 1.0, cy - ry * 0.8, cx + rx * 1.0, cy + ry * 1.4))
    e = expr
    gx = (gaze[0] if isinstance(gaze, (tuple, list)) else 0.0) * rx * 0.05 + fo * rx * 0.08
    # eyes: big, round, shiny (cute)
    blink = ((t * 0.9 + phase * 3.7) % 4.2) < 0.13
    acc = (O or {}).get('acc', ()) or ()
    ey = cy - ry * 0.12
    for k in (-1, 1):
        ex = fx + k * rx * 0.36
        if blink:
            ctx.move_to(ex - rx * 0.15, ey); ctx.curve_to(ex - rx * 0.05, ey + ry * 0.07, ex + rx * 0.05, ey + ry * 0.07, ex + rx * 0.15, ey)
            ctx.set_line_width(lw * 1.1); col(ctx, OUTLINE); ctx.stroke()
        else:
            fill_ellipse(ctx, ex + gx, ey, rx * 0.17, ry * 0.21, '#1a1416')
            fill_ellipse(ctx, ex + gx - rx * 0.06, ey - ry * 0.08, rx * 0.07, rx * 0.07, '#ffffff')
            fill_ellipse(ctx, ex + gx + rx * 0.06, ey + ry * 0.07, rx * 0.035, rx * 0.035, '#ffffff', 0.9)
            if P.lashes:
                for j in range(3):
                    a = -PI / 2 + k * (0.35 + j * 0.35)
                    x0, y0 = ex + gx + math.cos(a) * rx * 0.16, ey + math.sin(a) * ry * 0.2
                    ctx.move_to(x0, y0); ctx.line_to(x0 + math.cos(a) * rx * 0.08, y0 + math.sin(a) * rx * 0.08)
                    ctx.set_line_width(lw * 0.8); col(ctx, OUTLINE); ctx.stroke()
        if e in ('serious', 'angry', 'worried', 'sad'):
            tilt = {'serious': 0.12, 'angry': 0.3, 'worried': -0.3, 'sad': -0.3}[e]
            by = ey - ry * 0.3
            ctx.move_to(ex - rx * 0.16, by - k * tilt * rx * 0.15 * -1)
            ctx.line_to(ex + rx * 0.16, by + k * tilt * rx * 0.15 * -1)
            ctx.set_line_width(lw * 1.3); col(ctx, shade(spot if spot != '#ffffff' else '#3a2a20', 1.0)); ctx.stroke()
    if P.glasses:
        for k in (-1, 1):
            ctx.arc(fx + k * rx * 0.36, ey, rx * 0.24, 0, 2 * PI)
            ctx.set_line_width(lw * 0.9); col(ctx, '#2b2b2b'); ctx.stroke()
        ctx.move_to(fx - rx * 0.12, ey); ctx.line_to(fx + rx * 0.12, ey); ctx.stroke()
    if 'shades' in acc:  # pushed up on the forehead so the big cute eyes stay visible
        sy = ey - ry * 0.6
        for k in (-1, 1):
            ex = fx + k * rx * 0.3
            ctx.save(); ctx.translate(ex, sy); ctx.scale(1, 0.62)
            ctx.arc(0, 0, rx * 0.2, 0, 2 * PI); ctx.restore()
            col(ctx, '#0d0d12'); ctx.fill_preserve(); ctx.set_line_width(lw * 0.6); col(ctx, '#f2c14e'); ctx.stroke()
            fill_ellipse(ctx, ex - rx * 0.06, sy - ry * 0.03, rx * 0.07, ry * 0.025, '#ffffff', 0.45)
        ctx.move_to(fx - rx * 0.1, sy); ctx.line_to(fx + rx * 0.1, sy)
        ctx.set_line_width(lw); col(ctx, '#f2c14e'); ctx.stroke()
    # blush
    for k in (-1, 1):
        fill_ellipse(ctx, fx + k * rx * 0.64, cy + ry * 0.12, rx * 0.15, ry * 0.07, '#ff8fab', 0.5)
    # muzzle
    my = cy + ry * 0.45
    if DOG:
        _dog_snout(ctx, P, fx, my, rx, ry, lw)
    else:
        ellipse(ctx, fx, my, rx * 0.74, ry * 0.4)
        col(ctx, P.muzzle); ctx.fill_preserve(); ctx.set_line_width(lw); col(ctx, OUTLINE); ctx.stroke()
        for k in (-1, 1):
            fill_ellipse(ctx, fx + k * rx * 0.26, my - ry * 0.08, rx * 0.09, ry * 0.065, shade(P.muzzle, 0.62))
    if getattr(P, 'bandaid', False):   # signature band-aid under the left eye (viewer's right)
        ctx.save(); ctx.translate(fx + rx * 0.5, cy + ry * 0.12); ctx.rotate(-0.5)
        E.fill_rrect(ctx, -rx * 0.17, -ry * 0.055, rx * 0.34, ry * 0.11, ry * 0.05, '#f1d2b0')
        E.fill_rrect(ctx, -rx * 0.06, -ry * 0.05, rx * 0.12, ry * 0.1, ry * 0.02, '#e3b98f')
        ctx.restore()
    # facial hair (matches the real person)
    fh = P.facial
    bc = '#d9d9d9' if (P.hair == 'gray_short' and P.age > 0) else (P.beard_color or P.hair_color)
    if fh in ('mustache', 'goatee', 'beard'):
        ctx.move_to(fx - rx * 0.3, my + ry * 0.12)
        ctx.curve_to(fx - rx * 0.15, my + ry * 0.03, fx + rx * 0.15, my + ry * 0.03, fx + rx * 0.3, my + ry * 0.12)
        ctx.curve_to(fx + rx * 0.15, my + ry * 0.09, fx - rx * 0.15, my + ry * 0.09, fx - rx * 0.3, my + ry * 0.12)
        ctx.set_line_width(ry * 0.06); col(ctx, bc); ctx.stroke_preserve(); ctx.fill()
    if fh == 'goatee':
        for k in (-1, 1):
            ctx.move_to(fx + k * rx * 0.24, my + ry * 0.13); ctx.line_to(fx + k * rx * 0.1, my + ry * 0.4)
            ctx.set_line_width(ry * 0.045); col(ctx, bc); ctx.stroke()
        ctx.move_to(fx - rx * 0.13, my + ry * 0.36)
        ctx.curve_to(fx - rx * 0.1, my + ry * 0.62, fx + rx * 0.1, my + ry * 0.62, fx + rx * 0.13, my + ry * 0.36)
        ctx.close_path(); col(ctx, bc); ctx.fill_preserve(); ctx.set_line_width(lw * 0.6); col(ctx, OUTLINE); ctx.stroke()
    elif fh == 'beard':
        ctx.save(); ctx.translate(fx, my); ctx.scale(rx * 0.74, ry * 0.4)
        ctx.arc(0, 0, 1.0, 0.15 * PI, 0.85 * PI); ctx.restore()
        ctx.set_line_width(ry * 0.16); col(ctx, bc); ctx.stroke()
    elif fh == 'stubble':
        rng = random.Random(7)
        for _ in range(26):
            a = rng.uniform(0.15, 0.85) * PI; r = rng.uniform(0.75, 0.95)
            fill_ellipse(ctx, fx + math.cos(a) * rx * 0.74 * r, my + math.sin(a) * ry * 0.4 * r, lw * 0.35, lw * 0.35, bc, 0.6)
    # mouth
    mo = 0.0
    if getattr(P, 'lipsync2', False) and MOUTH2['v'] is not None:
        mo = MOUTH2['v'] * ry * 0.16          # channel mascot lip sync
    elif MOUTH['v'] is not None and getattr(P, 'featured', False):
        mo = MOUTH['v'] * ry * 0.16          # lip sync: mouth follows the real voice loudness
    elif LIPSYNC['others_quiet'] and MOUTH['v'] is not None:
        mo = 0.0
    elif talk or e == 'talk':
        mo = abs(math.sin(t * 13 + phase * 7)) * ry * 0.13
    mmy = my + ry * 0.18
    if mo > ry * 0.025 or e == 'cheer':
        mo = max(mo, ry * 0.1 if e == 'cheer' else 0)
        ellipse(ctx, fx, mmy + mo * 0.3, rx * 0.17, mo * 0.7 + ry * 0.02)
        col(ctx, '#5a1f2b'); ctx.fill_preserve(); ctx.set_line_width(lw * 0.8); col(ctx, OUTLINE); ctx.stroke()
        fill_ellipse(ctx, fx, mmy + mo * 0.6, rx * 0.09, mo * 0.3 + ry * 0.01, '#ff6b81')
    else:
        curve = {'happy': 0.1, 'neutral': 0.05, 'serious': 0.0, 'angry': -0.04, 'sad': -0.07, 'worried': -0.04}.get(e, 0.04)
        ctx.move_to(fx - rx * 0.16, mmy)
        ctx.curve_to(fx - rx * 0.06, mmy + ry * curve, fx + rx * 0.06, mmy + ry * curve, fx + rx * 0.16, mmy)
        ctx.set_line_width(lw); col(ctx, OUTLINE); ctx.stroke()
    if e == 'sad':
        tt = (t * 0.6 + phase) % 1.0
        fill_ellipse(ctx, fx - rx * 0.36, ey + ry * 0.2 + tt * ry * 0.4, rx * 0.05, rx * 0.08, '#9fd3ff', 0.85 * (1 - tt))


_orig_head = E.draw_head


def _head(ctx, P, O, *a):
    if getattr(P, 'species', None) == 'cow':
        cx, cy, rx, ry = a[0], a[1], a[2], a[3]
        k = 1.05
        ctx.save(); ctx.translate(cx, cy); ctx.scale(1 / SX, 1 / SY); ctx.translate(-cx, -cy)
        r = cow_head(ctx, P, O, cx, cy - ry * (k - 1) * 0.75, rx * k, ry * k, *a[4:])
        ctx.restore()
        return r
    return _orig_head(ctx, P, O, *a)


E.draw_head = _head

_orig_crowd = E.crowd_person


def _crowd(rng):
    P, O = _orig_crowd(rng)
    C = cow_from_skin(P.skin, hair=P.hair, hair_color=P.hair_color, facial=P.facial, female=P.female, build=min(P.build, 1.1), seed=rng.randint(0, 999),
                 bow=(rng.choice(['#ff4d6d', '#ffb703', '#4cc9f0']) if P.female and rng.random() < 0.6 else None))
    O['hat'] = None
    O['hood_up'] = False
    return C, O


E.crowd_person = _crowd

_orig_person = E.draw_person


def _person(ctx, P, O, x, y, h, *a, **kw):
    g = getattr(P, 'glow', None)
    if g:
        t = a[1] if len(a) > 1 else kw.get('t', 0.0)
        radial_glow(ctx, x, y - h * 0.5, h * 0.75, g, 0.35 + 0.12 * math.sin(t * 3))
        rng = random.Random(int(t * 4))
        for k in range(5):
            sparkle(ctx, x + rng.uniform(-0.45, 0.45) * h, y - rng.uniform(0.15, 1.0) * h, h * 0.03, '#f3d9ff', 0.9)
    if getattr(P, 'species', None) == 'cow':
        ctx.save(); ctx.translate(x, y); ctx.scale(SX, SY); ctx.translate(-x, -y)
        r = _orig_person(ctx, P, O, x, y, h, *a, **kw)
        ctx.restore()
        return r
    return _orig_person(ctx, P, O, x, y, h, *a, **kw)


E.draw_person = _person


# ---- COW_ALL: turn every person of an existing (human) scene module into a cow on first draw ----
import os as _os
COW_ALL = _os.environ.get('COW_ALL') == '1'
PURPLE = ('#c99bff', '#3c096c')


def cowify(P):
    if getattr(P, 'species', None) == 'cow':
        return P
    feat = getattr(P, 'featured', False)
    C = cow_from_skin(P.skin, hue=PURPLE if feat else None, glow='#c77dff' if feat else None,
                      seed=__import__('zlib').crc32((P.skin + str(P.hair) + str(P.facial) + str(P.build)).encode()) % 997, female=P.female)
    for k in ('species', 'spot', 'muzzle', 'glow', 'seed', 'horn', 'bow'):
        setattr(P, k, getattr(C, k))
    P.skin = C.skin
    if not getattr(P, '_rounded', False):
        P.build = P.build * ROUND
        P._rounded = True
    if P.hair in (None, 'none'):
        P.hair = 'tuft'
    return P


def feature(SC, names):
    """mark the featured artist(s) (module-level Person variable names) -> glowing purple cow"""
    for n in names:
        P = getattr(SC, n, None)
        if P is not None:
            P.featured = True


import os as _os
ARTIST_MOVES = _os.environ.get('ARTIST_MOVES', '0') == '1'
FEAT_SCALE = float(_os.environ.get('FEAT_SCALE', '1.0'))
PLACE = {'s': None, 'dx': 0.0}
LOOK = {'v': None}     # dict of outfit overrides from the plan's per-artist 'outfits' (None = scene default)
FEAT_INFO = []
FEAT_HEAD = []
EXPR_OVERRIDE = {'v': None}



def _person_all(ctx, P, O, x, y, h, *a, **kw):
    if EXPR_OVERRIDE['v'] and getattr(P, 'featured', False):
        if 'expr' in kw:
            kw['expr'] = EXPR_OVERRIDE['v']
        elif len(a) >= 4:
            a = a[:3] + (EXPR_OVERRIDE['v'],) + a[4:]
        else:
            kw['expr'] = EXPR_OVERRIDE['v']
    if ARTIST_MOVES and getattr(P, 'featured', False):
        # signature body language, only where the scene has him standing/talking (situational poses stay)
        if 'action' in kw:
            if kw['action'] in ('stand', 'idle_talk', 'hip', 'power', 'point', 'cheer', 'cheer_one', 'victory', 'shrug'): kw['action'] = 'artist'
        elif len(a) >= 3 and a[2] in ('stand', 'idle_talk', 'hip', 'power', 'point', 'cheer', 'cheer_one', 'victory', 'shrug'):
            a = a[:2] + ('artist',) + a[3:]
        elif len(a) < 3:
            kw['action'] = 'artist'
    feat = getattr(P, 'featured', False)
    if feat:
        # side-character faces already on screen that a bigger artist could cover
        pre = [b for b in FACE_BOXES if b[2] - b[0] > 50]
        FEAT_INFO.append(dict(m=tuple(ctx.get_matrix()), x=x, y=y, h=h, pre=pre, upper=bool(kw.get('upper_only'))))
    if feat and LOOK['v'] and isinstance(O, dict) and not O.get('hospital'):
        O = dict(O, **LOOK['v'])      # this artist's own signature outfit for this part of the story
    if FEAT_SCALE != 1.0 and feat and not kw.get('upper_only'):
        sc = PLACE['s'] if PLACE['s'] else FEAT_SCALE
        h = h * sc                    # bigger featured artist so the face/expressions read on a phone
        x = x + PLACE['dx']           # nudged sideways when it would cover a side character's face
    if COW_ALL and getattr(P, 'species', None) != 'cow':
        cowify(P)
        if isinstance(O, dict):
            O['hood_up'] = False
    n0 = len(FACE_BOXES)
    r = _person(ctx, P, O, x, y, h, *a, **kw)
    if feat and len(FACE_BOXES) > n0:
        FEAT_HEAD[:] = [max(FACE_BOXES[n0:], key=lambda b: b[2] - b[0])]
        FEAT_HEAD.append(n0)
    return r


E.draw_person = _person_all


LIPSYNC = {'others_quiet': False}   # skits: only the character who is speaking moves the mouth


def _lip(P):
    if getattr(P, 'lipsync2', False) and MOUTH2['v'] is not None:
        return MOUTH2['v']
    if getattr(P, 'featured', False) and MOUTH['v'] is not None:
        return MOUTH['v']
    if LIPSYNC['others_quiet'] and MOUTH['v'] is not None:
        return 0.0                     # listening: mouth closed, no fake flapping
    return None


E.LIP['fn'] = _lip

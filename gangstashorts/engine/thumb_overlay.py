"""Overlay gold deco lettering on AI-generated thumbnail artwork.
usage: python3 thumb_overlay.py <art.png> <out.jpg> <vertical|horizontal> <header> <name> <tagline> <chain_text> <chain_x> <chain_y> <sign_x> <sign_y> <sign_w> <sign_h> [hook text]
"""
import sys, cairo
from PIL import Image
from engine import *
from thumb_cinematic import dtext, deco_frame, flourish, trivia_sign, diamond, GOLD, GOLD_D, DISPLAY

art, out, orient, header, name, tagline, chain_text = sys.argv[1:8]
cx, cy, sx, sy, sw, sh = map(float, sys.argv[8:14])
HOOK = sys.argv[14] if len(sys.argv) > 14 else ''
import os
SIGN = f"PART {os.environ['PART']}" if os.environ.get('PART') else 'TRIVIA'  # split videos: the red sign reads PART 1 / PART 2
BAND = 64  # gold-lettered border band, flush to the edge
import os, zlib
# Text angle variations: each video gets a tilt preset (TILT env A/B/C/D, or picked from the name)
TILTS = {'A': dict(head=0, name=-3, tag=2, hook=-1.5),
         'B': dict(head=-1.5, name=2.5, tag=-2.5, hook=1.5),
         'C': dict(head=0, name=-2, tag=-3.5, hook=-2),
         'D': dict(head=1.5, name=3, tag=-2, hook=1)}
TILT = TILTS.get(os.environ.get('TILT', ''), None) or TILTS['ABCD'[zlib.crc32(sys.argv[5].encode()) % 4]]


from thumb_textstyles import stext, fit_family, DESIGNS
DESIGN = DESIGNS.get(os.environ.get('DESIGN', ''), None) or DESIGNS['fire']  # pass DESIGN per video (fire/gothic/chrome rotation)


def tilted(deg, x, y, fn):
    ctx.save()
    ctx.translate(x, y)
    ctx.rotate(deg * 3.141592653589793 / 180)
    ctx.translate(-x, -y)
    fn()
    ctx.restore()

im = Image.open(art).convert('RGBA')
if orient == 'horizontal':
    W_, H_, k = 1920, 1080, 2
else:
    W_, H_, k = 1080, 1920, 1
im = im.resize((W_ * k, H_ * k), Image.LANCZOS)
im.save('/tmp/_art.png')
surf = cairo.ImageSurface.create_from_png('/tmp/_art.png')
ctx = cairo.Context(surf)
ctx.scale(k, k)


def fit(s, maxw, start):
    size = start
    ctx.select_font_face(DISPLAY, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    while size > 40:
        ctx.set_font_size(size)
        if ctx.text_extents(s).x_advance < maxw:
            return size
        size -= 4
    return size


# chain pendant text (like the RAKIM chain in the example)
if chain_text != '-':
    dtext(ctx, chain_text, cx, cy, 40 if orient == 'vertical' else 30, seed=3, grit=0.3)
# TRIVIA inside the red sign
if sw < 0:
    trivia_sign(ctx, sx, sy, sh, SIGN)
elif sw > 0:
    dtext(ctx, SIGN, sx, sy, min(sh * 0.62, sw * 0.32), c='#ffe6c9', seed=9, grit=0.4)

if orient == 'vertical':
    # darken top band + header
    vgrad(ctx, 0, 0, W_, 330, [(0, '#000000', 0.92), (1, '#000000', 0.0)])
    HY = 165
    if os.environ.get('PRESENTS', '1') != '0':
        # channel title "GANGSTASHORTS PRESENTS", on the same row as the TRIVIA sign (left of it)
        ctx.select_font_face('Anton', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
        ctx.set_font_size(50)
        a_, b_ = 'GANGSTASHORTS', 'PRESENTS'
        wa = ctx.text_extents(a_).x_advance; wb = ctx.text_extents(b_).x_advance
        right = (sx - abs(sw) * 0 - 200) if sw < 0 else W_ - 100
        cxp = (100 + right) / 2 if sw < 0 else W_ / 2
        cyp = sy if sw < 0 else 330
        bw = max(wa, wb) + 56
        fill_rrect(ctx, cxp - bw / 2, cyp - 70, bw, 140, 12, '#000000', 0.8)
        ctx.rectangle(cxp - bw / 2, cyp - 70, bw, 140); ctx.set_line_width(3); col(ctx, GOLD); ctx.stroke()
        for txt, w_, y_, c in ((a_, wa, cyp - 8, GOLD), (b_, wb, cyp + 52, '#ffffff')):
            ctx.move_to(cxp - w_ / 2, y_); ctx.text_path(txt)
            ctx.set_line_width(6); col(ctx, '#000000'); ctx.stroke_preserve(); col(ctx, c); ctx.fill()
    hs = fit(header, 840, 200)
    tilted(TILT['head'], W_ / 2, HY, lambda: dtext(ctx, header, W_ / 2, HY, hs, seed=7))
    line(ctx, 100, 268, (sx - sw / 2 - 30) if (sw > 0 and sy - sh / 2 < 290) else W_ - 100, 268, 3, GOLD, cap=cairo.LINE_CAP_BUTT)
    # bottom name panel
    vgrad(ctx, 0, 1300, W_, 140, [(0, '#000000', 0.0), (1, '#000000', 0.85)])
    fill_rrect(ctx, 50, 1420, W_ - 100, 410, 4, '#0b0704', 0.93)
    for off, lw in ((0, 3), (14, 1.5)):
        ctx.rectangle(50 + off, 1420 + off, W_ - 100 - 2 * off, 410 - 2 * off)
        ctx.set_line_width(lw)
        col(ctx, GOLD if off == 0 else GOLD_D)
        ctx.stroke()
    if tagline != '-':
        ns = fit_family(ctx, name, W_ - 240, 250, DESIGN['name'])
        tilted(TILT['name'], W_ / 2, 1560, lambda: stext(ctx, name, W_ / 2, 1560, ns, DESIGN['name'], seed=13))
        ts = fit_family(ctx, tagline, W_ - 300, 112, DESIGN['tag'])
        ts = min(ts, 92) if DESIGN['tag'] == 'stamp' else ts
        def _tag():
            if DESIGN['tag'] != 'stamp':
                ctx.select_font_face('Anton', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
                ctx.set_font_size(ts)
                tw = ctx.text_extents(tagline).x_advance
                fill_rrect(ctx, W_ / 2 - tw / 2 - 30, 1738 - ts * 0.62, tw + 60, ts * 1.24, 10, '#000000', 0.72)
            stext(ctx, tagline, W_ / 2, 1738, ts, DESIGN['tag'], seed=17)
        tilted(TILT['tag'], W_ / 2, 1738, _tag)
        flourish(ctx, W_ / 2, 1808, 0.7)
    else:
        ns = fit(name, W_ - 200, 320)
        dtext(ctx, name, W_ / 2, 1595, ns, seed=13)
        flourish(ctx, W_ / 2, 1800, 0.85)
else:
    # right-hand panel for header + name
    vgrad(ctx, 0, 0, W_, 120, [(0, '#000000', 0.8), (1, '#000000', 0.0)])
    px, pw = 1230, 620
    fill_rrect(ctx, px, 80, pw, 920, 4, '#0b0704', 0.9)
    ctx.rectangle(px, 80, pw, 920)
    ctx.set_line_width(3)
    col(ctx, GOLD)
    ctx.stroke()
    words = header.split()
    mid = (len(words) + 1) // 2
    hs = min(fit(' '.join(words[:mid]), pw - 80, 150), fit(' '.join(words[mid:]), pw - 80, 150))
    dtext(ctx, ' '.join(words[:mid]), px + pw / 2, 210, hs, seed=7)
    dtext(ctx, ' '.join(words[mid:]), px + pw / 2, 210 + hs * 1.0, hs, seed=8)
    line(ctx, px + 40, 460, px + pw - 40, 460, 3, GOLD, cap=cairo.LINE_CAP_BUTT)
    ns = fit(name, pw - 70, 280)
    dtext(ctx, name, px + pw / 2, 650, ns, seed=13)
    if tagline != '-':
        dtext(ctx, tagline, px + pw / 2, 830, 46, c='#e9c46a', seed=17, grit=0.3)
    flourish(ctx, px + pw / 2, 920, 0.6)


def wrap(s, size, maxw, family='Anton'):
    ctx.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    lines, cur = [], ''
    for w in s.split():
        t = (cur + ' ' + w).strip()
        if ctx.text_extents(t).x_advance > maxw and cur:
            lines.append(cur)
            cur = w
        else:
            cur = t
    lines.append(cur)
    return lines


def hook_plate(txt):
    # the spoken hook, minus the opener already used as the header
    t = txt.strip()
    for op in (header.rstrip('?:!. '),):
        if t.lower().startswith(op.lower()):
            t = t[len(op):].lstrip('?:!., ')
            t = t[:1].upper() + t[1:]
    size = 78
    while True:
        ls = wrap(t.upper(), size, 840)
        if len(ls) <= 3 or size <= 52:
            break
        size -= 3
    lh = size * 1.12
    h = lh * len(ls) + 44
    y0 = 1392 - h
    fill_rrect(ctx, 70, y0, W_ - 140, h, 18, DESIGN['plate'], 0.86)
    rrect(ctx, 70, y0, W_ - 140, h, 18)
    ctx.set_line_width(4)
    col(ctx, DESIGN['edge'])
    ctx.stroke()
    ctx.select_font_face('Anton', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    for i, l in enumerate(ls):
        e = ctx.text_extents(l)
        x = W_ / 2 - e.x_advance / 2
        y = y0 + 22 + lh * i + lh * 0.82
        ctx.move_to(x, y)
        ctx.text_path(l)
        ctx.set_line_width(8)
        col(ctx, '#000000')
        ctx.stroke_preserve()
        col(ctx, DESIGN['hook'])
        ctx.fill()


def gold_band():
    b = BAND
    ctx.save()
    ctx.rectangle(0, 0, W_, H_)
    ctx.rectangle(b, b, W_ - 2 * b, H_ - 2 * b)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    col(ctx, '#0b0704')
    ctx.fill()
    ctx.restore()
    unit = 'gangstashorts  \u2022  '
    ctx.select_font_face('Anton', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(36)
    uw = ctx.text_extents(unit).x_advance
    g = cairo.LinearGradient(0, -18, 0, 18)
    for st, c_ in ((0, '#fff1b8'), (0.5, GOLD), (1, GOLD_D)):
        g.add_color_stop_rgb(st, *hx(c_))
    # each side: (origin x, origin y, angle, length)
    for ox, oy, ang, L in ((b, b / 2, 0, W_ - 2 * b), (W_ - b / 2, b, PI / 2, H_ - 2 * b),
                           (b, H_ - b / 2, 0, W_ - 2 * b), (b / 2, H_ - b, -PI / 2, H_ - 2 * b)):
        ctx.save()
        ctx.translate(ox, oy)
        ctx.rotate(ang)
        ctx.rectangle(0, -b / 2, L, b)
        ctx.clip()
        n = int(L // uw) + 1
        off = (L - n * uw) / 2 if L > uw else 0
        off = (L - (int(L // uw)) * uw) / 2
        for k in range(int(L // uw)):
            ctx.move_to(off + k * uw, 13)
            ctx.text_path(unit)
        ctx.set_line_width(4)
        col(ctx, '#000000')
        ctx.stroke_preserve()
        ctx.set_source(g)
        ctx.fill()
        ctx.restore()
    for cx_, cy_ in ((b / 2, b / 2), (W_ - b / 2, b / 2), (b / 2, H_ - b / 2), (W_ - b / 2, H_ - b / 2)):
        diamond(ctx, cx_, cy_, 30)
    ctx.rectangle(b, b, W_ - 2 * b, H_ - 2 * b)
    ctx.set_line_width(3)
    col(ctx, GOLD)
    ctx.stroke()


if orient == 'vertical' and HOOK:
    tilted(TILT['hook'], W_ / 2, 1300, lambda: hook_plate(HOOK))
if orient == 'vertical':
    gold_band()
    ctx.save()
    ctx.translate(BAND - 14, BAND - 14)
    deco_frame(ctx, W_ - 2 * (BAND - 14), H_ - 2 * (BAND - 14), 1.0)
    ctx.restore()
else:
    deco_frame(ctx, W_, H_, 1.0)
surf.write_to_png('/tmp/_out.png')
Image.open('/tmp/_out.png').convert('RGB').save(out, quality=95, subsampling=0)
print('ok', out)

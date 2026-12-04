"""Thumbnail formula v4, the "sweet spot" hybrid (2026-12-03).
Old gangstashorts look (gold lettered border, deco frame, big styled NAME on a gold-edged plate, red sign)
+ new rules (one focal point, max 3 big hook words, arrow/circle cue, PART badge, high contrast,
bottom-right clear on horizontals).

SWEET SPOT (vertical 1080x1920): every word sits inside the centre 3:4 crop (y 240-1680), which is what the
TikTok / Reels profile grids and the YouTube Shorts shelf show, and inside x 90-990 (clear of side UI).
  y 280-880   focal subject / face: nothing on it except the cue ring/arrow (arrow comes from above)
  y 900-1300  hook words (1-2, the twist word in red), stacked right on the NAME plate
  y 1330-1610 NAME plate (name first rule; old gold design)
  PART sign   red sign (old TRIVIA sign style), top right, y ~340
  Eye path: face -> hook words -> name, all in one glance; text is one block, never split top + bottom.
  outside the crop: only the gold border band (brand), never words that matter.
SWEET SPOT (horizontal 1280x720): subject left ~50%; gold panel right (x 690-1230, y 40-560) holding
hook words on top and NAME below; bottom-right corner (x>1060, y>590) left empty for the timestamp.

usage: python3 thumb_v4.py <art> <out.jpg> <vertical|horizontal> "<HOOK1|!HOOK2>" "<NAME>" [part] [cue_x cue_y]
env DESIGN = gold|chrome|fire|gothic|comic|army|graffiti (name style, rotate per video)
"""
import sys, os, math, cairo
from PIL import Image, ImageEnhance
from engine import *
from thumb_cinematic import dtext, diamond, flourish, GOLD, GOLD_D
from thumb_textstyles import stext, fit_family, DESIGNS

art, out, orient, hook, name = sys.argv[1:6]
part = sys.argv[6] if len(sys.argv) > 6 else ''
cue = tuple(map(float, sys.argv[7:9])) if len(sys.argv) > 8 else None
DESIGN = DESIGNS.get(os.environ.get('DESIGN', 'gold'), DESIGNS['gold'])
V = orient == 'vertical'
W_, H_ = (1080, 1920) if V else (1280, 720)
RED_ = '#ff2a2a'

im = Image.open(art).convert('RGB').resize((W_, H_), Image.LANCZOS)
im = ImageEnhance.Brightness(im).enhance(1.10)
im = ImageEnhance.Contrast(im).enhance(1.14)
im = ImageEnhance.Color(im).enhance(1.12)
im.save('/tmp/_t4.png')
surf = cairo.ImageSurface.create_from_png('/tmp/_t4.png')
ctx = cairo.Context(surf)


def fitA(s, maxw, start):
    ctx.select_font_face('Anton', 0, 0)
    size = start
    while size > 30:
        ctx.set_font_size(size)
        if ctx.text_extents(s).x_advance <= maxw:
            return size
        size -= 4
    return size


def big(s, x, y, size, c):
    """Heavy Anton word: drop shadow, black outline, gold or red gradient (new-rule contrast)."""
    ctx.select_font_face('Anton', 0, 0); ctx.set_font_size(size)
    e = ctx.text_extents(s); x0 = x - e.x_advance / 2; y0 = y + size * 0.36
    ctx.move_to(x0 + size * 0.04, y0 + size * 0.05); ctx.text_path(s); col(ctx, '#000000', 0.75); ctx.fill()
    ctx.move_to(x0, y0); ctx.text_path(s)
    ctx.set_line_width(size * 0.12); ctx.set_line_join(cairo.LINE_JOIN_ROUND); col(ctx, '#000000'); ctx.stroke_preserve()
    g = cairo.LinearGradient(0, y0 - size * 0.75, 0, y0)
    if c == 'red':
        g.add_color_stop_rgb(0, 1, 0.45, 0.4); g.add_color_stop_rgb(1, 0.85, 0.05, 0.05)
    else:
        g.add_color_stop_rgb(0, 1, 0.95, 0.62); g.add_color_stop_rgb(0.5, 1, 0.78, 0.17); g.add_color_stop_rgb(1, 0.8, 0.5, 0.05)
    ctx.set_source(g); ctx.fill()


def red_sign(x, y, s, txt):
    """The old TRIVIA sign, reused as the PART badge."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.06)
    radial_glow(ctx, 0, 0, 200 * s, '#ff2a2a', 0.35)
    fill_rrect(ctx, -140 * s, -60 * s, 280 * s, 120 * s, 6 * s, '#b3121b')
    rrect(ctx, -140 * s, -60 * s, 280 * s, 120 * s, 6 * s); ctx.set_line_width(5 * s); col(ctx, '#ff6b6b'); ctx.stroke()
    dtext(ctx, txt, 0, 0, 74 * s, c='#ffe6c9', seed=9, grit=0.4)
    ctx.restore()


def arrow_to(x0, y0, x1, y1, sc=1.0):
    a = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0)
    ctx.save(); ctx.translate(x0, y0); ctx.rotate(a); ctx.scale(sc, sc); L /= sc
    pts = [(0, -14), (L - 60, -14), (L - 60, -36), (L, 0), (L - 60, 36), (L - 60, 14), (0, 14)]
    for lw_, cc in ((16, '#000000'), (0, RED_)):
        ctx.new_path(); ctx.move_to(*pts[0])
        for p in pts[1:]:
            ctx.line_to(*p)
        ctx.close_path()
        if lw_:
            ctx.set_line_width(lw_); col(ctx, cc); ctx.stroke()
        else:
            col(ctx, cc); ctx.fill()
    ctx.restore()


def ring(x, y, r):
    for lw_, cc in ((18, '#000000'), (9, RED_)):
        ctx.new_path(); ctx.arc(x, y, r, 0, 2 * math.pi); ctx.set_line_width(lw_); col(ctx, cc); ctx.stroke()


def gold_band(b):
    """Old signature: border band lettered 'gangstashorts •' with diamond corners."""
    ctx.save(); ctx.rectangle(0, 0, W_, H_); ctx.rectangle(b, b, W_ - 2 * b, H_ - 2 * b)
    ctx.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); col(ctx, '#0b0704'); ctx.fill(); ctx.restore()
    unit = 'gangstashorts  •  '
    ctx.select_font_face('Anton', 0, 0); ctx.set_font_size(b * 0.56)
    uw = ctx.text_extents(unit).x_advance
    g = cairo.LinearGradient(0, -b * 0.3, 0, b * 0.3)
    for st, c_ in ((0, '#fff1b8'), (0.5, GOLD), (1, GOLD_D)):
        g.add_color_stop_rgb(st, *hx(c_))
    for ox, oy, ang, L in ((b, b / 2, 0, W_ - 2 * b), (W_ - b / 2, b, PI / 2, H_ - 2 * b),
                           (b, H_ - b / 2, 0, W_ - 2 * b), (b / 2, H_ - b, -PI / 2, H_ - 2 * b)):
        ctx.save(); ctx.translate(ox, oy); ctx.rotate(ang)
        ctx.rectangle(0, -b / 2, L, b); ctx.clip()
        n = int(L // uw); off = (L - n * uw) / 2
        for k in range(n):
            ctx.move_to(off + k * uw, b * 0.2); ctx.text_path(unit)
        ctx.set_line_width(3); col(ctx, '#000000'); ctx.stroke_preserve(); ctx.set_source(g); ctx.fill()
        ctx.restore()
    for cx_, cy_ in ((b / 2, b / 2), (W_ - b / 2, b / 2), (b / 2, H_ - b / 2), (W_ - b / 2, H_ - b / 2)):
        diamond(ctx, cx_, cy_, b * 0.45)
    for off, lw in ((0, 3), (12, 1.5)):
        ctx.rectangle(b + off, b + off, W_ - 2 * (b + off), H_ - 2 * (b + off))
        ctx.set_line_width(lw); col(ctx, GOLD if off == 0 else GOLD_D); ctx.stroke()


def name_plate(x, y, w, h, nm, maxsize):
    fill_rrect(ctx, x, y, w, h, 4, '#0b0704', 0.9)
    for off, lw in ((0, 3), (12, 1.5)):
        ctx.rectangle(x + off, y + off, w - 2 * off, h - 2 * off)
        ctx.set_line_width(lw); col(ctx, GOLD if off == 0 else GOLD_D); ctx.stroke()
    ns = fit_family(ctx, nm, w - 90, maxsize, DESIGN['name'])
    stext(ctx, nm, x + w / 2, y + h * 0.47, ns, DESIGN['name'], seed=13)
    return ns


lines = [w.strip() for w in hook.split('|') if w.strip()][:2]
if V:
    vgrad(ctx, 0, 0, W_, 420, [(0, '#000000', 0.85), (1, '#000000', 0.0)])
    vgrad(ctx, 0, 860, W_, 1060, [(0, '#000000', 0.0), (0.3, '#000000', 0.72), (1, '#000000', 0.95)])
    # hook words: lower-third sweet spot, stacked right on top of the NAME plate (face zone y 280-880 stays clean)
    sizes = [fitA(l.lstrip('!'), 880, 190) for l in lines]
    sz = min(sizes) if sizes else 0
    y = 1290 - sz * 0.62 - sz * 0.98 * (len(lines) - 1)
    for l in lines:
        big(l.lstrip('!'), W_ / 2, y, sz, 'red' if l.startswith('!') else 'gold')
        y += sz * 0.98
    if cue:
        ring(cue[0], cue[1], 90)
        arrow_to(cue[0] + 300, cue[1] - 330, cue[0] + 66, cue[1] - 90)
    # NAME plate (ends at 1610 < 1680 crop line)
    name_plate(90, 1330, W_ - 180, 280, name, 220)
    flourish(ctx, W_ / 2, 1650, 0.55)
    if part:
        red_sign(W_ - 220, 340, 0.95, f'PART {part}')
    gold_band(48)
else:
    vgrad(ctx, 0, 0, W_, 140, [(0, '#000000', 0.7), (1, '#000000', 0.0)])
    g = cairo.LinearGradient(W_ * 0.45, 0, W_, 0)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.0); g.add_color_stop_rgba(0.3, 0.02, 0.02, 0.03, 0.7); g.add_color_stop_rgba(1, 0.02, 0.02, 0.03, 0.88)
    ctx.rectangle(0, 0, W_, H_); ctx.set_source(g); ctx.fill()
    px, pw = 700, 520
    cx = px + pw / 2
    sizes = [fitA(l.lstrip('!'), pw - 40, 150) for l in lines]
    sz = min(sizes) if sizes else 0
    y = 150 if not part else 175
    for l in lines:
        big(l.lstrip('!'), cx, y, sz, 'red' if l.startswith('!') else 'gold')
        y += sz * 0.98
    name_plate(px + 20, max(y - sz * 0.25, 330), pw - 40, 170, name, 130)
    if part:
        red_sign(px + 70, 62, 0.5, f'PART {part}')
    if cue:
        ring(cue[0], cue[1], 58)
        arrow_to(cue[0] + 50, cue[1] + 250, cue[0] + 12, cue[1] + 66, 0.8)
    # thin gold frame + lettered top edge only; bottom-right corner left clear for the timestamp
    ctx.rectangle(6, 6, W_ - 12, H_ - 12); ctx.set_line_width(5); col(ctx, GOLD); ctx.stroke()
    for cx_, cy_ in ((6, 6), (W_ - 6, 6), (6, H_ - 6)):
        diamond(ctx, cx_, cy_, 16)
surf.write_to_png('/tmp/_t4o.png')
Image.open('/tmp/_t4o.png').convert('RGB').save(out, quality=93, subsampling=0)
print(out)

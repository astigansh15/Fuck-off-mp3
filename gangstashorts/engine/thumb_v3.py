"""Thumbnail formula v3 (2026-12-02 rules): one focal point + max 3 big words, high contrast,
visual cue, PART badge for split videos, channel badge. Vertical 1080x1920 and horizontal 1280x720.
usage: python3 thumb_v3.py <art.png> <out.jpg> <vertical|horizontal> "<WORD1|WORD2|...>" [part] [cue_x cue_y]
  words: up to 3 words, '|' = line break; a word starting with '!' is drawn in red.
  part: '' / '1' / '2'.  cue: screen point the arrow/circle points at (the mystery detail).
"""
import sys, math, cairo
from PIL import Image, ImageEnhance
from engine import *

art, out, orient, words = sys.argv[1:5]
part = sys.argv[5] if len(sys.argv) > 5 else ''
cue = tuple(map(float, sys.argv[6:8])) if len(sys.argv) > 7 else None
V = orient == 'vertical'
W_, H_ = (1080, 1920) if V else (1280, 720)
GOLD = '#ffc72c'
RED_ = '#ff2a2a'

im = Image.open(art).convert('RGB').resize((W_, H_), Image.LANCZOS)
im = ImageEnhance.Brightness(im).enhance(1.12)
im = ImageEnhance.Contrast(im).enhance(1.12)
im = ImageEnhance.Color(im).enhance(1.15)
im.save('/tmp/_t3.png')
surf = cairo.ImageSurface.create_from_png('/tmp/_t3.png')
ctx = cairo.Context(surf)


def big(s, x, y, size, c, align='center', ow=None):
    ctx.select_font_face('Anton', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    e = ctx.text_extents(s)
    x0 = x - e.x_advance / 2 if align == 'center' else (x - e.x_advance if align == 'right' else x)
    y0 = y + size * 0.36
    ctx.move_to(x0 + size * 0.04, y0 + size * 0.05); ctx.text_path(s); col(ctx, '#000000', 0.75); ctx.fill()
    ctx.move_to(x0, y0); ctx.text_path(s)
    ctx.set_line_width(ow or size * 0.12); ctx.set_line_join(cairo.LINE_JOIN_ROUND); col(ctx, '#000000'); ctx.stroke_preserve()
    g = cairo.LinearGradient(0, y0 - size * 0.75, 0, y0)
    if c == 'red':
        g.add_color_stop_rgb(0, 1, 0.45, 0.4); g.add_color_stop_rgb(1, 0.85, 0.05, 0.05)
    elif c == 'white':
        g.add_color_stop_rgb(0, 1, 1, 1); g.add_color_stop_rgb(1, 0.85, 0.87, 0.9)
    else:
        g.add_color_stop_rgb(0, 1, 0.9, 0.45); g.add_color_stop_rgb(1, 1, 0.62, 0.05)
    ctx.set_source(g); ctx.fill()
    return e.x_advance


def fit(s, maxw, start):
    ctx.select_font_face('Anton', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    size = start
    while size > 30:
        ctx.set_font_size(size)
        if ctx.text_extents(s).x_advance <= maxw:
            return size
        size -= 4
    return size


def badge(x, y, s, txt, bg, fg='#ffffff', rot=-0.06):
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot)
    ctx.select_font_face('Anton', 0, 0); ctx.set_font_size(s)
    w = ctx.text_extents(txt).x_advance + s * 0.8
    fill_rrect(ctx, -w / 2 + 6, -s * 0.72 + 8, w, s * 1.44, s * 0.22, '#000000', 0.6)
    fill_rrect(ctx, -w / 2, -s * 0.72, w, s * 1.44, s * 0.22, bg)
    rrect(ctx, -w / 2, -s * 0.72, w, s * 1.44, s * 0.22); ctx.set_line_width(max(3, s * 0.07)); col(ctx, '#000'); ctx.stroke()
    big(txt, 0, 0, s, 'white' if fg == '#ffffff' else 'gold', ow=s * 0.1)
    ctx.restore()


def presents(x, y, s):
    ctx.select_font_face('Anton', 0, 0); ctx.set_font_size(s)
    a = 'GANGSTASHORTS'; w = ctx.text_extents(a).x_advance + s
    fill_rrect(ctx, x - w / 2, y - s * 0.75, w, s * 1.5, 8, '#000000', 0.78)
    rrect(ctx, x - w / 2, y - s * 0.75, w, s * 1.5, 8); ctx.set_line_width(3); col(ctx, GOLD); ctx.stroke()
    big(a, x, y, s, 'gold', ow=s * 0.08)


def arrow_to(x0, y0, x1, y1, c=RED_):
    a = math.atan2(y1 - y0, x1 - x0); L = math.hypot(x1 - x0, y1 - y0)
    ctx.save(); ctx.translate(x0, y0); ctx.rotate(a)
    pts = [(0, -14), (L - 60, -14), (L - 60, -36), (L, 0), (L - 60, 36), (L - 60, 14), (0, 14)]
    for lw_, cc in ((16, '#000000'), (0, c)):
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


lines = [w.strip() for w in words.split('|') if w.strip()]
if V:
    # dark falloff top + bottom so the words pop; subject stays lit in the middle
    vgrad(ctx, 0, 0, W_, 520, [(0, '#000000', 0.85), (1, '#000000', 0.0)])
    vgrad(ctx, 0, 1300, W_, 620, [(0, '#000000', 0.0), (1, '#000000', 0.9)])
    presents(W_ / 2, 150, 46)
    y = 1420
    for ln in lines:
        red = ln.startswith('!'); s = ln.lstrip('!')
        sz = fit(s, W_ - 140, 230)
        big(s, W_ / 2, y, sz, 'red' if red else 'gold')
        y += sz * 1.02
    if cue:
        ring(cue[0], cue[1], 95)
        arrow_to(cue[0] + 300, cue[1] + 360, cue[0] + 70, cue[1] + 95)
    if part:
        badge(W_ - 220, 330, 96, f'PART {part}', '#e10600', rot=0.07)
    # thin gold frame
    ctx.rectangle(14, 14, W_ - 28, H_ - 28); ctx.set_line_width(10); col(ctx, GOLD); ctx.stroke()
else:
    # subject on the left ~50%; text on the right; bottom-right corner (timestamp) kept clear
    g = cairo.LinearGradient(W_ * 0.4, 0, W_, 0)
    g.add_color_stop_rgba(0, 0, 0, 0, 0.0); g.add_color_stop_rgba(0.35, 0.02, 0.04, 0.12, 0.75); g.add_color_stop_rgba(1, 0.02, 0.04, 0.12, 0.9)
    ctx.rectangle(0, 0, W_, H_); ctx.set_source(g); ctx.fill()
    cx = W_ * 0.79
    y = 170 if len(lines) == 3 else 210
    for ln in lines:
        red = ln.startswith('!'); s = ln.lstrip('!')
        sz = fit(s, W_ * 0.36, 160)
        big(s, cx, y, sz, 'red' if red else 'gold')
        y += sz * 1.0
    if cue:
        ring(cue[0], cue[1], 60)
        arrow_to(cue[0] + 170, cue[1] + 200, cue[0] + 45, cue[1] + 55)
    presents(150, 50, 26)
    if part:
        badge(W_ * 0.79, 70, 50, f'PART {part}', '#e10600', rot=0.0)
    ctx.rectangle(6, 6, W_ - 12, H_ - 12); ctx.set_line_width(6); col(ctx, GOLD); ctx.stroke()
    # keep bottom-right clear: nothing drawn below y=600 on the right 300 px
surf.write_to_png('/tmp/_t3o.png')
Image.open('/tmp/_t3o.png').convert('RGB').save(out, quality=92)
print(out)

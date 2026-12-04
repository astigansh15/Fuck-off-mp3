"""Text design variations for thumbnails.

stext(ctx, s, x, y, size, style, seed) draws centered text at (x, y) in one of these styles:
  gold, chrome, fire, neon_pink, neon_cyan, graffiti, army, comic, gothic, stamp, white
fit_family(ctx, s, maxw, start, style) returns the largest size that fits maxw.
DESIGNS maps a design name to the style of the name and the tagline, and the hook plate colors.
"""
import cairo, random
from engine import hx, col, fill_ellipse, radial_glow
from thumb_cinematic import dtext

FAMILY = {
    'gold': 'Anton', 'chrome': 'Anton', 'fire': 'Anton', 'white': 'Anton',
    'neon_pink': 'Anton', 'neon_cyan': 'Anton',
    'graffiti': 'Anton', 'army': 'Black Ops One', 'comic': 'Bangers',
    'gothic': 'Anton', 'stamp': 'Anton',
}

DESIGNS = {
    'gold':    dict(name='gold',     tag='gold',      plate='#0b0704', edge='#f2b632', hook='#fff6e0'),
    'chrome':  dict(name='chrome',   tag='fire',      plate='#05070c', edge='#cfd8e6', hook='#ffffff'),
    'fire':    dict(name='fire',     tag='neon_cyan', plate='#120302', edge='#ff7a1a', hook='#fff1d6'),
    'gothic':  dict(name='gothic',   tag='gold',      plate='#070707', edge='#e8e8e8', hook='#ffffff'),
    'comic':   dict(name='comic',    tag='neon_pink', plate='#0a0a14', edge='#ffd400', hook='#ffe94d'),
    'army':    dict(name='army',     tag='stamp',     plate='#0b0d06', edge='#b9b48a', hook='#f1ecd0'),
    'graffiti': dict(name='graffiti', tag='chrome',   plate='#06060a', edge='#ff2bd6', hook='#ffffff'),
}


def fit_family(ctx, s, maxw, start, style):
    ctx.select_font_face(FAMILY.get(style, 'Anton'), cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    size = start
    while size > 36:
        ctx.set_font_size(size)
        if ctx.text_extents(s).x_advance < maxw:
            return size
        size -= 4
    return size


def _path(ctx, s, x, y, size, family):
    ctx.select_font_face(family, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)
    e = ctx.text_extents(s)
    x0 = x - e.x_advance / 2
    y0 = y - (e.y_bearing + e.height / 2)  # visually centered on y
    return x0, y0, e


def _grad(ctx, y0, size, stops):
    g = cairo.LinearGradient(0, y0 - size * 0.8, 0, y0)
    for st, c in stops:
        g.add_color_stop_rgb(st, *hx(c))
    return g


def _speckle(ctx, x0, y0, e, size, seed, c, n_scale=1.0):
    rng = random.Random(seed)
    for _ in range(int(e.x_advance * size / 520 * n_scale)):
        px = x0 + rng.uniform(0, e.x_advance)
        py = y0 + e.y_bearing + rng.uniform(0, e.height)
        r = rng.uniform(0.5, 2.2) * size / 140
        fill_ellipse(ctx, px, py, r * rng.uniform(0.6, 1.6), r, c, rng.uniform(0.3, 0.8))


def stext(ctx, s, x, y, size, style='gold', seed=1):
    if style == 'gold':
        return dtext(ctx, s, x, y, size, seed=seed)
    fam = FAMILY.get(style, 'Anton')
    x0, y0, e = _path(ctx, s, x, y, size, fam)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)

    def shape(dx=0, dy=0):
        ctx.new_path()
        ctx.move_to(x0 + dx, y0 + dy)
        ctx.text_path(s)

    if style in ('neon_pink', 'neon_cyan'):
        glow = '#ff2bd6' if style == 'neon_pink' else '#2bd9ff'
        for w, a in ((size * 0.40, 0.10), (size * 0.28, 0.18), (size * 0.18, 0.35)):
            shape(); ctx.set_line_width(w); col(ctx, glow, a); ctx.stroke()
        shape(); ctx.set_line_width(size * 0.10); col(ctx, '#000000'); ctx.stroke()
        shape(); ctx.set_line_width(size * 0.05); col(ctx, glow); ctx.stroke_preserve()
        col(ctx, '#ffffff'); ctx.fill()
    elif style == 'fire':
        radial_glow(ctx, x, y, e.x_advance * 0.6, '#ff5a00', 0.35)
        shape(size * 0.03, size * 0.04); col(ctx, '#000000', 0.7); ctx.fill()
        shape(); ctx.set_line_width(size * 0.10); col(ctx, '#1a0200'); ctx.stroke_preserve()
        ctx.set_source(_grad(ctx, y0, size, ((0, '#fff27a'), (0.45, '#ffae1a'), (0.8, '#ff4a0a'), (1, '#b3120a'))))
        ctx.fill()
    elif style == 'chrome':
        shape(size * 0.03, size * 0.05); col(ctx, '#000000', 0.75); ctx.fill()
        shape(); ctx.set_line_width(size * 0.11); col(ctx, '#000000'); ctx.stroke_preserve()
        ctx.set_line_width(size * 0.035); col(ctx, '#8fa3bf'); ctx.stroke_preserve()
        ctx.set_source(_grad(ctx, y0, size, ((0, '#ffffff'), (0.42, '#c9d3e0'), (0.5, '#8a98ad'),
                                             (0.62, '#eef3fa'), (1, '#8796ab'))))
        ctx.fill()
    elif style == 'gothic':
        shape(size * 0.03, size * 0.05); col(ctx, '#000000', 0.8); ctx.fill()
        shape(); ctx.set_line_width(size * 0.12); col(ctx, '#000000'); ctx.stroke_preserve()
        ctx.set_line_width(size * 0.05); col(ctx, '#f2b632'); ctx.stroke_preserve()
        ctx.set_source(_grad(ctx, y0, size, ((0, '#ffffff'), (0.6, '#e6e6e6'), (1, '#9a9a9a'))))
        ctx.fill()
    elif style == 'graffiti':
        shape(size * 0.06, size * 0.06); col(ctx, '#e0103a'); ctx.fill()
        shape(); ctx.set_line_width(size * 0.11); col(ctx, '#000000'); ctx.stroke_preserve()
        col(ctx, '#ffffff'); ctx.fill()
    elif style == 'comic':
        shape(size * 0.07, size * 0.07); ctx.set_line_width(size * 0.12); col(ctx, '#d0021b'); ctx.stroke_preserve(); ctx.fill()
        shape(); ctx.set_line_width(size * 0.12); col(ctx, '#000000'); ctx.stroke_preserve()
        ctx.set_source(_grad(ctx, y0, size, ((0, '#fff9a6'), (0.5, '#ffd400'), (1, '#ff9d00'))))
        ctx.fill()
    elif style == 'army':
        shape(size * 0.03, size * 0.04); col(ctx, '#000000', 0.7); ctx.fill()
        shape(); ctx.set_line_width(size * 0.10); col(ctx, '#000000'); ctx.stroke_preserve()
        ctx.set_source(_grad(ctx, y0, size, ((0, '#e3dcae'), (1, '#a59a63'))))
        ctx.fill_preserve()
        ctx.save(); ctx.clip(); _speckle(ctx, x0, y0, e, size, seed, '#3b3a1c', 0.6); ctx.restore()
    elif style == 'stamp':
        pad = size * 0.28
        bw, bh = e.x_advance + pad * 2, e.height + pad * 1.6
        bx, by = x - bw / 2, y - bh / 2
        ctx.new_path(); ctx.rectangle(bx, by, bw, bh); col(ctx, '#c81414'); ctx.fill()
        ctx.rectangle(bx, by, bw, bh); ctx.set_line_width(size * 0.06); col(ctx, '#000000'); ctx.stroke()
        shape(); col(ctx, '#ffffff'); ctx.fill()
    else:  # white
        shape(size * 0.03, size * 0.05); col(ctx, '#000000', 0.7); ctx.fill()
        shape(); ctx.set_line_width(size * 0.08); col(ctx, '#000000'); ctx.stroke_preserve()
        col(ctx, '#ffffff'); ctx.fill()
    ctx.new_path()
    return e.x_advance

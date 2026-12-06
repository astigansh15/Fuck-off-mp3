# HIP-HOP MYTHS - shared helpers for myth episodes (exec'd by spec_mythN.py after spec_nyc_common/spec_cream_common)
# ---------------- vision boards (vivid, detailed) ----------------
def _vclip(ctx):
    ctx.save(); ctx.rectangle(VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0); ctx.clip()


def _vtitle(ctx, s, y=None, size=34, c='#ffffff', o='#1b1b1b'):
    text(ctx, s, 540, VBY0 + 92 if y is None else y, size, c, outline=o, ow=7)


def _rays(ctx, x, y, n, r, c, a, t, spin=0.05):
    for k in range(n):
        an = k * 2 * PI / n + t * spin
        poly(ctx, [(x, y), (x + math.cos(an - 0.07) * r, y + math.sin(an - 0.07) * r),
                   (x + math.cos(an + 0.07) * r, y + math.sin(an + 0.07) * r)], c, a)


def _coin(ctx, x, y, r, t, spin=True, label='50¢'):
    sx = abs(math.cos(t * 2.2)) * 0.85 + 0.15 if spin else 1.0
    ctx.save(); ctx.translate(x, y); ctx.scale(sx, 1)
    radial_glow(ctx, 0, 0, r * 1.5, '#fff3b0', 0.35)
    fill_ellipse(ctx, 0, 0, r, r, '#b08d57'); fill_ellipse(ctx, 0, 0, r * 0.9, r * 0.9, '#d4af37')
    fill_ellipse(ctx, -r * 0.25, -r * 0.3, r * 0.35, r * 0.2, '#fff3b0', 0.45)
    for k in range(36):
        a = k * PI / 18
        line(ctx, math.cos(a) * r * 0.92, math.sin(a) * r * 0.92, math.cos(a) * r, math.sin(a) * r, 2, '#8a6d3b')
    if sx > 0.45:
        text(ctx, label, 0, 4, int(r * 0.62), '#5c4a1e')
    ctx.restore()


def _silhouette(ctx, x, y, s, tag=None, a=1.0):
    """A faceless dark figure (used for Kelvin Martin: never a face, never a likeness)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    fill_ellipse(ctx, 0, -150, 34, 40, '#0b0b12', a)
    fill_rrect(ctx, -48, -112, 96, 130, 30, '#0b0b12', a)
    rect(ctx, -40, 10, 30, 110, '#0b0b12', a); rect(ctx, 10, 10, 30, 110, '#0b0b12', a)
    fill_rrect(ctx, -36, -196, 72, 26, 8, '#0b0b12', a)            # 80s cap
    ctx.restore()
    if tag:
        fill_rrect(ctx, x - 110, y + 125 * s, 220, 40, 10, '#e63946', a)
        text(ctx, tag, x, y + 125 * s + 21, 22, '#ffffff', a=a)


def auto_social(groups, mood=None):      # solo-safe: a lone speaker talks straight to the viewer
    mood = mood or {}
    lis, adr = {}, {}
    for G in groups:
        for i in G['lines']:
            s = LINES[i]['who']
            others = [c for c in G['cast'] if c != s]
            adr[i] = others[0] if others else None
            m = mood.get(i, G.get('ex', 'serious'))
            lis[i] = {c: m for c in others}
    return lis, adr




def _vbg(ctx, stops):
    _vclip(ctx); vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, stops)


def _pill(ctx, s, c='#9d0208', y=None, size=24, bg='#ffffff', w=None):
    y = VBY1 - 38 if y is None else y
    w = w or min(VBX1 - VBX0 - 40, 40 + len(s) * size * 0.56)
    fill_rrect(ctx, 540 - w / 2, y - 25, w, 50, 14, bg)
    text(ctx, s, 540, y + 1, size, c)


def vb_myth(icon, label, stops=('#1b4332', '#2d6a4f', '#081c15'), ray='#b7e4c7'):
    """The myth card: icon in the middle, a red X stamps over it."""
    def f(ctx, t):
        _vbg(ctx, [(0, stops[0]), (0.55, stops[1]), (1, stops[2])])
        _rays(ctx, 540, VBY0 + 230, 20, 520, ray, 0.1, t)
        icon(ctx, 540, VBY0 + 235, t)
        if (t * 1.2) % 2 > 0.6:
            line(ctx, 400, VBY0 + 100, 680, VBY0 + 370, 22, '#e63946', 0.9)
            line(ctx, 680, VBY0 + 100, 400, VBY0 + 370, 22, '#e63946', 0.9)
        _pill(ctx, 'MYTH: ' + label, '#e63946', size=26)
        ctx.restore()
    return f


def vb_busted(icon, caption):
    def f(ctx, t):
        _vbg(ctx, [(0, '#ffd166'), (1, '#f77f00')])
        _rays(ctx, 540, VBY0 + 210, 22, 600, '#ffffff', 0.18, t)
        icon(ctx, 540, VBY0 + 215, t)
        sc = 1.0 + 0.25 * max(0.0, 1 - (t % 3) * 3)
        ctx.save(); ctx.translate(540, VBY0 + 220); ctx.rotate(-0.18); ctx.scale(sc, sc)
        ctx.set_line_width(12); col(ctx, '#d00000', 0.9); rrect(ctx, -250, -70, 500, 140, 18); ctx.stroke()
        text(ctx, 'MYTH BUSTED', 0, 4, 66, '#d00000')
        ctx.restore()
        for k in range(14):
            q = (t * 0.5 + k / 14) % 1.0
            rect(ctx, VBX0 + (k * 53) % (VBX1 - VBX0), VBY0 + q * (VBY1 - VBY0), 12, 6,
                 ['#e63946', '#06d6a0', '#118ab2', '#ffffff'][k % 4])
        _pill(ctx, caption, '#9d0208', size=21)
        ctx.restore()
    return f


def vb_card(draw, stops, title=None, tc='#ffffff', caption=None, cc='#370617'):
    """Generic board: gradient + custom drawing + optional title/caption."""
    def f(ctx, t):
        _vbg(ctx, [(i / (len(stops) - 1), s) for i, s in enumerate(stops)])
        draw(ctx, t)
        if title:
            _vtitle(ctx, title, c=tc)
        if caption:
            _pill(ctx, caption, cc, size=22)
        ctx.restore()
    return f


def sparkles(ctx, t, n=8, cx=540, cy=None, rx=220, ry=140, c='#ffffff'):
    cy = VBY0 + 200 if cy is None else cy
    for k in range(n):
        q = (t * 0.7 + k / n) % 1.0
        star(ctx, cx + rx * math.sin(k * 2.3), cy + ry * math.cos(k * 1.7), 12 * (1 - q), 5 * (1 - q), 4, t, c)


def living_room(ctx, t, wall=('#d4a373', '#a47148'), extra=None, label=None):
    """1970s family living room: wood panelling, window, couch, lamp; extra(ctx, t) draws on the wall/table."""
    vgrad(ctx, 0, 0, W, 1300, [(0, wall[0]), (1, wall[1])])
    for c in range(0, W, 60):
        line(ctx, c, 0, c, 1300, 3, '#5c3d2e', 0.25)
    rect(ctx, 0, 1300, W, H - 1300, '#7f5539')
    for r in range(1300, H, 50):
        line(ctx, 0, r, W, r, 2, '#5c3d2e', 0.35)
    fill_rrect(ctx, 90, 520, 300, 360, 8, '#caf0f8'); ctx.set_line_width(12); col(ctx, '#fefae0'); rrect(ctx, 90, 520, 300, 360, 8); ctx.stroke()
    line(ctx, 240, 520, 240, 880, 8, '#fefae0'); line(ctx, 90, 700, 390, 700, 8, '#fefae0')
    fill_rrect(ctx, 60, 500, 120, 400, 20, '#e76f51', 0.9); fill_rrect(ctx, 300, 500, 120, 400, 20, '#e76f51', 0.9)  # curtains
    fill_rrect(ctx, 60, 1110, 420, 190, 40, '#606c38'); fill_rrect(ctx, 40, 1060, 460, 90, 40, '#283618')            # couch
    rect(ctx, 900, 900, 10, 400, '#3d2b1f'); poly(ctx, [(850, 900), (960, 900), (930, 800), (880, 800)], '#ffd166')
    radial_glow(ctx, 905, 870, 170, '#ffd166', 0.25)
    if extra:
        extra(ctx, t)
    if label:
        text(ctx, label, 760, 620, 30, '#fefae0', outline='#3d2b1f', ow=5)


BG.update(living_room=living_room)

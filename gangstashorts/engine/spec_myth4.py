# HIP-HOP MYTHS #4 - "Tupac is a made-up rap name" (SKIT_DIR=myth4)
# First-person solo. Facts: born June 16, 1971 in New York (East Harlem) as Lesane Parish Crooks; renamed as a baby by
# his mother Afeni Shakur after Tupac Amaru II, an Indigenous leader of the 1780-81 uprising against Spanish rule in
# Peru, executed in Cusco in 1781. Commonly translated: Tupac Amaru = "shining serpent"; Shakur = "thankful to God".
# Tupac Amaru II is shown only as a faceless silhouette.
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_nyc_common.py')).read())
exec(open(os.path.join(_HERE, 'spec_cream_common.py')).read())     # studio set
exec(open(os.path.join(_HERE, 'spec_myth_common.py')).read())


def harlem_block(ctx, t):
    SS.block_row(ctx, t, sky_kind='day', signs=('EAST HARLEM', '1971'), seed=51,
                 stores=[('BODEGA', '#ffd23f', '#9b2226'), ('RECORDS', '#1d3557', '#ffd166'),
                         ('BARBER', '#fefae0', '#b5121b'), ('BOOKS', '#fefae0', '#2d6a4f')])


def _cert(ctx, x, y, s, t, a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(-0.05)
    fill_rrect(ctx, -170, -120, 340, 240, 8, '#fefae0', a); ctx.set_line_width(6); col(ctx, '#bc6c25', a); rrect(ctx, -160, -110, 320, 220, 6); ctx.stroke()
    text(ctx, 'CERTIFICATE OF BIRTH', 0, -78, 22, '#6f4518', a=a)
    text(ctx, 'LESANE', 0, -24, 40, '#1b1b1b', a=a); text(ctx, 'PARISH CROOKS', 0, 22, 34, '#1b1b1b', a=a)
    text(ctx, 'NEW YORK  •  1971', 0, 72, 20, '#6f4518', a=a)
    fill_ellipse(ctx, 120, 80, 26, 26, '#e63946', 0.8 * a)
    ctx.restore()


def pac_home(ctx, t):
    def extra(c, tt):
        _cert(c, 760, 760, 0.62, tt)                          # framed on the wall
        for k in range(3):
            fill_rrect(c, 560 + k * 110, 1190, 90, 110, 6, ['#e63946', '#2d6a4f', '#ffd166'][k])   # stacked books
    living_room(ctx, t, wall=('#e9c46a', '#bc6c25'), extra=extra)


def peru_andes(ctx, t):
    """The Andes at golden hour (setting for the history part)."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#ffb703'), (0.5, '#fb8500'), (1, '#9d0208')])
    radial_glow(ctx, 760, 520, 260, '#fff3b0', 0.5); fill_ellipse(ctx, 760, 520, 110, 110, '#ffe8a3')
    for k, (c, h, off) in enumerate((('#6a040f', 700, 0), ('#370617', 560, 160), ('#03071e', 420, 60))):
        pts = [(0, 1300)]
        for i in range(0, W + 120, 120):
            pts.append((i, 1300 - h + 160 * abs(math.sin((i + off) * 0.006 + k))))
        pts.append((W, 1300))
        poly(ctx, pts, c)
    rect(ctx, 0, 1300, W, H - 1300, '#582f0e')
    for k in range(6):
        line(ctx, 0, 1340 + k * 90, W, 1320 + k * 90, 3, '#3d2b1f', 0.4)
    text(ctx, 'PERU  •  1780', 540, 640, 36, '#fefae0', outline='#370617', ow=6)


BG.update(harlem_block=harlem_block, pac_home=pac_home, peru_andes=peru_andes)

LABELS = {0: ('HIP-HOP MYTHS #4', 'THE NAME "TUPAC"')}
SLANG = {1: ('PAC', '= short for Tupac', 'HIP-HOP'), 4: ('INDIGENOUS', '= native to the land', 'HISTORY'),
         5: ('UPRISING', '= a revolt against rulers', 'HISTORY')}


def _serpent(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    pts = [(-240 + i * 12, 50 * math.sin(i * 0.35 - t * 3)) for i in range(41)]
    for k in range(len(pts) - 1):
        w = 10 + 18 * math.sin(k / 40 * PI)
        line(ctx, pts[k][0], pts[k][1], pts[k + 1][0], pts[k + 1][1], w, '#ffd166' if k % 4 else '#f77f00')
    hx, hy = pts[-1]
    fill_ellipse(ctx, hx + 14, hy, 30, 22, '#ffd166'); fill_ellipse(ctx, hx + 22, hy - 8, 5, 5, '#1b1b1b')
    for k in range(10):
        q = (t * 0.8 + k / 10) % 1.0
        star(ctx, -240 + k * 50, -70 + 140 * ((k * 7) % 3) / 2, 10 * (1 - q), 4 * (1 - q), 4, t, '#ffffff')
    ctx.restore()


def _vb_peru(ctx, t):
    radial_glow(ctx, 540, VBY0 + 140, 200, '#fff3b0', 0.5); fill_ellipse(ctx, 540, VBY0 + 140, 70, 70, '#ffe8a3')
    pts = [(VBX0, VBY1)]
    for i in range(VBX0, VBX1 + 60, 60):
        pts.append((i, VBY1 - 140 - 90 * abs(math.sin(i * 0.008))))
    pts.append((VBX1, VBY1)); poly(ctx, pts, '#370617')
    _silhouette(ctx, 540, VBY1 - 130, 1.0)
    wave = 10 * math.sin(t * 3)
    line(ctx, 590, VBY1 - 330, 590, VBY1 - 120, 6, '#1b1b1b')                     # banner pole
    poly(ctx, [(590, VBY1 - 330), (700, VBY1 - 315 + wave), (590, VBY1 - 270)], '#e63946')
    _pill(ctx, 'TUPAC AMARU II  •  1738-1781', '#370617', size=22)


def _vb_meaning(ctx, t):
    _serpent(ctx, 540, VBY0 + 170, 1.0, t)
    for k, (a, b) in enumerate((('TUPAC AMARU', '= "SHINING SERPENT"'), ('SHAKUR', '= "THANKFUL TO GOD"'))):
        y = VBY0 + 290 + k * 70
        fill_rrect(ctx, 170, y - 28, 740, 56, 16, '#ffffff', 0.92)
        text(ctx, a, 360, y + 1, 28, '#9d0208'); text(ctx, b, 680, y + 1, 26, '#1b1b1b')


def _name_tag(ctx, x, y, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(-0.06)
    fill_rrect(ctx, -200, -100, 400, 200, 24, '#e63946'); fill_rrect(ctx, -180, -40, 360, 120, 12, '#ffffff')
    text(ctx, 'HELLO, MY NAME IS', 0, -68, 24, '#ffffff'); text(ctx, 'TUPAC', 0, 22, 70, '#1b1b1b')
    text(ctx, 'MADE UP?', 0, 140, 34, '#ffd166', outline='#1b1b1b', ow=5)
    ctx.restore()


VISION = {
    0: (vb_myth(_name_tag, '"A MADE-UP RAP NAME"'), 'THE MYTH'),
    2: (vb_card(lambda ctx, t: (sparkles(ctx, t), _cert(ctx, 540, VBY0 + 230, 1.05, t)),
                ['#caf0f8', '#90e0ef', '#0077b6'], caption='HIS BIRTH NAME', cc='#023e8a'), 'BIRTH NAME'),
    4: (vb_card(_vb_peru, ['#ffb703', '#fb8500', '#9d0208'], title='PERU, 1780', tc='#fefae0'), 'THE NAMESAKE'),
    6: (vb_card(_vb_meaning, ['#1b4332', '#2d6a4f', '#081c15'], title='WHAT THE NAME MEANS', tc='#ffd166'), 'THE MEANING'),
    9: (vb_busted(lambda ctx, x, y, t: _serpent(ctx, x, y, 0.8, t), 'NAMED AFTER A FIGHTER FROM PERU'), 'THE TRUTH'),
}
VSPAN = {}
OPEN_LOOP = {3: ('A REVOLUTIONARY?', 640), 7: ("HERE'S WHY...", 640)}

GROUPS = [
    dict(lines=[0, 1], **stage(['TUPAC']), bg='harlem_block', hand=('point',), ex='smirk', title='HIP-HOP MYTHS #4'),
    dict(lines=[2, 3], **stage(['TUPAC']), bg='pac_home', hand=(), ex='serious', title='NEW YORK, 1971'),
    dict(lines=[4, 5], **stage(['TUPAC']), bg='peru_andes', hand=(), ex='serious', title='THE REAL TUPAC'),
    dict(lines=[6, 7], **stage(['TUPAC']), bg='studio', hand=(), ex='serious', title='THE MEANING'),
    dict(lines=[8, 9], **stage(['TUPAC']), bg='rooftop', hand=('point',), ex='smirk', title='THE TRUTH'),
]
LISTEN, ADDR = auto_social(GROUPS, {0: 'smirk', 1: 'happy', 5: 'sad', 6: 'happy', 8: 'cheer', 9: 'smirk'})
HOOK = dict(bg='harlem_block', people=[('TUPAC', 540, 1670, 430, 'l', 'serious')],
            vision=None, vx=540, promise=('THE NAME "TUPAC"', "IT'S NOT A RAP NAME"), rewind='LET ME TELL YOU...',
            title='WHO WAS THE FIRST TUPAC?')
OUTRO = dict(cta='MYTH #5', cta_sub='comment the next myth!', banner='MYTH #5 NEXT...', title='MYTH BUSTED')

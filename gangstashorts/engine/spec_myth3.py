# HIP-HOP MYTHS #3 - "Ice Cube is called that because he's ice cold" (SKIT_DIR=myth3)
# First-person solo. Facts (his own retelling in interviews): O'Shea Jackson (South Central LA); as a teen he was
# trying to talk to his older brother's girlfriends; the brother threatened to "slam you in the freezer and take you
# out when you're an ice cube"; the name stuck. N.W.A (late 1980s), solo career, Friday (1995).
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_nyc_common.py')).read())
exec(open(os.path.join(_HERE, 'spec_cream_common.py')).read())     # studio set
exec(open(os.path.join(_HERE, 'spec_myth_common.py')).read())
use_iconic('CUBE')


def la_block(ctx, t):
    """South Central Los Angeles: sunny block."""
    SS.block_row(ctx, t, sky_kind='day', signs=('SOUTH CENTRAL', 'CRENSHAW BLVD'), seed=41,
                 stores=[('BURGERS', '#ffd23f', '#9b2226'), ('SWAP MEET', '#fefae0', '#1d3557'),
                         ('BARBER', '#fefae0', '#b5121b'), ('DONUTS', '#ffafcc', '#6a040f')])


def la_dusk(ctx, t):
    SS.block_row(ctx, t, sky_kind='dusk', signs=('LOS ANGELES', '1980s'), seed=43,
                 stores=[('LIQUOR', '#fefae0', '#1d3557'), ('ARCADE', '#3a0ca3', '#f72585'),
                         ('RECORDS', '#1d3557', '#ffd166'), ('TACOS', '#ffd23f', '#9b2226')])


def _fridge(ctx, x, y, s, t, open_=0.0):
    """Old two-door fridge; freezer on top. open_ 0..1 swings the freezer door."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    fill_rrect(ctx, -110, -330, 220, 330, 18, '#e9edc9'); fill_rrect(ctx, -104, -324, 208, 318, 14, '#fefae0')
    line(ctx, -104, -210, 104, -210, 4, '#adb5bd')
    rect(ctx, 80, -300, 8, 60, '#adb5bd'); rect(ctx, 80, -180, 8, 90, '#adb5bd')      # handles
    if open_ > 0:
        fill_rrect(ctx, -100, -320, 200, 106, 8, '#caf0f8')            # icy inside
        for k in range(5):
            fill_rrect(ctx, -80 + k * 34, -290 + (k % 2) * 30, 26, 26, 5, '#ffffff', 0.9)
        radial_glow(ctx, 0, -265, 120, '#90e0ef', 0.4 * open_)
        poly(ctx, [(-104, -324), (-104 + 208 * (1 - open_), -324 - 40 * open_),
                   (-104 + 208 * (1 - open_), -210 + 40 * open_), (-104, -210)], '#e9edc9')
    ctx.restore()


def kitchen(ctx, t):
    """1980s family kitchen with the freezer."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#fefae0'), (1, '#e9c46a')])
    for r in range(0, 1300, 90):                                    # wallpaper stripes
        rect(ctx, 0, r, W, 8, '#f4a261', 0.35)
    rect(ctx, 0, 1300, W, H - 1300, '#bc6c25')
    for c in range(0, W + 120, 120):                                # checker floor
        for r in range(1300, H, 120):
            if ((c // 120) + (r // 120)) % 2:
                rect(ctx, c, r, 120, 120, '#dda15e')
    rect(ctx, 0, 1080, 560, 220, '#8d6e63'); rect(ctx, 0, 1060, 580, 30, '#d7ccc8')   # counter
    fill_rrect(ctx, 140, 640, 300, 220, 12, '#90e0ef'); ctx.set_line_width(10); col(ctx, '#ffffff'); rrect(ctx, 140, 640, 300, 220, 12); ctx.stroke()
    line(ctx, 290, 640, 290, 860, 8, '#ffffff')
    _fridge(ctx, 860, 1300, 1.45, t, open_=0.6 + 0.4 * math.sin(t * 0.8) if (t % 6) > 3 else 0.0)
    text(ctx, '1980s', 860, 760, 30, '#9b2226')


BG.update(la_block=la_block, la_dusk=la_dusk, kitchen=kitchen)

LABELS = {0: ('HIP-HOP MYTHS #3', 'THE NAME "ICE CUBE"')}
SLANG = {2: ('SMOOTH', '= charming with the ladies', 'LOS ANGELES'), 6: ('FELL OUT', '= laughed hard', 'LOS ANGELES'),
         7: ('WENT SOLO', '= left the group to rap alone', 'HIP-HOP')}


def _icecube(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(0.12 * math.sin(t * 1.5))
    radial_glow(ctx, 0, 0, 200, '#caf0f8', 0.45)
    poly(ctx, [(-90, -60), (20, -110), (110, -50), (0, 0)], '#e0fbfc', 0.95)          # top
    poly(ctx, [(-90, -60), (0, 0), (0, 130), (-90, 70)], '#90e0ef', 0.95)              # left
    poly(ctx, [(0, 0), (110, -50), (110, 80), (0, 130)], '#48cae4', 0.95)               # right
    line(ctx, -60, -40, -20, -60, 6, '#ffffff', 0.8); line(ctx, 30, 20, 30, 90, 5, '#ffffff', 0.5)
    ctx.restore()


def _snow(ctx, t, n=16):
    for k in range(n):
        q = (t * 0.3 + k / n) % 1.0
        star(ctx, VBX0 + 30 + (k * 61) % (VBX1 - VBX0 - 60), VBY0 + q * (VBY1 - VBY0), 9, 3, 6, t, '#ffffff', 0.8)


def _vb_threat(ctx, t):
    _fridge(ctx, 380, VBY1 - 30, 1.15, t, open_=0.5 + 0.5 * math.sin(t * 1.2))
    sh = 4 * math.sin(t * 20) if (t % 2) < 0.4 else 0
    fill_rrect(ctx, 560 + sh, VBY0 + 120, 330, 170, 36, '#ffffff')
    poly(ctx, [(600, VBY0 + 288), (650, VBY0 + 288), (540, VBY0 + 340)], '#ffffff')
    text(ctx, '"IN THE', 725 + sh, VBY0 + 170, 38, '#023e8a')
    text(ctx, 'FREEZER!"', 725 + sh, VBY0 + 230, 50, '#d00000')
    _snow(ctx, t, 10)


def _vb_career(ctx, t):
    cassette(ctx, 330, VBY0 + 230, 1.0, '1988', c='#ffbe0b', t=t)
    ctx.save(); ctx.translate(760, VBY0 + 220); ctx.rotate(-0.1)         # film clapperboard
    fill_rrect(ctx, -130, -40, 260, 170, 10, '#1b1b1b')
    for k in range(6):
        poly(ctx, [(-130 + k * 44, -80), (-104 + k * 44, -80), (-86 + k * 44, -40), (-112 + k * 44, -40)], '#ffffff' if k % 2 else '#1b1b1b')
    rect(ctx, -130, -84, 260, 6, '#adb5bd')
    text(ctx, 'FRIDAY', 0, 20, 44, '#ffffff'); text(ctx, '1995', 0, 80, 32, '#ffd166')
    ctx.restore()
    for k, (s, x) in enumerate((('N.W.A', 330), ('MOVIES', 760))):
        fill_rrect(ctx, x - 100, VBY1 - 110, 200, 46, 14, '#ffffff'); text(ctx, s, x, VBY1 - 86, 28, '#1b1b1b')


VISION = {
    0: (vb_myth(lambda ctx, x, y, t: (_icecube(ctx, x, y, 1.0, t)), '"HE\'S ICE COLD"',
                stops=('#023e8a', '#0077b6', '#03045e'), ray='#caf0f8'), 'THE MYTH'),
    3: (vb_card(lambda ctx, t: (sparkles(ctx, t, c='#ffd6e0'),
                                text(ctx, 'BIG BRO\'S', 540, VBY0 + 190, 62, '#ffffff', outline='#9d0208', ow=8),
                                text(ctx, 'GIRLFRIENDS', 540, VBY0 + 270, 62, '#ff4d6d', outline='#1b1b1b', ow=8)),
                ['#ffafcc', '#ff4d6d', '#9d0208'], caption='BIG MISTAKE', cc='#9d0208'), 'THE MISTAKE'),
    5: (vb_card(_vb_threat, ['#caf0f8', '#48cae4', '#023e8a'], title='THE THREAT', tc='#ffffff'), 'THE THREAT'),
    7: (vb_card(_vb_career, ['#370617', '#6a040f', '#d00000'], title='SAME NAME. HUGE CAREER.', tc='#ffd166'), 'THE CAREER'),
    9: (vb_busted(lambda ctx, x, y, t: _icecube(ctx, x, y, 0.75, t), 'A THREAT FROM HIS BIG BROTHER'), 'THE TRUTH'),
}
VSPAN = {}
OPEN_LOOP = {4: ('WHAT DID HE SAY?', 640), 7: ("THEN IT BLEW UP...", 640)}

GROUPS = [
    dict(lines=[0, 1], **stage(['CUBE']), bg='la_block', hand=('point',), ex='smirk', title='HIP-HOP MYTHS #3'),
    dict(lines=[2, 3], **stage(['CUBE']), bg='la_dusk', hand=(), ex='smirk', title='LOS ANGELES, 1980s'),
    dict(lines=[4, 5], **stage(['CUBE']), bg='kitchen', hand=(), ex='serious', title='THE FREEZER'),
    dict(lines=[6, 7], **stage(['CUBE']), bg='studio', hand=('point',), ex='cheer', title='THE NAME STUCK'),
    dict(lines=[8, 9], **stage(['CUBE']), bg='rooftop', hand=('point',), ex='smirk', title='THE TRUTH'),
]
LISTEN, ADDR = auto_social(GROUPS, {0: 'smirk', 1: 'happy', 2: 'smirk', 5: 'angry', 6: 'cheer', 8: 'smirk', 9: 'smirk'})
HOOK = dict(bg='kitchen', people=[('CUBE', 540, 1670, 430, 'l', 'serious')],
            vision=None, vx=540, promise=('THE NAME "ICE CUBE"', "IT'S NOT ABOUT BEING COLD"), rewind='LET ME TELL YOU...',
            title='WHO SAID "FREEZER"?')
OUTRO = dict(cta='MYTH #4', cta_sub='comment the next myth!', banner='MYTH #4 NEXT...', title='MYTH BUSTED')

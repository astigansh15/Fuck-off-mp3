# HIP-HOP MYTHS #5 - "Wu-Tang is a real kung fu gang" (SKIT_DIR=myth5)
# First-person solo (RZA). Facts: Robert Diggs; Staten Island nicknamed "Shaolin" by the group; the name comes from the
# 1983 Hong Kong film "Shaolin and Wu Tang"; the Wu Tang sword style in the film; backronym "Witty Unpredictable Talent
# And Natural Game"; nine original members from Staten Island and Brooklyn. No film artwork or real logos are drawn.
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_nyc_common.py')).read())
exec(open(os.path.join(_HERE, 'spec_cream_common.py')).read())     # studio set
exec(open(os.path.join(_HERE, 'spec_myth_common.py')).read())
use_iconic('RZA')


def si_block(ctx, t):
    SS.block_row(ctx, t, sky_kind='day', signs=('STATEN ISLAND', 'PARK HILL AVE'), seed=61,
                 stores=[('PIZZA', '#ffd23f', '#9b2226'), ('KARATE', '#fefae0', '#1d3557'),
                         ('BODEGA', '#ffd23f', '#9b2226'), ('RECORDS', '#1d3557', '#ffd166')])


def times_sq(ctx, t):
    """42nd Street at night, 1980s: cinema row."""
    SS.block_row(ctx, t, night=True, signs=('42ND STREET', '1980s'), seed=63,
                 stores=[('KUNG FU', '#ffd23f', '#9b2226'), ('CINEMA', '#f72585', '#ffffff'),
                         ('DOUBLE FEATURE', '#3a0ca3', '#ffd166'), ('ARCADE', '#06d6a0', '#03045e')])


BG.update(si_block=si_block, times_sq=times_sq)

LABELS = {0: ('HIP-HOP MYTHS #5', 'THE NAME "WU-TANG"')}
SLANG = {1: ('SHAOLIN', '= their nickname for Staten Island', 'WU-TANG'), 2: ('GRIMY', '= dirty, run-down', 'NEW YORK'),
         7: ('MCs', '= rappers', 'HIP-HOP')}


def _temple(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    poly(ctx, [(-200, -40), (0, -150), (200, -40)], '#9d0208'); poly(ctx, [(-150, -110), (0, -190), (150, -110)], '#6a040f')
    rect(ctx, -160, -40, 320, 170, '#ffd166')
    for k in range(5):
        rect(ctx, -140 + k * 68, -40, 18, 170, '#9d0208')
    fill_rrect(ctx, -40, 40, 80, 90, 8, '#370617')
    text(ctx, 'SECRET SCHOOL?', 0, 180, 30, '#ffffff', outline='#1b1b1b', ow=5)
    ctx.restore()


def _sword(ctx, x, y, s, ang, t):
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang); ctx.scale(s, s)
    poly(ctx, [(-8, -230), (8, -230), (8, 40), (0, 60), (-8, 40)], '#dee2e6')
    line(ctx, 0, -225, 0, 40, 3, '#ffffff', 0.8)
    rect(ctx, -46, 40, 92, 14, '#ffd166'); rect(ctx, -9, 54, 18, 90, '#6f4518')
    fill_ellipse(ctx, 0, 150, 14, 14, '#ffd166')
    ctx.restore()


def _vb_theater(ctx, t):
    fill_rrect(ctx, 200, VBY0 + 110, 680, 170, 12, '#1b1b1b')
    for k in range(22):                                        # chasing marquee bulbs
        on = (k + int(t * 8)) % 3 == 0
        fill_ellipse(ctx, 215 + k * 31, VBY0 + 118, 7, 7, '#ffd166' if on else '#6c757d')
        fill_ellipse(ctx, 215 + k * 31, VBY0 + 272, 7, 7, '#ffd166' if not on else '#6c757d')
    text(ctx, 'KUNG FU', 540, VBY0 + 170, 56, '#ffd166')
    text(ctx, 'DOUBLE FEATURE', 540, VBY0 + 235, 40, '#ffffff')
    for k in range(3):
        fill_rrect(ctx, 260 + k * 200, VBY0 + 310, 160, 90, 8, ['#e63946', '#ffd166', '#06d6a0'][k], 0.85)
        text(ctx, ['50¢', '2 FILMS', 'ALL DAY'][k], 340 + k * 200, VBY0 + 356, 28, '#1b1b1b')


def _vb_movie(ctx, t):
    poster(ctx, 540, VBY0 + 240, 300, 'SHAOLIN & WU TANG', '1983', t=t, c='#ffd166')
    _rays(ctx, 540, VBY0 + 240, 16, 480, '#ffffff', 0.06, t)
    for k in range(10):
        q = (t * 0.5 + k / 10) % 1.0
        rect(ctx, VBX0 + 20, VBY0 + q * (VBY1 - VBY0), 26, 18, '#1b1b1b', 0.7)
        rect(ctx, VBX1 - 46, VBY0 + q * (VBY1 - VBY0), 26, 18, '#1b1b1b', 0.7)


def _vb_swords(ctx, t):
    sw = 0.08 * math.sin(t * 2)
    _sword(ctx, 470, VBY0 + 260, 1.0, -0.6 + sw, t); _sword(ctx, 610, VBY0 + 260, 1.0, 0.6 - sw, t)
    if (t % 2) < 0.3:
        radial_glow(ctx, 540, VBY0 + 150, 120, '#ffffff', 0.8)
    _pill(ctx, 'WORDS = THE SWORD', '#370617', size=26)


def _vb_acronym(ctx, t):
    words = [('W', 'ITTY'), ('U', 'NPREDICTABLE'), ('T', 'ALENT'), ('A', 'ND'), ('N', 'ATURAL'), ('G', 'AME')]
    shown = min(6, int(t * 1.6) + 1)
    for k, (a, b) in enumerate(words[:shown]):
        y = VBY0 + 125 + k * 52
        text(ctx, a, 330, y, 46, '#ffd166', outline='#1b1b1b', ow=5)
        text(ctx, b, 352, y, 34, '#ffffff', align='left')


VISION = {
    0: (vb_myth(lambda ctx, x, y, t: _temple(ctx, x, y - 20, 1.0, t), '"A REAL KUNG FU GANG"', stops=('#370617', '#6a040f', '#03071e'), ray='#ffd166'), 'THE MYTH'),
    2: (vb_card(_vb_theater, ['#10002b', '#3c096c', '#7b2cbf'], caption="NYC'S OLD KUNG FU THEATERS", cc='#3c096c'), 'THE MOVIES'),
    3: (vb_card(_vb_movie, ['#03071e', '#370617', '#9d0208']), 'THE FILM'),
    4: (vb_card(_vb_swords, ['#ffd166', '#f77f00', '#9d0208'], title='THE SWORD STYLE', tc='#ffffff'), 'THE STYLE'),
    6: (vb_card(_vb_acronym, ['#1b1b1b', '#3d2b1f', '#1b1b1b']), 'THE SAYING'),
    8: (vb_busted(lambda ctx, x, y, t: (_sword(ctx, x - 60, y + 40, 0.7, -0.6, t), _sword(ctx, x + 60, y + 40, 0.7, 0.6, t)),
                  'NAMED AFTER A 1983 KUNG FU MOVIE'), 'THE TRUTH'),
}
VSPAN = {}
OPEN_LOOP = {2: ('ONE MOVIE...', 640), 5: ('AND THEN...', 640)}

GROUPS = [
    dict(lines=[0, 1], **stage(['RZA']), bg='si_block', hand=('point',), ex='smirk', title='HIP-HOP MYTHS #5'),
    dict(lines=[2, 3], **stage(['RZA']), bg='times_sq', hand=(), ex='happy', title='42ND STREET, 1980s'),
    dict(lines=[4, 5], **stage(['RZA']), bg='studio', hand=('point',), ex='serious', title='THE SWORD'),
    dict(lines=[6, 7], **stage(['RZA']), bg='marcy', hand=('point',), ex='cheer', title='THE CLAN'),
    dict(lines=[8], **stage(['RZA']), bg='rooftop', hand=('point',), ex='smirk', title='THE TRUTH'),
]
LISTEN, ADDR = auto_social(GROUPS, {0: 'smirk', 1: 'happy', 2: 'happy', 6: 'cheer', 8: 'smirk'})
HOOK = dict(bg='times_sq', people=[('RZA', 540, 1670, 430, 'l', 'serious')],
            vision=None, vx=540, promise=('THE NAME "WU-TANG"', "IT'S NOT A KUNG FU SCHOOL"), rewind='LET ME TELL YOU...',
            title='WHERE DID "WU-TANG" COME FROM?')
OUTRO = dict(cta='MYTH #6', cta_sub='comment the next myth!', banner='MYTH #6 NEXT...', title='MYTH BUSTED')

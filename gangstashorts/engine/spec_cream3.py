# C.R.E.A.M. - Rae's story PART 3 "The Clique"  (SKIT_DIR=rae-cream3)
_D = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_D, 'spec_cream1.py')).read())
exec(open(os.path.join(_D, 'spec_cream_common.py')).read())
from scenes_wu import RZA, O_RZA
CAST['RZA'] = (RZA, O_RZA); ORDER.append('RZA')
CAST['METH'] = (METH, O_METH)
YEAR_APT = '1993'


def _vb_crew(ctx, t):         # a whole crew of MCs: nine silhouettes
    _night(ctx, t)
    for k in range(9):
        x = 230 + k * 78
        draw_person(ctx, HUS, O_HUS, x, 965, 210 + 20 * (k % 2), 'front', t, 'stand', 'serious', phase=k * 0.3)
    rect(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, '#000', 0.45)
    text(ctx, '9', 540, 760, 160, '#ffcc00')


def _vb_twoends(ctx, t):      # "two endings": a cell door
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#495057'), (1, '#212529')])
    for k in range(9):
        rect(ctx, VBX0 + 40 + k * 82, VBY0, 14, VBY1 - VBY0, '#adb5bd')
    rect(ctx, VBX0, 700, VBX1 - VBX0, 14, '#adb5bd')
    text(ctx, 'OR WORSE', 540, 900, 44, '#ffd166')


def _vb_nine(ctx, t):         # nine MCs, one clique: the W
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#111111'), (1, '#2b2b2b')])
    ctx.move_to(330, 640); ctx.line_to(420, 900); ctx.line_to(540, 720); ctx.line_to(660, 900); ctx.line_to(750, 640)
    ctx.set_line_width(46); col(ctx, '#ffcc00'); ctx.stroke()
    text(ctx, 'NINE MCs · ONE CLIQUE', 540, 950, 30, '#ffffff')


def kitchen_radio(ctx, t, tg):
    pass


LAY['teens'] = [(330, 1650, 430), (750, 1650, 440)]
LAY['cipher'] = [(190, 1645, 380), (410, 1660, 390), (660, 1660, 400), (890, 1645, 390)]
LAY['solo'] = [(620, 1670, 470)]
LAY['home3'] = [(330, 1650, 440), (600, 1650, 460), (870, 1650, 430)]
LABELS = {0: ('PARK HILL, 1991', 'TWO YEARS LATER'), 8: ('NEW YORK, 1993', 'THE STUDIO')}
SLANG = {1: ('THE ABBOT', "= RZA's nickname"), 2: ('PEACE, GODS', '= the Wu greeting'), 4: ('SLANG', '= street words'),
         6: ('SHAOLIN', '= Staten Island'), 11: ('C.R.E.A.M.', '= Cash Rules Everything Around Me')}
VISION = {0: (_vb_crew, 'THE CREW'), 1: (_vb_twoends, 'THE STREETS'), 5: (_vb_nine, 'WU-TANG')}
OPEN_LOOP = {3: ('CAN COREY RHYME?', 640), 7: ('WILL IT WORK?', 640)}
LISTEN = {0: {'TGHOST': 'serious'}, 1: {'TRAE': 'worried'}, 2: {'TRAE': 'serious', 'TGHOST': 'serious', 'METH': 'smirk'},
          3: {'RZA': 'smirk', 'TGHOST': 'happy', 'METH': 'smirk'}, 4: {'RZA': 'smirk', 'TRAE': 'happy', 'TGHOST': 'happy'},
          5: {'TRAE': 'shock', 'TGHOST': 'shock', 'METH': 'cheer'}, 6: {'RZA': 'happy', 'TRAE': 'happy', 'METH': 'cheer'},
          7: {'TRAE': 'happy', 'TGHOST': 'happy', 'METH': 'happy'}, 8: {'TRAE': 'serious', 'METH': 'happy', 'TGHOST': 'happy'},
          9: {'RZA': 'happy', 'METH': 'happy', 'TGHOST': 'happy'}, 11: {'MOM': 'happy', 'METH': 'happy'},
          12: {'MOM': 'cheer', 'TRAE': 'cheer'}}
ADDR = {0: 'TGHOST', 1: 'TRAE', 2: 'TRAE', 3: 'RZA', 4: 'RZA', 5: 'TRAE', 6: 'RZA', 7: 'TRAE', 8: 'TRAE', 9: 'RZA',
        10: 'front', 11: 'MOM', 12: 'TRAE'}
GROUPS = [
    dict(lines=[0, 1], cast=['TRAE', 'TGHOST'], lay='teens', bg='ph_day', hand=(), ex='serious', title='THE CLIQUE'),
    dict(lines=[2, 3, 4, 5, 6, 7], cast=['TGHOST', 'TRAE', 'RZA', 'METH'], lay='cipher', bg='basement', hand=(),
         ex='serious', title="RZA'S BASEMENT"),
    dict(lines=[8, 9], cast=['TGHOST', 'TRAE', 'RZA', 'METH'], lay='cipher', bg='studio', hand=(), ex='happy',
         title='THE FIRST VERSE'),
    dict(lines=[10], cast=['MOM'], lay='solo', bg='ph_radio', hand=(), ex='happy', title='ON THE RADIO'),
    dict(lines=[11, 12], cast=['TRAE', 'MOM', 'METH'], lay='home3', bg='ph_apt', hand=(), ex='happy', title='C.R.E.A.M.'),
]
HOOK = dict(bg='studio', people=[('TRAE', 240, 1650, 430, 'r', 'serious'), ('RZA', 600, 1760, 640, 'l', None)],
            vision=None, vx=600, promise=('FROM THE BENCHES...', 'TO THE BOOTH'), rewind='2 YEARS EARLIER...',
            title='THE FIRST VERSE')
OUTRO = dict(cta='C.R.E.A.M.', cta_sub='if you watched all 3', banner='THE END', title='THE END')

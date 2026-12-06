# C.R.E.A.M. - Rae's story PART 2 "Wrong Route"  (SKIT_DIR=rae-cream2)
_D = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_D, 'spec_cream1.py')).read())
exec(open(os.path.join(_D, 'spec_cream_common.py')).read())


def _vb_run(ctx, t):          # the run across the hill at night
    _night(ctx, t)
    x = 230 + (t * 150) % 520
    draw_person(ctx, TRAE, O_TRAE, x, 965, 250, 'r', t, 'walk', 'worried', phase=0.2)
    fill_rrect(ctx, x + 30, 840, 50, 34, 4, '#8d6e63')
    text(ctx, 'THE OTHER SIDE ->', 640, 640, 34, '#ffd166')


def _vb_year(ctx, t):         # one run turned into a year: calendar pages flying, cash stacking
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#f1faee'), (1, '#dee2e6')])
    months = ['JAN', 'MAR', 'MAY', 'JUL', 'SEP', 'NOV']
    k = int(t * 2.5) % len(months)
    fill_rrect(ctx, 260, 620, 220, 260, 8, '#ffffff'); rect(ctx, 260, 620, 220, 60, RED)
    text(ctx, months[k], 370, 650, 34, '#ffffff'); text(ctx, '1987', 370, 780, 56, '#111')
    for j in range(min(6, 1 + int(t * 2) % 7)):
        fill_rrect(ctx, 600, 900 - j * 36, 200, 30, 4, '#2d6a4f')
    text(ctx, 'NO SLEEP', 700, 640, 40, '#6a040f')


def _vb_cuffs(ctx, t):        # Shawn getting locked up at the benches (no violence shown)
    _night(ctx, t)
    draw_car(ctx, 560, 930, 380, '#f1faee', facing=-1, t=t, kind='sedan', sirens=True)
    text(ctx, 'LOCKED UP', 540, 650, 50, '#ffffff')


def mom_ghost(ctx, t, tg):
    """Ghost bursts in through the apartment door once his line starts."""
    if tg >= LINES[9]['start'] - 0.3:
        p = smooth((tg - LINES[9]['start'] + 0.3) / 0.6)
        draw_person(ctx, TGHOST, O_TGHOST, 1080 - 200 * p, 1650, 430, 'l', t, 'walk' if p < 1 else 'stand', 'shock', phase=0.4)


LAY['trio'] = [(250, 1650, 420), (520, 1660, 430), (830, 1650, 450)]
LAY['solo'] = [(540, 1670, 470)]
LAY['home'] = [(330, 1650, 440), (620, 1650, 460), (880, 1650, 430)]
LABELS = {0: ('PARK HILL, 1986', 'TWO YEARS LATER')}
SLANG = {0: ('SON', '= my man'), 1: ('DOUBLES', '= two work shifts in a row'), 2: ('PAPER', '= money'),
         4: ('WORD IS BOND', "= I swear it's true"), 9: ('LOCKED UP', '= arrested'),
         10: ('WRONG ROUTE', '= the wrong path in life'), 12: ('CLIQUE', '= a crew, a team')}
VISION = {2: (_vb_run, 'THE RUN'), 5: (_vb_year, '12 MONTHS'), 9: (_vb_cuffs, 'THE BENCHES')}
OPEN_LOOP = {3: ('WILL HE TAKE IT?', 640), 8: ('WHAT WILL COREY DO?', 640)}
LISTEN = {0: {'TRAE': 'serious', 'BOSS': 'smirk'}, 1: {'TGHOST': 'worried', 'BOSS': 'smirk'},
          2: {'TRAE': 'serious', 'TGHOST': 'worried'}, 3: {'TRAE': 'serious', 'BOSS': 'angry'},
          4: {'TGHOST': 'sad', 'BOSS': 'smirk'}, 6: {'TRAE': 'shock'}, 7: {'MOM': 'sad'}, 8: {'TRAE': 'sad'},
          9: {'TRAE': 'shock', 'MOM': 'shock'}, 10: {'MOM': 'sad'}, 11: {'TRAE': 'sad'}}
ADDR = {0: 'TRAE', 1: 'TGHOST', 2: 'TRAE', 3: 'TRAE', 4: 'TGHOST', 5: 'front', 6: 'TRAE', 7: 'MOM', 8: 'TRAE',
        9: 'TRAE', 10: 'MOM', 11: 'TRAE', 12: 'front'}
GROUPS = [
    dict(lines=[0, 1, 2, 3, 4], cast=['TGHOST', 'TRAE', 'BOSS'], lay='trio', bg='ph_night', hand=(), ex='serious',
         title='THE BENCHES'),
    dict(lines=[5], cast=['TRAE'], lay='solo', bg='ph_night', hand=(), ex='sad', title='ONE RUN'),
    dict(lines=[6, 7, 8, 9, 10, 11], cast=['TRAE', 'MOM', 'TGHOST'], lay='home', bg='ph_apt', hand=(), ex='sad', custom=('TGHOST',),
         props=mom_ghost, title='POLICE AT THE DOOR'),
    dict(lines=[12], cast=['TRAE'], lay='solo', bg='fire_escape', hand=(), ex='serious', title='THE WAY OUT'),
]
HOOK = dict(bg='ph_apt', people=[('TRAE', 240, 1650, 430, 'r', 'shock'), ('MOM', 600, 1760, 640, 'l', None)],
            vision=None, vx=600, promise=('ONE RUN...', 'TURNED INTO A YEAR'), rewind='1 YEAR EARLIER...',
            title='POLICE?!')
OUTRO = dict(cta='WU-TANG', cta_sub='for PART 3', banner='TO BE CONTINUED...', title='PART 3 NEXT')

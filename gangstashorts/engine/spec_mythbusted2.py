# MYTH BUSTED #2 - "The first rap Grammy was on live TV" (SKIT_DIR=mythbusted2)
# New style: skit engine, fictional host narrator NARR talks to the viewer; real artists in their researched looks.
# Facts (Grammy.com, XXL): Feb 22 1989, first Best Rap Performance, presented off the telecast; DJ Jazzy Jeff & the
# Fresh Prince boycotted; LL Cool J and Salt-N-Pepa reportedly stayed away too; split into solo/group the next year.
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_compton_common.py')).read())
exec(open(os.path.join(_HERE, 'iconic.py')).read())
exec(open(os.path.join(_HERE, 'spec_myth_common.py')).read())          # vision-board helpers
exec(open(os.path.join(_HERE, 'grammy_helpers.py')).read())  # trophy, tv_set, big_x
use_iconic('FRESHPRINCE', 'JAZZYJEFF', 'LLCOOLJ', 'SALT', 'PEPA')
PALETTE = 'none'
NARR = Person('#8d5524', 'long', '#1b1110', female=True, heritage='black', build=0.95, earrings='hoop_gold')
O_NARR = O_(shirt='#f8f9fa', jacket='#7209b7', pants='#111111', shoes='#111111', tag='MYTH HOST', fit='baggy')
ANDING = Person('#a8744f', 'short', '#151010', glasses=True, heritage='east_asian', build=1.05)
O_ANDING = O_(shirt='#f8f9fa', pants='#3d405b', shoes='#c68b59', hat=('cap_text', '#d00000', 'NYC', '#ffffff', 'Anton'),
              tag='OG ANDING', chain='gold', fit='baggy', tex={'pants': 'denim'})
O_ANDING['graphic'] = 'subscribe'
O_ANDING['footwear'] = 'boots_leather'
for _n, _pc in (('NARR', (NARR, O_NARR)), ('ANDING', (ANDING, O_ANDING))):
    CAST[_n] = _pc
    if _n not in ORDER:
        ORDER.append(_n)
NICK.update(NARR='Host', ANDING='OG', FRESHPRINCE='Prince', JAZZYJEFF='Jeff', SALT='Salt', PEPA='Pepa')
LAY['host'] = [(540, 1660, 460)]
LAY['host2'] = [(300, 1660, 440), (720, 1650, 430)]
LAY['host3'] = [(250, 1660, 420), (560, 1650, 410), (830, 1640, 400)]
LAY['host4'] = [(210, 1660, 400), (450, 1650, 390), (670, 1650, 380), (880, 1640, 380)]


PRESENTER = Person('#c68642', 'short', '#2b1d14', heritage='white', build=1.05)
O_PRESENTER = O_(shirt='#ffffff', jacket='#111111', pants='#111111', shoes='#111111', tie='#111111', tag='PRESENTER', collar=True)
STAGEHAND = Person('#e0ac69', 'curly', '#3d2314', heritage='white', build=1.0)
O_STAGEHAND = O_(shirt='#343a40', pants='#212529', shoes='#111111', hat=('cap', '#111111'), tag='STAGEHAND')
for _n, _pc in (('PRESENTER', (PRESENTER, O_PRESENTER)), ('STAGEHAND', (STAGEHAND, O_STAGEHAND))):
    CAST[_n] = _pc
    if _n not in ORDER:
        ORDER.append(_n)
LAY['two'] = [(330, 1655, 440), (750, 1655, 440)]
LAY['three'] = [(270, 1650, 420), (540, 1660, 430), (810, 1650, 420)]
LAY['five_s'] = [(200, 1640, 360), (370, 1655, 370), (540, 1665, 375), (710, 1655, 370), (880, 1640, 360)]
LAY['one'] = [(540, 1660, 460)]
LAY['anding_end'] = [(330, 1665, 470)]


def sub_banner(ctx, t, tg, li=None, pos=None):
    """OG Anding, silent, holds a waving LIKE & SUBSCRIBE banner flag on a pole at his side (original icons, no platform logo)."""
    x, y, h = (pos or {}).get('ANDING', (330, 1665, 470))
    px, top, bot = x + 0.24 * h, y - 1.55 * h, y - 0.3 * h
    line(ctx, px, top, px, bot, 12, '#6f4518'); fill_ellipse(ctx, px, top - 8, 14, 14, '#ffd60a')
    fw, fh = 420, 210
    ctx.save(); ctx.new_path()
    ctx.move_to(px, top)
    for k in range(0, fw + 1, 20):
        ctx.line_to(px + k, top + 16 * math.sin(k / 70 - t * 5) * k / fw)
    for k in range(fw, -1, -20):
        ctx.line_to(px + k, top + fh + 16 * math.sin(k / 70 - t * 5) * k / fw)
    ctx.close_path(); col(ctx, '#e63946'); ctx.fill_preserve(); ctx.set_line_width(6); col(ctx, '#ffffff'); ctx.stroke()
    ctx.restore()
    cx, cy = px + fw / 2, top + fh / 2 + 5 * math.sin(t * 5)
    fill_rrect(ctx, cx - 175, cy - 70, 66, 48, 14, '#ffffff')
    poly(ctx, [(cx - 152, cy - 60), (cx - 152, cy - 32), (cx - 126, cy - 46)], '#e63946')
    text(ctx, 'LIKE &', cx + 20, cy - 44, 44, '#ffffff', outline='#7a0010', ow=5)
    text(ctx, 'SUBSCRIBE', cx, cy + 30, 58, '#ffd60a', outline='#7a0010', ow=6)
    bx, by = cx + 165, cy - 46
    poly(ctx, [(bx - 18, by + 12), (bx - 13, by - 14), (bx, by - 22), (bx + 13, by - 14), (bx + 18, by + 12)], '#ffd60a')
    fill_ellipse(ctx, bx, by + 17, 5, 5, '#ffd60a')


def philly_home(ctx, t):
    """Philly living room, 1989: the TV shows the awards; nobody from the winning duo is there."""
    living_room(ctx, t)
    tv_set(ctx, 540, 900, 380, 270, t, live=True, screen='#370617')
    trophy(ctx, 540, 960, 90, t, glow=False)


def _floor(ctx, c1='#2b2d42', c2='#3a3d5c', y0=1300):
    rect(ctx, 0, y0, W, H - y0, c1)
    for k in range(11):
        line(ctx, 0, y0 + k * 60, W, y0 + k * 60, 3, c2, 0.6)


def myth_desk(ctx, t):
    """Myth Busted studio: purple wall, big screen with the myth stamp, desk lights."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#240046'), (1, '#10002b')])
    for k in range(7):
        rect(ctx, 60 + k * 150, 300, 8, 1000, '#7b2cbf', 0.35)
    fill_rrect(ctx, 220, 480, 640, 400, 20, '#111111'); vgrad(ctx, 240, 500, 600, 360, [(0, '#3a0ca3'), (1, '#7209b7')])
    on = 0.7 + 0.3 * math.sin(t * 5)
    text(ctx, 'MYTH', 540, 620, 92, '#ffffff', outline='#10002b', ow=8)
    ctx.save(); ctx.translate(540, 750); ctx.rotate(-0.12)
    ctx.set_line_width(10); col(ctx, '#ffd60a', on); rrect(ctx, -220, -55, 440, 110, 16); ctx.stroke()
    text(ctx, 'BUSTED', 0, 4, 70, '#ffd60a', a=on)
    ctx.restore()
    for k in range(10):
        on2 = (int(t * 4) + k) % 3 == 0
        fill_ellipse(ctx, 120 + k * 93, 1240, 14, 14, '#ffd60a' if on2 else '#5a189a')
    _floor(ctx, '#1b1b3a', '#3c096c')


def awards(ctx, t):
    """1989 awards hall: red curtains, gold stage, a generic trophy on a stand, banner with the year."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#370617'), (1, '#03071e')])
    for k in range(12):                                     # curtain folds
        x = k * 92
        vgrad(ctx, x, 200, 92, 1100, [(0, '#9d0208'), (0.5, '#d00000'), (1, '#6a040f')])
        line(ctx, x, 200, x, 1300, 3, '#370617', 0.6)
    rect(ctx, 0, 180, W, 70, '#d4a017'); text(ctx, 'MUSIC AWARDS  1989', 540, 216, 40, '#370617')
    for k in range(4):                                      # sweeping spots
        a = 0.12 + 0.06 * math.sin(t * 2 + k)
        x = 180 + k * 240 + 60 * math.sin(t * 0.8 + k)
        poly(ctx, [(x - 20, 250), (x + 20, 250), (x + 160, 1300), (x - 160, 1300)], '#fff3b0', a)
    rect(ctx, 340, 1040, 400, 26, '#d4a017'); rect(ctx, 380, 1066, 320, 234, '#6a040f')
    trophy(ctx, 540, 1035, 170, t)
    _floor(ctx, '#3d0c11', '#6a040f')


def backstage(ctx, t):
    """Backstage corridor: TV camera with a cover on it, OFF AIR light, a small table with the trophy."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#343a40'), (1, '#212529')])
    for k in range(6):
        rect(ctx, k * 190, 260, 170, 1040, '#495057', 0.35)
    fill_rrect(ctx, 400, 330, 280, 80, 10, '#6c757d'); text(ctx, 'OFF AIR', 540, 372, 46, '#adb5bd')
    fill_rrect(ctx, 150, 820, 300, 200, 20, '#adb5bd')             # TV camera with a cloth cover
    poly(ctx, [(140, 820), (470, 820), (430, 1060), (170, 1060)], '#495057', 0.9)
    line(ctx, 300, 1060, 230, 1300, 8, '#212529'); line(ctx, 300, 1060, 370, 1300, 8, '#212529'); line(ctx, 300, 1060, 300, 1300, 8, '#212529')
    fill_rrect(ctx, 640, 1000, 300, 30, 6, '#6f4436'); rect(ctx, 660, 1030, 20, 270, '#4a2c1f'); rect(ctx, 900, 1030, 20, 270, '#4a2c1f')
    trophy(ctx, 790, 995, 120, t)
    _floor(ctx, '#2b2d42', '#3d405b')


def philly(ctx, t):
    """Philadelphia, late 80s: rowhouses + corner store, sunny."""
    SS.block_row(ctx, t, sky_kind='day', signs=('PHILADELPHIA', 'WEST PHILLY'), seed=31,
                 stores=[('CHEESESTEAKS', '#ffd23f', '#9b2226'), ('RECORDS', '#1d3557', '#ffd166'),
                         ('BARBER', '#fefae0', '#b5121b'), ('CORNER STORE', '#fefae0', '#2d6a4f')])


def queens(ctx, t):
    """New York blocks, late 80s."""
    SS.block_row(ctx, t, sky_kind='day', signs=('NEW YORK', 'QUEENS'), seed=12,
                 stores=[('DELI', '#ffd23f', '#9b2226'), ('SNEAKERS', '#1d3557', '#ffd166'),
                         ('RECORDS', '#fefae0', '#b5121b'), ('PIZZA', '#fefae0', '#9b2226')])


def awards_big(ctx, t):
    """Bigger stage, later years: LED wall, confetti, crowd glow."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#03045e'), (1, '#000814')])
    for r in range(8):
        for c in range(12):
            on = (int(t * 6) + r + c) % 5 == 0
            rect(ctx, 30 + c * 86, 260 + r * 100, 80, 94, ('#ffd60a', '#4cc9f0', '#f72585')[(r + c) % 3] if on else '#0d1b2a', 0.85)
    for k in range(4):
        a = 0.13 + 0.05 * math.sin(t * 3 + k)
        x = 140 + k * 270
        poly(ctx, [(x - 25, 200), (x + 25, 200), (x + 200, 1300), (x - 200, 1300)], '#ffffff', a)
    for k in range(28):
        q = (t * 0.35 + k / 28) % 1.0
        rect(ctx, (k * 137) % W, 200 + q * 1100, 12, 6, ('#ffd60a', '#f72585', '#4cc9f0', '#ffffff')[k % 4])
    _floor(ctx, '#14213d', '#1d3557')


BG.update(philly_home=philly_home, myth_desk=myth_desk, awards=awards, backstage=backstage, philly=philly, queens=queens, awards_big=awards_big)
SET_WEATHER.update(philly_home=None, myth_desk=None, awards=None, backstage=None, philly='clear', queens='clear', awards_big=None)
SET_SFX.update(philly_home=None, myth_desk=None, awards='crowd', backstage=None, philly='car_pass', queens='car_pass', awards_big='crowd')


def _vb_notv(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#212529'), (1, '#000000')])
    tv_set(ctx, 540, VBY0 + 230, 440, 300, t, live=False, screen='#2b2d42')
    for k in range(140):                                    # static
        rect(ctx, 340 + ((k * 73 + int(t * 30) * 17) % 400), VBY0 + 110 + ((k * 41 + int(t * 30) * 7) % 240), 6, 4, '#ffffff', 0.5)
    big_x(ctx, 540, VBY0 + 230, 150, t, 1.0)
    fill_rrect(ctx, 300, VBY1 - 62, 480, 48, 14, '#ffffff'); text(ctx, 'NOT ON THE BROADCAST', 540, VBY1 - 38, 26, '#d00000')
    ctx.restore()


def _vb_boycott(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#ffbe0b'), (1, '#fb5607')])
    for k in range(3):                                      # three empty seats
        x = 360 + k * 180
        fill_rrect(ctx, x - 60, VBY0 + 150, 120, 140, 16, '#9d0208'); rect(ctx, x - 60, VBY0 + 290, 120, 30, '#6a040f')
        text(ctx, 'RESERVED', x, VBY0 + 220, 18, '#ffffff')
    fill_rrect(ctx, 260, VBY1 - 62, 560, 48, 14, '#ffffff'); text(ctx, 'THE SEATS STAYED EMPTY', 540, VBY1 - 38, 26, '#9d0208')
    ctx.restore()


def _vb_busted2(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#ffd166'), (1, '#f77f00')])
    _rays(ctx, 540, VBY0 + 210, 22, 600, '#ffffff', 0.18, t)
    trophy(ctx, 540, VBY0 + 330, 190, t)
    sc = 1.0 + 0.25 * max(0.0, 1 - (t % 3) * 3)
    ctx.save(); ctx.translate(540, VBY0 + 200); ctx.rotate(-0.18); ctx.scale(sc, sc)
    ctx.set_line_width(12); col(ctx, '#d00000', 0.9); rrect(ctx, -250, -70, 500, 140, 18); ctx.stroke()
    text(ctx, 'MYTH BUSTED', 0, 4, 66, '#d00000')
    ctx.restore()
    fill_rrect(ctx, 250, VBY1 - 62, 580, 48, 14, '#ffffff'); text(ctx, 'FIRST RAP GRAMMY: OFF CAMERA', 540, VBY1 - 38, 24, '#9d0208')
    ctx.restore()


LABELS = {0: ('MYTH BUSTED #2', 'THE FIRST RAP GRAMMY')}
SLANG = {5: ('BOYCOTT', '= stay away on purpose', 'PHILLY'), 9: ('THE STAGE', '= the big show', 'HIP HOP')}
VISION = {1: (_vb_notv, 'THE TWIST'), 6: (_vb_boycott, 'WHO STAYED HOME'), 10: (_vb_busted2, 'THE TRUTH')}
VSPAN = {}
OPEN_LOOP = {4: ('WHERE WAS THE WINNER?', 640), 7: ('WHAT HAPPENED NEXT?', 640)}
VO = ('NARR',)
GROUPS = [
    dict(lines=[0, 1], cast=['JAZZYJEFF', 'FRESHPRINCE', 'NARR'], vo=VO, lay='two', bg='awards', hand=(), ex='happy', title='MYTH BUSTED #2'),
    dict(lines=[2, 3], cast=['PRESENTER', 'NARR'], vo=VO, lay='one', bg='awards', hand=(), ex='happy', title='FEBRUARY 22, 1989'),
    dict(lines=[4], cast=['STAGEHAND', 'NARR'], vo=VO, lay='one', bg='backstage', hand=(), ex='serious', title='OFF CAMERA'),
    dict(lines=[5], cast=['JAZZYJEFF', 'FRESHPRINCE', 'NARR'], vo=VO, lay='two', bg='philly', hand=(), ex='serious', title='PHILADELPHIA'),
    dict(lines=[6], cast=['LLCOOLJ', 'SALT', 'PEPA', 'NARR'], vo=VO, lay='three', bg='queens', hand=(), ex='serious', title='ALSO NOMINATED'),
    dict(lines=[7], cast=['JAZZYJEFF', 'FRESHPRINCE', 'NARR'], vo=VO, lay='two', bg='philly_home', hand=(), ex='cheer', title='THE WINNERS'),
    dict(lines=[8, 9], cast=['LLCOOLJ', 'SALT', 'JAZZYJEFF', 'FRESHPRINCE', 'PEPA', 'NARR'], vo=VO, lay='five_s', bg='awards_big', hand=(),
         ex='happy', title='THE NEXT YEAR'),
    dict(lines=[10, 11], cast=['ANDING', 'NARR'], vo=VO, lay='anding_end', bg='myth_desk', hand=(), ex='happy', title='MYTH BUSTED',
         front=sub_banner),
]
ACT_OVR = {'FRESHPRINCE': (7, 9, 'dance'), 'JAZZYJEFF': (7, 7, 'dance'), 'SALT': (9, 9, 'dance'), 'PEPA': (9, 9, 'dance'),
           'PRESENTER': (2, 3, 'present'), 'STAGEHAND': (4, 4, 'walk')}
LISTEN = {}
for _G in GROUPS:
    for _i in _G['lines']:
        LISTEN[_i] = {c: {1: 'shock', 5: 'smirk', 6: 'serious', 7: 'cheer', 10: 'smirk', 11: 'happy'}.get(_i, _G['ex'])
                      for c in _G['cast'] if c != 'NARR'}
ADDR = {i: None for G in GROUPS for i in G['lines']}
HOOK = dict(bg='awards', people=[('JAZZYJEFF', 330, 1655, 440, 'front', 'shock'), ('FRESHPRINCE', 750, 1655, 440, 'front', 'shock')],
            vision=None, vx=540, promise=('THE FIRST RAP GRAMMY', 'NEVER MADE IT TO TV?!'), rewind='LET ME EXPLAIN...',
            title='MYTH BUSTED #2')
OUTRO = dict(cta='MYTH #3', cta_sub='comment the next myth!', banner='MYTH BUSTED!', title='MYTH BUSTED')

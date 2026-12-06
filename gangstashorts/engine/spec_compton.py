# "NEW YORK IN COMPTON" - fictional parody skit (exec'd inside scenes_wuskit.py; SKIT_DIR=wu-compton)
# Wu-Tang + Biggie + 50 fly to Compton to see Snoop & Pac, N.W.A blocks the gate, Eminem steps in.


def O_(**kw):
    ex = {k: kw.pop(k) for k in ('tex', 'heels', 'hood', 'hood_up', 'acc', 'fit') if k in kw}
    o = outfit(**kw)
    o.update({'tex': {}, 'acc': (), 'fit': 'baggy'})
    o.update(ex)
    return o


BIGGIE = Person('#3b2219', 'buzz', '#0d0907', facial='mustache', build=1.95, heritage='black')
O_BIGGIE = O_(shirt='#c1121f', pants='#1d1d1d', shoes='#111111', chain='gold', pendant='BIGGIE', sleeves='long',
                  hat=('kangol', '#1d1d1d'), fit='baggy', tex={'shirt': 'wool'})
FIFTY = Person('#4f2c1d', 'buzz', '#0d0907', facial='goatee', build=1.35, heritage='black')
O_FIFTY = O_(shirt='#f1faee', pants='#2b2d42', shoes='#ffffff', tag='50 CENT', chain='silver', fit='baggy',
                 tex={'pants': 'denim'})
CUBE = Person('#5a3424', 'curly', '#0d0907', build=1.1, heritage='black')
O_CUBE = O_(shirt='#111111', jacket='#1d1d1d', pants='#1f2a44', shoes='#111111', hat=('cap', '#111'), tag='ICE CUBE',
                fit='baggy')
EAZY = Person('#6b3e26', 'curly', '#0d0907', facial='mustache', build=0.9, heritage='black')
O_EAZY = O_(shirt='#111111', pants='#111111', shoes='#ffffff', hat=('cap', '#111'), tag='EAZY-E', fit='baggy',
                acc=('shades',))
REN = Person('#4f2c1d', 'fade', '#0d0907', facial='goatee', build=1.05, heritage='black')
O_REN = O_(shirt='#2b2b2b', pants='#111111', shoes='#ffffff', hat=('cap', '#111'), tag='MC REN', fit='baggy')
EM = Person('#f1c27d', 'buzz', '#e9d8a6', build=1.0, heritage='white', eye='#3a6ea5')
O_EM = O_(shirt='#ffffff', pants='#3d5a80', shoes='#ffffff', tag='EMINEM', fit='baggy', tex={'pants': 'denim'})
SNOOP = Person('#6b3e26', 'braids_long', '#0d0907', facial='goatee', build=0.85, heritage='black')
O_SNOOP = O_(shirt='#1d3557', jacket='#457b9d', pants='#1d3557', shoes='#ffffff', tag='SNOOP DOGG', fit='baggy',
                 tex={'jacket': 'paisley', 'pants': 'denim'})
TUPAC = Person('#8a5a3b', 'bald', facial='goatee', lashes=True, earrings='hoop_gold', brow=1.25, eye='#2e1a0f')
O_TUPAC = O_(shirt='#f5f5f5', pants='#2f4a72', shoes='#ffffff', chain='gold', pendant='TUPAC', fit='baggy',
                 hat=('bandana', '#1d4ed8'), tex={'pants': 'denim'})
DRE_V = Person('#4f2c1d', 'short', '#0d0907', facial='goatee', build=1.2, heritage='black')
O_DRE_V = O_(shirt='#111111', pants='#1d1d1d', shoes='#ffffff', tag='DR. DRE', fit='baggy')

for _n, _p in (('BIGGIE', (BIGGIE, O_BIGGIE)), ('FIFTY', (FIFTY, O_FIFTY)), ('CUBE', (CUBE, O_CUBE)),
               ('EAZY', (EAZY, O_EAZY)), ('REN', (REN, O_REN)), ('EM', (EM, O_EM)), ('SNOOP', (SNOOP, O_SNOOP)),
               ('TUPAC', (TUPAC, O_TUPAC))):
    CAST[_n] = _p
    ORDER.append(_n)


def _palm(ctx, x, y, hgt, t, phase=0.0):
    sway = math.sin(t * 1.3 + phase) * 0.04
    tx = x + math.sin(sway) * hgt; ty = y - hgt
    ctx.move_to(x - 12, y); ctx.curve_to(x - 7, y - hgt * 0.5, tx - 8, ty + hgt * 0.3, tx - 5, ty)
    ctx.line_to(tx + 5, ty); ctx.curve_to(tx + 8, ty + hgt * 0.3, x + 7, y - hgt * 0.5, x + 12, y); ctx.close_path()
    col(ctx, '#7a5230'); ctx.fill()
    for k in range(9):        # trunk rings
        yy = y - hgt * (k + 0.5) / 9
        line(ctx, x - 10 + (tx - x) * (k / 9), yy, x + 10 + (tx - x) * (k / 9), yy, 3, '#3b2a1a', 0.5)
    for k in range(8):
        a = -PI / 2 + (k - 3.5) * 0.42 + sway * 3 + 0.05 * math.sin(t * 2 + k)
        L = hgt * 0.42
        ex_, ey_ = tx + math.cos(a) * L, ty + math.sin(a) * L * 0.6 + L * 0.35
        ctx.move_to(tx, ty)
        ctx.curve_to(tx + math.cos(a) * L * 0.5, ty + math.sin(a) * L * 0.5 - 20, ex_, ey_ - 30, ex_, ey_)
        ctx.set_line_width(16); col(ctx, '#2d6a4f'); ctx.stroke()


def _house(ctx, t):
    """Snoop's spot: a sky-blue house with a porch, a palm on each side."""
    fill_rrect(ctx, 290, 800, 500, 400, 4, '#5fa8d3')
    for k in range(20):
        line(ctx, 290, 812 + k * 20, 790, 812 + k * 20, 2, '#1b4965', 0.35)          # siding lines
    ctx.move_to(260, 810); ctx.line_to(540, 640); ctx.line_to(820, 810); ctx.close_path(); col(ctx, '#7a2e22'); ctx.fill()
    for k in range(6):
        line(ctx, 300 + k * 10, 800 - k * 28, 780 - k * 10, 800 - k * 28, 3, '#4a1a14', 0.6)    # shingles
    for wx in (340, 640):
        fill_rrect(ctx, wx, 880, 100, 110, 4, '#ffffff'); fill_rrect(ctx, wx + 8, 888, 84, 94, 3, '#ffe8a3')
        line(ctx, wx + 50, 888, wx + 50, 982, 4, '#ffffff'); line(ctx, wx + 8, 935, wx + 92, 935, 4, '#ffffff')
    fill_rrect(ctx, 495, 990, 90, 210, 4, '#ffffff'); fill_rrect(ctx, 503, 998, 74, 202, 3, '#1d3557')
    fill_ellipse(ctx, 565, 1100, 6, 6, '#ffcc00')
    rect(ctx, 270, 1190, 540, 16, '#d9d9d9')
    text(ctx, '1993', 540, 975, 22, '#ffffff')


def _fence(ctx, open_=0.0):
    """White picket fence across the lawn with the gate in the middle (swings open)."""
    for x in list(range(10, 470, 34)) + list(range(612, W, 34)):
        fill_rrect(ctx, x, 1196, 20, 100, 4, '#f8f9fa')
        ctx.move_to(x, 1196); ctx.line_to(x + 10, 1180); ctx.line_to(x + 20, 1196); col(ctx, '#f8f9fa'); ctx.fill()
    rect(ctx, 0, 1220, 470, 10, '#e9ecef'); rect(ctx, 612, 1220, W - 612, 10, '#e9ecef')
    rect(ctx, 0, 1265, 470, 10, '#e9ecef'); rect(ctx, 612, 1265, W - 612, 10, '#e9ecef')
    ctx.save(); ctx.translate(470, 0); ctx.scale(max(0.08, 1 - open_), 1)
    for k in range(4):
        fill_rrect(ctx, 6 + k * 34, 1196, 20, 100, 4, '#ffffff')
    rect(ctx, 0, 1222, 142, 10, '#ffffff'); rect(ctx, 0, 1266, 142, 10, '#ffffff')
    ctx.restore()


def _street(ctx, t, open_=0.0, grill=False):
    vgrad(ctx, 0, 0, W, 1210, [(0, '#4cc9f0'), (0.6, '#a9def9'), (1, '#ffe8a3')])
    fill_ellipse(ctx, 880, 330, 140, 140, '#fff3b0', 0.45); fill_ellipse(ctx, 880, 330, 80, 80, '#ffd166')
    for k in range(5):                                                                     # far hills / haze
        fill_ellipse(ctx, 100 + k * 240, 1110, 220, 90, '#b5c99a', 0.8)
    _palm(ctx, 150, 1210, 700, t, 0.0); _palm(ctx, 950, 1210, 640, t, 1.7)
    _house(ctx, t)
    rect(ctx, 245, 1060, 10, 140, '#6c757d')                                              # city sign on the lawn
    fill_rrect(ctx, 170, 980, 160, 90, 10, '#2d6a4f')
    rrect(ctx, 175, 985, 150, 80, 8); ctx.set_line_width(4); col(ctx, '#ffffff'); ctx.stroke()
    text(ctx, 'CITY OF', 250, 1006, 18, '#ffffff'); text(ctx, 'COMPTON', 250, 1040, 30, '#ffffff')
    rect(ctx, 0, 1200, W, 100, '#7fb069')                                                   # lawn
    for k in range(40):
        line(ctx, k * 28, 1300, k * 28 + 8, 1282, 3, '#4f772d', 0.6)
    if grill:
        fill_ellipse(ctx, 760, 1150, 70, 26, '#212529'); rect(ctx, 735, 1150, 8, 60, '#212529'); rect(ctx, 777, 1150, 8, 60, '#212529')
        for k in range(5):
            u = (t * 0.6 + k / 5) % 1
            fill_ellipse(ctx, 760 + 30 * math.sin(u * 6 + k), 1120 - u * 300, 30 + 40 * u, 24 + 30 * u, '#dee2e6', 0.55 * (1 - u))
        for k, c in enumerate(('#e63946', '#ffbe0b', '#3a86ff')):                           # balloons on the porch
            fill_ellipse(ctx, 300 + k * 36, 1000 - 20 * math.sin(t * 2 + k), 22, 28, c); line(ctx, 300 + k * 36, 1028, 320, 1190, 2, '#333')
    _fence(ctx, open_)
    rect(ctx, 0, 1300, W, H - 1300, '#d6d2c4')                                              # sidewalk, strong grid lines
    for k in range(9):
        line(ctx, 0, 1300 + k * 70, W, 1300 + k * 70, 3, '#000', 0.25)
    for k in range(10):
        line(ctx, k * 130, 1300, k * 130 - 160, H, 3, '#000', 0.2)
    lowrider_hop(ctx, 905, 1300, 230, '#7209b7', t, facing=-1, period=1.6)


def compton(ctx, t):
    _street(ctx, t)


def cookout(ctx, t):
    _street(ctx, t, open_=1.0, grill=True)


def _vb_bluehouse(ctx, t):   # Pac's directions: blue house by the palm, Snoop + Pac on the porch
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#4cc9f0'), (1, '#ffe8a3')])
    ctx.save(); ctx.translate(540, 560); ctx.scale(0.62, 0.62); ctx.translate(-540, -560)
    _palm(ctx, 150, 1210, 700, t); _house(ctx, t)
    ctx.restore()
    rect(ctx, VBX0, 900, VBX1 - VBX0, 80, '#7fb069')
    draw_person(ctx, SNOOP, O_SNOOP, 720, 965, 230, 'front', t, 'wave', 'happy', phase=0.2)
    draw_person(ctx, TUPAC, O_TUPAC, 830, 965, 225, 'front', t, 'stand', 'happy', phase=0.5)


def _vb_studio(ctx, t):      # "Dre called me for a session"
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#22223b'), (1, '#4a4e69')])
    fill_rrect(ctx, 220, 820, 640, 90, 8, '#111')
    for k in range(18):
        rect(ctx, 245 + k * 34, 835 - 30 * abs(math.sin(t * 3 + k)), 10, 30 + 30 * abs(math.sin(t * 3 + k)), '#06d6a0')
    draw_person(ctx, DRE_V, O_DRE_V, 380, 965, 250, 'r', t, 'stand', 'smirk', phase=0.1)
    draw_person(ctx, EM, O_EM, 700, 965, 245, 'l', t, 'stand', 'happy', phase=0.4)
    fill_rrect(ctx, 600, 610, 200, 60, 10, RED); text(ctx, 'ON AIR', 700, 640, 30, '#ffffff')


BG['compton'] = compton
BG['gate'] = compton
BG['cookout'] = cookout
LAY['five'] = [(175, 1640, 345), (355, 1655, 355), (550, 1668, 365), (750, 1655, 355), (915, 1640, 345)]
LAY['five_b'] = [(185, 1640, 345), (370, 1655, 355), (560, 1668, 360), (745, 1655, 355), (910, 1640, 345)]
LAY['six'] = [(170, 1640, 320), (345, 1655, 330), (515, 1662, 335), (655, 1662, 335), (790, 1652, 330), (925, 1640, 320)]
LAY['six_b'] = [(175, 1640, 320), (355, 1655, 330), (520, 1662, 335), (660, 1662, 335), (795, 1652, 330), (925, 1640, 320)]

LABELS = {0: ('NEW YORK IN COMPTON', 'FICTIONAL SKIT'), 13: ('THE GATE IS OPEN', 'SNOOP & PAC')}
SLANG = {0: ('SON / GOD', '= Staten Island for "my man"', 'STATEN IS.'), 1: ('BABY BABY', '= relax, it\'s all good', 'BROOKLYN'),
         2: ('YOU HEARD?', '= you understand me?', 'QUEENS'), 4: ('CUZ', '= homie, my friend', 'L.A.'),
         5: ('HOMIE', '= friend, one of us', 'COMPTON'), 10: ('DAWG', '= my man, buddy', 'DETROIT'),
         13: ("FO' SHIZZLE", '= for sure', 'LONG BEACH'), 14: ('THUG LIFE', "= Pac's motto", 'WEST COAST'),
         15: ('WORD UP', '= for real', 'STATEN IS.')}


def slang_card(ctx, tg, t0, w, m, tag='WU'):
    """Slang card with the place the word comes from on the red tab."""
    p = ease_out_back(clamp((tg - t0) / 0.3))
    ctx.save(); ctx.translate(540, LY + 190); ctx.scale(p, p)
    fill_rrect(ctx, -330, -62, 660, 124, 18, '#fdf0d5')
    rrect(ctx, -330, -62, 660, 124, 18); ctx.set_line_width(6); col(ctx, RED); ctx.stroke()
    fill_rrect(ctx, -330, -62, 170, 124, 18, RED)
    text(ctx, tag, -245, -18, fit_size(ctx, tag, 150, 30), '#ffffff'); text(ctx, 'SLANG', -245, 20, 24, GOLD)
    text(ctx, w, 85, -20, fit_size(ctx, w, 440, 40), '#111111')
    text(ctx, m, 85, 24, fit_size(ctx, m, 440, 24), '#6a040f')
    ctx.restore()


VISION = {1: (_vb_bluehouse, "PAC'S DIRECTIONS"), 12: (_vb_studio, 'DRE CALLED')}
VSPAN = {}
OPEN_LOOP = {5: ('WILL THEY GET IN?', 1040), 9: ('WHO BACKS DOWN FIRST?', 640)}
LISTEN = {0: {'RAE': 'happy', 'GHOST': 'happy', 'BIGGIE': 'smirk', 'FIFTY': 'serious'},
          1: {'METH': 'happy', 'RAE': 'happy', 'GHOST': 'happy', 'FIFTY': 'smirk'},
          2: {'METH': 'smirk', 'RAE': 'serious', 'GHOST': 'happy', 'BIGGIE': 'smirk'},
          3: {'METH': 'cheer', 'GHOST': 'cheer', 'BIGGIE': 'happy', 'FIFTY': 'smirk'},
          4: {'GHOST': 'shock', 'BIGGIE': 'serious', 'FIFTY': 'angry', 'EAZY': 'angry', 'REN': 'angry'},
          5: {'GHOST': 'worried', 'BIGGIE': 'serious', 'FIFTY': 'angry', 'CUBE': 'angry', 'REN': 'angry'},
          6: {'BIGGIE': 'serious', 'FIFTY': 'serious', 'CUBE': 'angry', 'EAZY': 'smirk', 'REN': 'angry'},
          7: {'GHOST': 'serious', 'FIFTY': 'smirk', 'CUBE': 'angry', 'EAZY': 'angry', 'REN': 'angry'},
          8: {'GHOST': 'worried', 'BIGGIE': 'serious', 'CUBE': 'angry', 'EAZY': 'angry', 'REN': 'angry'},
          9: {'GHOST': 'worried', 'BIGGIE': 'angry', 'FIFTY': 'angry', 'EAZY': 'smirk', 'REN': 'angry'},
          10: {'BIGGIE': 'shock', 'FIFTY': 'shock', 'EAZY': 'shock', 'CUBE': 'shock'},
          11: {'BIGGIE': 'smirk', 'FIFTY': 'smirk', 'EM': 'smirk', 'CUBE': 'serious'},
          12: {'BIGGIE': 'happy', 'FIFTY': 'smirk', 'EAZY': 'worried', 'CUBE': 'serious'},
          13: {'METH': 'cheer', 'BIGGIE': 'happy', 'TUPAC': 'happy', 'EM': 'happy', 'EAZY': 'shock'},
          14: {'METH': 'cheer', 'BIGGIE': 'cheer', 'SNOOP': 'happy', 'EM': 'cheer', 'EAZY': 'happy'},
          15: {'BIGGIE': 'happy', 'SNOOP': 'happy', 'TUPAC': 'happy', 'EM': 'happy', 'EAZY': 'smirk'}}
ADDR = {0: 'BIGGIE', 1: 'METH', 2: 'BIGGIE', 3: 'FIFTY', 4: 'GHOST', 5: 'GHOST', 6: 'CUBE', 7: 'EAZY', 8: 'CUBE',
        9: 'FIFTY', 10: 'CUBE', 11: 'EM', 12: 'EAZY', 13: 'EAZY', 14: 'METH', 15: 'TUPAC'}
GROUPS = [
    dict(lines=[0, 1, 2, 3], cast=['GHOST', 'METH', 'BIGGIE', 'RAE', 'FIFTY'], lay='five', bg='compton', hand=(),
         ex='happy', title='COMPTON, CA'),
    dict(lines=[4, 5, 6, 7, 8, 9], cast=['GHOST', 'BIGGIE', 'FIFTY', 'CUBE', 'EAZY', 'REN'], lay='six', bg='gate',
         hand=(), ex='serious', title='THE GATE'),
    dict(lines=[10, 11, 12], cast=['FIFTY', 'BIGGIE', 'EM', 'EAZY', 'CUBE'], lay='five_b', bg='gate', hand=(),
         ex='serious', title='SLIM SHADY'),
    dict(lines=[13, 14, 15], cast=['METH', 'BIGGIE', 'SNOOP', 'TUPAC', 'EM', 'EAZY'], lay='six_b', bg='cookout', hand=(),
         ex='happy', title='THE COOKOUT'),
]
HOOK = dict(bg='gate', people=[('FIFTY', 220, 1640, 430, 'r', 'angry'), ('CUBE', 600, 1760, 640, 'l', None)],
            vision=None, vx=600, promise=('NEW YORK vs COMPTON', 'WHO BACKS DOWN?'), rewind='10 MINUTES EARLIER...',
            title='THE STANDOFF')
OUTRO = dict(cta='EAST or WEST', cta_sub='pick your side', banner='THE END', title='EAST MEETS WEST')

# EAST MEETS WEST - shared cast, backdrops and visions for the 3-part series (exec'd by spec_compton1/2/3.py)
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
LAY['quad'] = [(190, 1640, 360), (400, 1660, 370), (650, 1660, 370), (880, 1640, 360)]
LAY['seven'] = [(170, 1640, 295), (292, 1648, 300), (415, 1655, 305), (545, 1662, 310), (675, 1655, 305), (800, 1648, 300), (922, 1640, 295)]
LAY['door'] = [(330, 1650, 390), (590, 1658, 390), (840, 1645, 380), (540, 1205, 205)]
VSPAN = {}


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



def _vb_runner(ctx, t):      # somebody running down the block
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#4cc9f0'), (1, '#ffe8a3')])
    _palm(ctx, 260, 960, 380, t); _palm(ctx, 820, 960, 340, t, 1.0)
    rect(ctx, VBX0, 900, VBX1 - VBX0, 80, '#d6d2c4')
    x = 250 + (t * 160) % 500
    draw_person(ctx, EM, O_EM, x, 965, 250, 'r', t, 'walk', 'shock', phase=0.2)
    text(ctx, '?', 760, 700, 110, RED)


def _vb_lowrider(ctx, t):    # the lowrider bouncing with nobody in it
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#4cc9f0'), (1, '#ffe8a3')])
    rect(ctx, VBX0, 900, VBX1 - VBX0, 80, '#55524d')
    lowrider_hop(ctx, 540, 920, 420, '#7209b7', t, facing=1, period=1.0)
    text(ctx, 'NO DRIVER?!', 540, 650, 52, RED)


def _vb_grill(ctx, t):       # the grill going since noon
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#ffe8a3'), (1, '#f4a261')])
    fill_ellipse(ctx, 540, 860, 260, 70, '#212529')
    for k in range(6):
        fill_ellipse(ctx, 360 + k * 72, 840, 30, 14, '#7f4f24')
    for k in range(5):
        u = (t * 0.6 + k / 5) % 1
        fill_ellipse(ctx, 540 + 60 * math.sin(u * 6 + k), 780 - u * 200, 30 + 40 * u, 24 + 30 * u, '#ffffff', 0.6 * (1 - u))
    text(ctx, '12:00 PM', 540, 640, 44, '#6a040f')


def _vb_burgers(ctx, t):     # "redo one burger forty times"
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#22223b'), (1, '#4a4e69')])
    for r in range(3):
        for c in range(8):
            fill_ellipse(ctx, 250 + c * 82, 760 + r * 70, 32, 18, '#e9c46a'); fill_ellipse(ctx, 250 + c * 82, 768 + r * 70, 30, 8, '#7f4f24')
    fill_rrect(ctx, 600, 600, 240, 70, 10, RED); text(ctx, 'TAKE 40', 720, 635, 36, '#ffffff')


def door_snoop(ctx, t, tg):
    """Snoop answering the front door (drawn small in the doorway once he talks)."""
    if tg >= LINES[11]['start'] - 0.2:
        rect(ctx, 503, 998, 74, 202, '#0b0b0b')
        ctx.save(); ctx.rectangle(470, 960, 140, 250); ctx.clip()
        draw_person(ctx, SNOOP, O_SNOOP, 540, 1205, 205, 'front', t, 'stand', 'happy', phase=0.2)
        ctx.restore()


def dre_grill(ctx, t, tg):
    draw_person(ctx, DRE_V, O_DRE_V, 860, 1215, 240, 'l', t, 'stand', 'serious', phase=0.3)


def photo_flash(ctx, t, tg, li, pos):
    d = tg - LINES[12]['start']
    if 0 <= d < 0.7:
        rect(ctx, 0, 0, W, H, '#ffffff', 0.85 * (1 - d / 0.7))

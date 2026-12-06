# ANDINGTV DOKUMENTARYO - "Tamaraw at Mangyan vs Agila at Badjao"
# Anding explains in Tagalog (thick Batangas), Shi translates in Davao Bisaya. A NEW PLACE every transition (Mindoro + Davao only).
PET_SEED = 11
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_mm_common.py')).read())
exec(open(os.path.join(_HERE, 'pinoy_cast.py')).read())
use_iconic('ANDING', 'SHI')
for _n in ('ANDING', 'SHI'):
    CAST[_n] = ICONIC[_n]
exec(open(os.path.join(_HERE, 'pets.py')).read())
H_FRONT = 430          # cuter + a little bigger hosts (with HEAD=2.8, BLUSH=0.38)


# ---------------- shared drawing ----------------
def _sky(ctx, t, c0='#48cae4', c1='#caf0f8', y1=900):
    vgrad(ctx, 0, 0, W, y1, [(0, c0), (1, c1)])
    for k, (cx, cy) in enumerate(((200, 170), (700, 110), (960, 250))):
        x = (cx + t * 5 + k * 40) % (W + 300) - 150
        for dx, r in ((-40, 36), (0, 50), (45, 38)):
            fill_ellipse(ctx, x + dx, cy, r, r * 0.6, '#ffffff', 0.9)


def _hills(ctx, y, c, amp=60, n=4, ph=0.0):
    pts = [(0, H)]
    for i in range(0, W + 41, 40):
        pts.append((i, y - amp * (0.6 + 0.4 * math.sin(i / W * n * PI + ph))))
    pts.append((W, H))
    poly(ctx, pts, c)


def place_sign(ctx, name, sub, x=800, y=1010, wdt=440):
    """Wooden place sign on two posts (the place card of each scene)."""
    rect(ctx, x - wdt * 0.36, y, 12, 150, '#6f4518'); rect(ctx, x + wdt * 0.36 - 12, y, 12, 150, '#6f4518')
    fill_rrect(ctx, x - wdt / 2, y - 92, wdt, 104, 10, '#5a3e2b')
    fill_rrect(ctx, x - wdt / 2 + 6, y - 86, wdt - 12, 92, 8, '#f4e1c1')
    text(ctx, name, x, y - 52, 30 if len(name) < 20 else 24, '#3d2b1f')
    text(ctx, sub, x, y - 16, 20, '#c1121f')


def _grass_floor(ctx, c1='#74c69d', c2='#52b788'):
    rect(ctx, 0, WALL, W, H - WALL, c1)
    for k in range(70):
        x = (k * 157) % W; y = WALL + 20 + (k * 89) % (H - WALL - 20)
        for d in (-6, 0, 6):
            line(ctx, x, y, x + d, y - 14, 3, c2)


def _sand_floor(ctx):
    rect(ctx, 0, WALL, W, H - WALL, '#f8edd8')
    for k in range(60):
        fill_ellipse(ctx, (k * 173) % W, WALL + 20 + (k * 97) % (H - WALL - 20), 4, 2, '#e9d8b8')


def _dirt_floor(ctx):
    rect(ctx, 0, WALL, W, H - WALL, '#c9a77c')
    for k in range(50):
        fill_ellipse(ctx, (k * 173) % W, WALL + 20 + (k * 97) % (H - WALL - 20), 8, 3, '#b08b5e')


def palm(ctx, x, y, h, t, k=0):
    ctx.save(); ctx.set_line_width(16); col(ctx, '#8d6e4f')
    ctx.move_to(x, y); ctx.curve_to(x + 10, y - h * 0.4, x + 30, y - h * 0.7, x + 24, y - h); ctx.stroke(); ctx.restore()
    tx, ty = x + 24, y - h
    for a in range(7):
        ang = -PI + a * PI / 6 + 0.05 * math.sin(t * 1.5 + k + a)
        ex, ey = tx + math.cos(ang) * 120, ty + math.sin(ang) * 50 + 40
        ctx.save(); ctx.set_line_width(14); col(ctx, '#2d6a4f')
        ctx.move_to(tx, ty); ctx.curve_to(tx + math.cos(ang) * 60, ty - 30, ex, ey - 20, ex, ey); ctx.stroke(); ctx.restore()
    for d in (-12, 6):
        fill_ellipse(ctx, tx + d, ty + 12, 10, 10, '#6b4f1d')


def bangka(ctx, x, y, s, c='#e63946'):
    poly(ctx, [(x - 90 * s, y), (x + 90 * s, y), (x + 70 * s, y + 22 * s), (x - 70 * s, y + 22 * s)], c)
    rect(ctx, x - 90 * s, y - 4 * s, 180 * s, 6 * s, '#ffffff')
    line(ctx, x - 130 * s, y + 18 * s, x + 130 * s, y + 18 * s, 3 * s, '#5a3e2b')     # outriggers
    for d in (-60, 60):
        line(ctx, x + d * s, y, x + d * s, y + 18 * s, 3 * s, '#5a3e2b')


def tamaraw(ctx, x, y, s, t=0.0, face=1):
    """Mindoro dwarf buffalo: stocky dark body, short legs, straight V-shaped horns, pale leg markings."""
    f = face
    for d in (-36, -18, 22, 38):                                   # legs
        rect(ctx, x + d * s - 6 * s, y - 34 * s, 12 * s, 34 * s, '#1f1a17')
        rect(ctx, x + d * s - 6 * s, y - 12 * s, 12 * s, 12 * s, '#e9e3d5')
    fill_ellipse(ctx, x, y - 50 * s, 62 * s, 30 * s, '#2b2118')     # body
    fill_ellipse(ctx, x - 6 * s, y - 62 * s, 50 * s, 16 * s, '#3a2c22', 0.6)
    line(ctx, x - f * 60 * s, y - 56 * s, x - f * 74 * s, y - 30 * s + 3 * s * math.sin(t * 3), 4 * s, '#1f1a17')   # tail
    hx = x + f * 66 * s; hy = y - 62 * s + 2 * s * math.sin(t * 1.3)
    fill_ellipse(ctx, hx, hy, 24 * s, 20 * s, '#2b2118')            # head
    fill_ellipse(ctx, hx + f * 14 * s, hy + 10 * s, 14 * s, 10 * s, '#3a2c22')
    fill_ellipse(ctx, hx + f * 4 * s, hy - 4 * s, 3.2 * s, 3.2 * s, '#ffffff'); fill_ellipse(ctx, hx + f * 4.6 * s, hy - 4 * s, 1.8 * s, 1.8 * s, '#111111')
    fill_ellipse(ctx, hx + f * 14 * s, hy + 2 * s, 5 * s, 2.5 * s, '#e9e3d5', 0.8)    # pale face marking
    for d in (-1, 1):                                              # V horns, straight up and back
        poly(ctx, [(hx - 6 * s + d * 4 * s, hy - 14 * s), (hx + 2 * s + d * 4 * s, hy - 14 * s), (hx - f * 10 * s + d * 12 * s, hy - 44 * s)], '#9a9a9a')


def kalabaw(ctx, x, y, s, face=1):
    f = face
    for d in (-46, -24, 28, 48):
        rect(ctx, x + d * s - 8 * s, y - 50 * s, 16 * s, 50 * s, '#6c757d')
    fill_ellipse(ctx, x, y - 70 * s, 80 * s, 38 * s, '#6c757d')
    hx = x + f * 84 * s; hy = y - 80 * s
    fill_ellipse(ctx, hx, hy, 28 * s, 22 * s, '#6c757d')
    ctx.save(); ctx.set_line_width(9 * s); col(ctx, '#adb5bd')
    ctx.arc(hx, hy - 6 * s, 46 * s, PI * 1.05, PI * 1.95); ctx.stroke(); ctx.restore()     # wide curved horns


def eagle(ctx, x, y, s, t=0.0, wings=0.0):
    """Philippine Eagle perched: brown back, cream-white chest, shaggy crest, big blue-grey beak."""
    if wings > 0:
        for d in (-1, 1):
            poly(ctx, [(x, y - 70 * s), (x + d * 190 * s * wings, y - 120 * s - 30 * s * math.sin(t * 9)),
                       (x + d * 150 * s * wings, y - 40 * s), (x + d * 30 * s, y - 30 * s)], '#6f4518')
    fill_ellipse(ctx, x, y - 60 * s, 34 * s, 56 * s, '#7f5539')
    fill_ellipse(ctx, x, y - 50 * s, 24 * s, 44 * s, '#fdf6e3')     # chest
    for d in (-1, 1):
        line(ctx, x + d * 8 * s, y - 8 * s, x + d * 10 * s, y + 6 * s, 4 * s, '#ffd166')     # talons/legs
    hy = y - 122 * s
    fill_ellipse(ctx, x, hy, 22 * s, 22 * s, '#e9d8a6')
    for k in range(7):                                             # shaggy crest
        a = PI * (1.05 + k * 0.13)
        poly(ctx, [(x + math.cos(a) * 14 * s, hy + math.sin(a) * 14 * s), (x + math.cos(a) * 40 * s, hy + math.sin(a) * 36 * s + 3 * s * math.sin(t * 2 + k)),
                   (x + math.cos(a + 0.18) * 16 * s, hy + math.sin(a + 0.18) * 16 * s)], '#c9a27e')
    poly(ctx, [(x + 10 * s, hy - 4 * s), (x + 36 * s, hy + 4 * s), (x + 22 * s, hy + 20 * s), (x + 10 * s, hy + 10 * s)], '#5c6f82')   # beak
    fill_ellipse(ctx, x + 6 * s, hy - 4 * s, 4 * s, 4 * s, '#14213d'); fill_ellipse(ctx, x + 7 * s, hy - 5 * s, 1.4 * s, 1.4 * s, '#ffffff')


def stilt_house(ctx, x, y, s, wall='#d4a373', roof='#a98467', water=False):
    for d in (-50, -15, 20, 50):
        rect(ctx, x + d * s - 4 * s, y - 70 * s, 8 * s, 70 * s, '#6f4518')
    rect(ctx, x - 70 * s, y - 72 * s, 140 * s, 8 * s, '#8b5e34')
    rect(ctx, x - 60 * s, y - 140 * s, 120 * s, 70 * s, wall)
    for j in range(6):
        line(ctx, x - 60 * s + j * 24 * s, y - 140 * s, x - 60 * s + j * 24 * s, y - 72 * s, 2, '#a07850', 0.6)
    rect(ctx, x - 14 * s, y - 120 * s, 28 * s, 48 * s, '#5a3e2b')
    poly(ctx, [(x - 80 * s, y - 138 * s), (x, y - 200 * s), (x + 80 * s, y - 138 * s)], roof)
    for j in range(8):
        line(ctx, x - 70 * s + j * 20 * s, y - 140 * s, x - 70 * s + j * 20 * s + 10 * s, y - 148 * s, 2, '#7f5539', 0.5)
    if water:
        for d in (-50, -15, 20, 50):
            fill_ellipse(ctx, x + d * s, y, 10 * s, 3 * s, '#ffffff', 0.4)


def bamboo_tube(ctx, x, y, s, marks=True):
    """Bamboo tube with carved Surat-Mangyan-style marks (stylized, not real text)."""
    fill_rrect(ctx, x - 22 * s, y - 200 * s, 44 * s, 200 * s, 10 * s, '#c9b458')
    for j in (60, 130):
        rect(ctx, x - 24 * s, y - j * s, 48 * s, 6 * s, '#9c8a33')
    if marks:
        for j in range(10):
            yy = y - 185 * s + j * 18 * s
            k = (j * 7) % 4
            if k == 0: line(ctx, x - 10 * s, yy, x + 10 * s, yy + 6 * s, 2.5 * s, '#3d2b1f')
            elif k == 1: ctx.save(); ctx.set_line_width(2.5 * s); col(ctx, '#3d2b1f'); ctx.arc(x, yy + 3 * s, 7 * s, 0, PI); ctx.stroke(); ctx.restore()
            elif k == 2: line(ctx, x - 8 * s, yy + 6 * s, x, yy, 2.5 * s, '#3d2b1f'); line(ctx, x, yy, x + 8 * s, yy + 6 * s, 2.5 * s, '#3d2b1f')
            else: line(ctx, x - 9 * s, yy + 3 * s, x + 9 * s, yy + 3 * s, 2.5 * s, '#3d2b1f'); fill_ellipse(ctx, x, yy - 3 * s, 2 * s, 2 * s, '#3d2b1f')


def lepa(ctx, x, y, s, t):
    """Slim Sama-Badjao boat with a carved prow and colorful bunting."""
    yy = y + 4 * s * math.sin(t * 1.4)
    poly(ctx, [(x - 150 * s, yy - 10 * s), (x + 150 * s, yy - 10 * s), (x + 120 * s, yy + 24 * s), (x - 120 * s, yy + 24 * s)], '#8b5e34')
    poly(ctx, [(x + 150 * s, yy - 10 * s), (x + 190 * s, yy - 40 * s), (x + 170 * s, yy - 6 * s)], '#e63946')     # carved prow
    for j, c in enumerate(('#e63946', '#ffd60a', '#2a9d8f', '#3a86ff', '#f15bb5', '#ffd60a')):
        rect(ctx, x - 140 * s + j * 50 * s, yy - 2 * s, 46 * s, 8 * s, c)
    line(ctx, x - 20 * s, yy - 10 * s, x - 20 * s, yy - 150 * s, 4 * s, '#5a3e2b')
    for j, c in enumerate(('#e63946', '#ffd60a', '#2a9d8f', '#3a86ff')):
        poly(ctx, [(x - 20 * s, yy - 150 * s + j * 30 * s), (x + 60 * s, yy - 140 * s + j * 30 * s + 4 * s * math.sin(t * 2 + j)), (x - 20 * s, yy - 124 * s + j * 30 * s)], c)


def _sea(ctx, y0, y1, t, c0='#48cae4', c1='#0077b6'):
    vgrad(ctx, 0, y0, W, y1 - y0, [(0, c0), (1, c1)])
    for k in range(14):
        x = (k * 97 + t * 20) % (W + 80) - 40; yy = y0 + 20 + (k * 53) % max(20, int(y1 - y0 - 30))
        line(ctx, x, yy, x + 40, yy, 3, '#ffffff', 0.45)


# ---------------- the six sets (all in Mindoro or Davao) ----------------
def puerto_galera(ctx, t):
    _sky(ctx, t, '#00b4d8', '#caf0f8', 760)
    _hills(ctx, 760, '#2d6a4f', 90, 3)
    _hills(ctx, 790, '#40916c', 50, 5, 1.0)
    _sea(ctx, 780, WALL, t, '#90e0ef', '#00b4d8')
    bangka(ctx, 300 + 20 * math.sin(t * 0.3), 900, 1.0, '#e63946')
    bangka(ctx, 760 - 15 * math.sin(t * 0.25), 980, 1.3, '#3a86ff')
    palm(ctx, 90, WALL + 40, 430, t, 1); palm(ctx, 1000, WALL + 30, 380, t, 2)
    place_sign(ctx, 'PUERTO GALERA', 'ORIENTAL MINDORO', 680, 1090, 400)
    _sand_floor(ctx)


def iglit(ctx, t):
    _sky(ctx, t, '#4cc9f0', '#e0fbfc', 820)
    _hills(ctx, 640, '#6c8ebf', 160, 3, 0.4)          # the Iglit-Baco mountains
    _hills(ctx, 760, '#7fb069', 70, 4, 1.4)
    rect(ctx, 0, 820, W, WALL - 820, '#a7c957')
    for k in range(90):                                # tall cogon grass
        x = (k * 131) % W; y = 840 + (k * 37) % int(WALL - 840)
        for d in (-8, 0, 8):
            line(ctx, x, y, x + d + 3 * math.sin(t * 1.2 + k), y - 30, 3, '#6a994e')
    tamaraw(ctx, 300, 1010, 0.9, t, 1)                 # grazing tamaraws in the distance
    tamaraw(ctx, 560, 960, 0.6, t + 1, -1)
    place_sign(ctx, 'MTS. IGLIT-BACO', 'NATURAL PARK • OCC. MINDORO', 660, 1090, 420)
    _grass_floor(ctx, '#90be6d', '#6a994e')


def mansalay(ctx, t):
    _sky(ctx, t, '#56cfe1', '#e0fbfc', 800)
    _hills(ctx, 700, '#1b4332', 120, 3, 0.2)
    _hills(ctx, 800, '#2d6a4f', 60, 5, 0.9)
    rect(ctx, 0, 880, W, WALL - 880, '#95d5b2')
    stilt_house(ctx, 230, 1060, 1.3)
    stilt_house(ctx, 560, 960, 0.85, '#ddb892', '#b08968')
    for k, x in enumerate((60, 420, 1020)):            # bamboo grove
        for j in range(3):
            line(ctx, x + j * 14, WALL, x + j * 14 + 6 * math.sin(t + j + k), 700, 8, '#80b918')
    bamboo_tube(ctx, 470, WALL + 10, 0.8)
    place_sign(ctx, 'MANSALAY', 'ORIENTAL MINDORO', 700, 1090, 360)
    _dirt_floor(ctx)


def malagos(ctx, t):
    vgrad(ctx, 0, 0, W, WALL, [(0, '#2d6a4f'), (0.5, '#40916c'), (1, '#74c69d')])
    for k in range(14):                                # rainforest canopy
        fill_ellipse(ctx, (k * 113) % W, 120 + (k * 47) % 260, 140, 90, '#1b4332' if k % 2 else '#245c3b')
    for x in (80, 1000):
        rect(ctx, x - 18, 300, 36, WALL - 300, '#5a3e2b')
    # the aviary
    ax0, ax1, ay0 = 300, 900, 560
    rect(ctx, ax0, ay0, ax1 - ax0, WALL - ay0, '#d8f3dc', 0.35)
    for i in range(ax0, ax1 + 1, 30):
        line(ctx, i, ay0, i, WALL, 1.5, '#495057', 0.6)
    for j in range(ay0, int(WALL) + 1, 30):
        line(ctx, ax0, j, ax1, j, 1.5, '#495057', 0.6)
    rect(ctx, ax0 - 10, ay0 - 10, ax1 - ax0 + 20, 14, '#495057')
    line(ctx, 470, 1000, 760, 990, 14, '#6f4518')       # perch branch
    fill_rrect(ctx, 360, 600, 300, 50, 8, '#ffffff'); text(ctx, 'PAMBANSANG IBON', 510, 625, 24, '#1b4332')
    place_sign(ctx, 'PHILIPPINE EAGLE CENTER', 'MALAGOS • DAVAO CITY', 540, 1110, 460)
    _grass_floor(ctx, '#74c69d', '#40916c')




def badjao(ctx, t):
    _sky(ctx, t, '#0096c7', '#ade8f4', 760)
    _hills(ctx, 740, '#5e8b7e', 50, 2, 0.7)            # Samal across the gulf
    _sea(ctx, 760, WALL, t)
    stilt_house(ctx, 160, 1080, 1.1, '#e9c46a', '#8d99ae', water=True)
    stilt_house(ctx, 470, 960, 0.75, '#90e0ef', '#6c757d', water=True)
    stilt_house(ctx, 960, 1060, 1.0, '#f4a261', '#8d99ae', water=True)
    line(ctx, 230, 1010, 420, 920, 8, '#8b5e34')      # bamboo footbridge between houses
    lepa(ctx, 700, 990, 0.9, t)
    place_sign(ctx, 'BADJAO VILLAGE', 'BAYBAYIN NG DAVAO', 680, 1110, 400)
    _plank_floor(ctx, '#b08968', '#7f5539')


def apo(ctx, t):
    _sky(ctx, t, '#4361ee', '#bde0fe', 900)
    poly(ctx, [(60, 980), (430, 380), (520, 340), (610, 390), (1020, 980)], '#5f7a61')      # Mt. Apo
    poly(ctx, [(430, 380), (520, 340), (610, 390), (560, 420), (500, 405), (470, 425)], '#e9ecef')
    for k in range(3):
        fill_ellipse(ctx, 520 + 20 * math.sin(t * 0.4 + k), 320 - k * 30 - (t * 6 % 30), 40 + k * 10, 14, '#ffffff', 0.5 - k * 0.12)
    _hills(ctx, 980, '#2d6a4f', 40, 6, 0.3)
    rect(ctx, 0, 1000, W, WALL - 1000, '#52b788')
    for x in range(0, W + 1, 90):                      # viewpoint fence
        rect(ctx, x, 1050, 10, 100, '#8b5e34')
    rect(ctx, 0, 1070, W, 10, '#8b5e34'); rect(ctx, 0, 1110, W, 10, '#8b5e34')
    place_sign(ctx, 'BUNDOK APO', 'DAVAO • PINAKAMATAAS SA PH', 660, 1040, 400)
    _grass_floor(ctx, '#95d5b2', '#52b788')


BG.update(puerto_galera=puerto_galera, iglit=iglit, mansalay=mansalay, malagos=malagos, badjao=badjao, apo=apo)
try:
    SET_WEATHER.update({k: 'clear' for k in ('puerto_galera', 'iglit', 'mansalay', 'malagos', 'badjao', 'apo')})
except NameError:
    pass

# ---------------- labels / visions ----------------
LABELS = {}
SLANG = {0: ('ALA EH', '= naku!', 'BATANGAS'), 1: ('MAAYONG ADLAW', '= magandang araw', 'DAVAO BISAYA'),
         3: ('KALIBUTAN', '= mundo', 'DAVAO BISAYA'), 5: ('ISOG', '= matapang', 'DAVAO BISAYA'),
         7: ('LUMAD', '= katutubo', 'DAVAO BISAYA'), 9: ('GIKULIT', '= inukit', 'DAVAO BISAYA'),
         11: ('AYAW PAGDUOL', '= huwag lumapit!', 'DAVAO BISAYA'), 13: ('MOSALOM', '= sumisid', 'DAVAO BISAYA'),
         15: ('BAHANDI', '= yaman', 'DAVAO BISAYA')}


def _vbg(ctx, a='#fefae0', b='#e9c46a'):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, a), (1, b)])


def _vb_tamaraw(ctx, t):
    _vbg(ctx, '#e0fbfc', '#a7c957')
    tamaraw(ctx, 540, VBY1 - 70, 2.4, t, 1)
    text(ctx, 'SA MINDORO LANG!', 540, VBY0 + 82, 34, '#1b4332')


def _vb_size(ctx, t):
    _vbg(ctx, '#ffffff', '#e9ecef')
    kalabaw(ctx, 340, VBY1 - 70, 1.6, 1); text(ctx, 'KALABAW', 340, VBY1 - 35, 26, '#495057')
    tamaraw(ctx, 760, VBY1 - 70, 1.5, t, -1); text(ctx, 'TAMARAW', 760, VBY1 - 35, 26, '#c1121f')
    text(ctx, 'ILANG DAAN NA LANG!', 540, VBY0 + 82, 32, '#c1121f')


def _vb_script(ctx, t):
    _vbg(ctx, '#fefae0', '#dda15e')
    for k, x in enumerate((380, 540, 700)):
        bamboo_tube(ctx, x, VBY1 - 30, 1.25)
    text(ctx, 'SINAUNANG SULAT NG MANGYAN', 540, VBY0 + 82, 28, '#3d2b1f')


def _vb_ambahan(ctx, t):
    _vbg(ctx, '#fefae0', '#dda15e')
    cy = (VBY0 + VBY1) / 2
    n = min(7, int(t * 3) % 9)
    for k in range(7):
        fill_rrect(ctx, 220 + k * 92, cy - 40, 80, 80, 12, '#ffd166' if k < n else '#ffffff')
        text(ctx, str(k + 1), 260 + k * 92, cy, 40, '#3d2b1f')
    text(ctx, 'AMBAHAN', 540, VBY0 + 82, 40, '#3d2b1f')
    text(ctx, '7 PANTIG BAWAT LINYA', 540, VBY1 - 50, 30, '#c1121f')


def _vb_eagle(ctx, t):
    _vbg(ctx, '#caf0f8', '#74c69d')
    eagle(ctx, 540, VBY1 - 40, 1.9, t, wings=1.0)
    text(ctx, 'PAMBANSANG IBON', 540, VBY0 + 82, 32, '#1b4332')


def _vb_badjao(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#90e0ef'), (0.35, '#48cae4'), (1, '#023e8a')])
    lepa(ctx, 540, VBY0 + 100, 0.7, t)
    dy = 30 * math.sin(t * 1.2)
    fill_ellipse(ctx, 420, VBY0 + 270 + dy, 14, 14, '#6b4f3a')               # diver
    line(ctx, 420, VBY0 + 284 + dy, 470, VBY0 + 300 + dy, 12, '#6b4f3a')
    line(ctx, 470, VBY0 + 300 + dy, 510, VBY0 + 290 + dy, 8, '#6b4f3a')
    for k in range(5):
        x = (600 + k * 50 + t * 40) % (VBX1 - 260) + VBX0 + 130
        fill_ellipse(ctx, x, VBY0 + 300 + k * 18, 16, 6, '#ffd166')
    text(ctx, 'MGA TAGA-DAGAT', 540, VBY1 - 40, 30, '#ffffff')


def _vb_compare(ctx, t):
    _vbg(ctx, '#ffffff', '#f1f3f5')
    cx, cy = 540, (VBY0 + VBY1) / 2
    line(ctx, cx, VBY0 + 20, cx, VBY1 - 20, 3, '#adb5bd'); line(ctx, VBX0 + 20, cy, VBX1 - 20, cy, 3, '#adb5bd')
    tamaraw(ctx, 360, cy - 40, 0.9, t, 1); text(ctx, 'TAMARAW • MINDORO', 360, cy - 20, 20, '#1b4332')
    eagle(ctx, 720, cy - 40, 0.75, t); text(ctx, 'AGILA • DAVAO', 720, cy - 20, 20, '#1b4332')
    bamboo_tube(ctx, 360, cy + 160, 0.6); text(ctx, 'MANGYAN • MINDORO', 360, cy + 180, 20, '#c1121f')
    lepa(ctx, 720, cy + 130, 0.4, t); text(ctx, 'BADJAO • DAVAO', 720, cy + 180, 20, '#c1121f')


VISION = {2: (_vb_tamaraw, 'ANG TAMARAW'), 4: (_vb_size, 'KALABAW VS TAMARAW'), 6: (_vb_script, 'SURAT MANGYAN'),
          8: (_vb_ambahan, 'ANG AMBAHAN'), 10: (_vb_eagle, 'PHILIPPINE EAGLE'), 12: (_vb_badjao, 'ANG MGA BADJAO'),
          14: (_vb_compare, 'KALIKASAN AT KULTURA')}
VSPAN = {}
OPEN_LOOP = {3: ('ILAN NA LANG ANG NATITIRA?', 860), 9: ('SUSUNOD: DAVAO!', 860)}


def _p_none(ctx, t, tg):
    pass


def _ace_eagle(ctx, t, tg, t0=None):
    """The eagle on its perch; Ace creeps toward the aviary... the eagle spreads its wings, Ace leaps back."""
    t0 = LINES[11]['start'] + 3.0 if t0 is None else t0
    k = tg - t0
    flap = min(1.0, max(0.0, (k - 3.0) * 3)) if k > 3.0 else 0.0
    eagle(ctx, 620, 990, 1.25, tg, wings=flap)
    if k < 0:
        return
    y = 1520
    if k < 3.0:
        x = 430 + k * 50; face = 1; mode = 'walk'; jump = 0
    else:
        q = min(1.0, (k - 3.0) * 1.5)
        x = 580 - q * 150; face = -1; mode = 'run' if q < 1 else 'sit'
        jump = 70 * math.sin(min(1.0, (k - 3.0) * 2.2) * PI) if k < 3.45 else 0
    draw_pet(ctx, 'ACE', x, y - jump, 0.38 * H_FRONT / 60 * 0.8, face, tg, mode)
    _pet_tag(ctx, 'ACE', x, y - jump, 0.8)
    if k > 3.0:
        text(ctx, '!', x + 30, y - 120 - jump, 64, '#e63946')


GROUPS = [
    dict(lines=[0, 1], **stage(['ANDING', 'SHI']), bg='puerto_galera', hand=(), ex='happy', props=_p_none, title='TAMARAW, MANGYAN, AGILA, BADJAO'),
    dict(lines=[2, 3, 4, 5], **stage(['ANDING', 'SHI']), bg='iglit', hand=('point',), ex='serious', props=_p_none, title='ANG TAMARAW'),
    dict(lines=[6, 7, 8, 9], **stage(['ANDING', 'SHI']), bg='mansalay', hand=(), ex='happy', props=_p_none, title='ANG MGA MANGYAN'),
    dict(lines=[10, 11], **stage(['ANDING', 'SHI']), bg='malagos', sfx=[(11, 6.2, 'gasp')], hand=('point',), ex='happy', pets=[],
         props=lambda ctx, t, tg: _ace_eagle(ctx, t, tg), title='ANG PHILIPPINE EAGLE'),
    dict(lines=[12, 13], **stage(['ANDING', 'SHI']), bg='badjao', hand=(), ex='serious', props=_p_none, title='ANG MGA BADJAO'),
    dict(lines=[14, 15], **stage(['ANDING', 'SHI']), bg='apo', hand=(), ex='happy', props=_p_none, title='ALAGAAN NATIN!'),
]
LISTEN, ADDR = auto_social(GROUPS, {0: 'happy', 1: 'happy', 4: 'worried', 5: 'worried', 11: 'shock', 14: 'happy', 15: 'happy'})
HOOK = dict(bg='malagos', people=[('ANDING', 360, 1670, H_FRONT, 'r', 'shock'), ('SHI', 760, 1670, H_FRONT, 'l', 'shock')],
            props=lambda ctx, t, tg: _ace_eagle(ctx, t, tg, t0=tg - 3.4), vision=None, vx=540,
            promise=('TAMARAW VS AGILA', 'MINDORO O DAVAO?'), rewind='SA MINDORO NAGSIMULA...', title='ACE, HUWAG!')
OUTRO = dict(cta='MINDORO', cta_sub='o DAVAO? i-comment mo!', banner='SALAMAT SA PANONOOD', title='WAKAS', comment='COMMENT', on='sa')

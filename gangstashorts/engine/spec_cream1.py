# C.R.E.A.M. - Rae's story PART 1 "Crime Side"  (exec'd inside scenes_wuskit.py; SKIT_DIR=rae-cream1)
# Dramatized; family scenes fictionalized. Brooklyn childhood -> move to Park Hill -> the benches.
from scenes_nwa import bench as _bench


def O_(**kw):
    ex = {k: kw.pop(k) for k in ('tex', 'heels', 'hood', 'hood_up', 'acc', 'fit') if k in kw}
    o = outfit(**kw)
    o.update({'tex': {}, 'acc': (), 'fit': 'baggy'})
    o.update(ex)
    return o


MOM = Person('#6b3e26', 'bun', '#0d0907', female=True, heritage='black', build=1.05, age=1)
O_MOM = O_(shirt='#e9c46a', pants='#6d597a', shoes='#3d405b', sleeves='long', fit='regular')
KRAE = Person('#6b3e26', 'short', '#0d0907', build=0.8, heritage='black')
O_KRAE = O_(shirt='#a8dadc', pants='#6c757d', shoes='#8d99ae', sleeves='long', tex={'pants': 'denim'})
TRAE = Person('#6b3e26', 'short', '#0d0907', build=0.95, heritage='black')
O_TRAE = O_(shirt='#7f5539', jacket='#1d3557', pants='#3d5a80', shoes='#f1faee', tag='POLO GOOSE', sleeves='long',
            chain='gold', fit='baggy', tex={'pants': 'denim'})
TGHOST = Person('#3d2314', 'short', '#0d0907', build=1.05, heritage='black')
O_TGHOST = O_(shirt='#e63946', pants='#222222', shoes='#ffffff', hat=('cap', '#111'), fit='baggy')
KID1 = Person('#8d5524', 'fade', '#0d0907', build=0.8, heritage='black'); O_KID1 = O_(shirt='#ffbe0b', pants='#264653', shoes='#fff')
KID2 = Person('#c68642', 'curly', '#2b1a10', female=True, build=0.8, heritage='latino'); O_KID2 = O_(shirt='#ff8fab', pants='#1d3557', shoes='#fff')
HUS = Person('#3d2314', 'short', '#0d0907', build=1.15, heritage='black'); O_HUS = O_(shirt='#111', jacket='#2b2b2b', pants='#111', shoes='#fff', chain='gold')
for _n, _p in (('MOM', (MOM, O_MOM)), ('KRAE', (KRAE, O_KRAE)), ('TRAE', (TRAE, O_TRAE)), ('TGHOST', (TGHOST, O_TGHOST))):
    CAST[_n] = _p
    ORDER.append(_n)
WIN = (620, 700, 300, 300)        # Mom's window in Park Hill (x, y, w, h)


# ------------------------------------------------------------------ backdrops
def _apt(ctx, t, night=False):
    """Small Brooklyn apartment: striped wallpaper, window with a fire escape, radiator, kitchen table, boxes."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#5c4d3c' if night else '#c9b79c'), (1, '#3d3326' if night else '#a68a64')])
    for k in range(16):
        rect(ctx, k * 72, 250, 6, 1050, '#000', 0.22)                                    # wallpaper stripes
    for (x, y, w, h) in ((230, 470, 90, 140), (760, 1010, 120, 70)):                    # peeling patches
        fill_rrect(ctx, x, y, w, h, 20, '#e9dcc4', 0.55)
    # window + fire escape
    fill_rrect(ctx, 600, 520, 300, 360, 6, '#f1faee')
    if night:
        vgrad(ctx, 615, 535, 270, 330, [(0, '#0b132b'), (1, '#1c2541')])
        a = 0.5 + 0.5 * math.sin(t * 9)
        fill_ellipse(ctx, 750, 820, 160, 60, '#d62828', 0.35 * a); fill_ellipse(ctx, 750, 820, 160, 60, '#3a86ff', 0.35 * (1 - a))
    else:
        vgrad(ctx, 615, 535, 270, 330, [(0, '#90e0ef'), (1, '#caf0f8')])
        for k in range(3):
            rect(ctx, 625 + k * 90, 700 - k * 30, 70, 165 + k * 30, '#8d99ae')
    for k in range(8):
        line(ctx, 615 + k * 38, 535, 615 + k * 38, 865, 4, '#212529')                    # fire-escape bars
    line(ctx, 615, 760, 885, 760, 6, '#212529'); line(ctx, 750, 535, 750, 865, 8, '#f1faee')
    # radiator
    fill_rrect(ctx, 610, 1120, 260, 150, 8, '#adb5bd')
    for k in range(9):
        line(ctx, 630 + k * 28, 1130, 630 + k * 28, 1260, 6, '#6c757d')
    # floorboards
    rect(ctx, 0, 1300, W, H - 1300, '#7f5539')
    for k in range(10):
        line(ctx, 0, 1300 + k * 65, W, 1300 + k * 65, 3, '#3b2a1a', 0.4)
    for k in range(12):
        line(ctx, (k * 157 + (k % 2) * 60) % W, 1300, (k * 157 + (k % 2) * 60) % W, H, 3, '#3b2a1a', 0.3)
    # kitchen table + chair, a calendar
    fill_rrect(ctx, 180, 1120, 300, 30, 6, '#bc6c25'); rect(ctx, 200, 1150, 14, 150, '#7f4f24'); rect(ctx, 446, 1150, 14, 150, '#7f4f24')
    fill_ellipse(ctx, 270, 1110, 34, 10, '#e9ecef'); fill_ellipse(ctx, 380, 1110, 34, 10, '#e9ecef')
    fill_rrect(ctx, 260, 640, 160, 190, 6, '#ffffff'); rect(ctx, 260, 640, 160, 44, RED)
    text(ctx, 'BROOKLYN', 340, 662, 22, '#ffffff'); text(ctx, '1979', 340, 750, 48, '#111')
    if night:   # packed boxes: they're leaving
        for k, (x, y) in enumerate(((180, 1200), (290, 1220), (230, 1120))):
            fill_rrect(ctx, x, y, 120, 100, 4, '#d4a373'); line(ctx, x, y + 50, x + 120, y + 50, 4, '#a47148')
        text(ctx, 'MOVING', 290, 1170, 22, '#6b4423')
    rect(ctx, 0, 0, W, H, '#000', 0.25 if night else 0.0)


def bk_apt(ctx, t):
    _apt(ctx, t)


def bk_night(ctx, t):
    _apt(ctx, t, night=True)


def ph_day(ctx, t):
    """Park Hill, Staten Island, daytime: the towers, the benches, hustlers in the back."""
    SS.projects(ctx, t, sky_kind='day', night=False, seed=5)
    rect(ctx, 0, 1300, W, H - 1300, '#9d9d9d')
    for k in range(9):
        line(ctx, 0, 1300 + k * 70, W, 1300 + k * 70, 3, '#000', 0.28)
    for k in range(10):
        line(ctx, k * 130, 1300, k * 130 - 160, H, 3, '#000', 0.22)
    _bench(ctx, 260, 1250, 300); _bench(ctx, 860, 1250, 300)
    for k, x in enumerate((780, 880, 950)):         # hustlers at the far benches, small and in the back
        draw_person(ctx, HUS, O_HUS, x, 1290, 190, 'l', t, 'stand', 'serious', phase=k * 0.4)
    text(ctx, 'PARK HILL', 540, 760, 30, '#ffd166', a=0.0)


def ph_window(ctx, t):
    ph_day(ctx, t)
    x, y, w, h = WIN
    fill_rrect(ctx, x - 16, y - 16, w + 32, h + 32, 6, '#6c757d')
    vgrad(ctx, x, y, w, h, [(0, '#495057'), (1, '#343a40')])


def window_mom(ctx, t, tg):
    """Mom leaning out of the window, shouting down (drawn inside the window frame)."""
    x, y, w, h = WIN
    ctx.save(); ctx.rectangle(x, y, w, h); ctx.clip()
    li = max([k for k, L in enumerate(LINES) if L['start'] <= tg] or [13])
    draw_person(ctx, MOM, O_MOM, x + w / 2, y + h + 210, 470, 'l' if li == 13 else 'front', t, 'point' if li == 13 else 'hips',
                'angry' if li == 13 else 'worried', phase=0.3)
    ctx.restore()
    rect(ctx, x - 20, y + h - 6, w + 40, 22, '#adb5bd')               # sill
    line(ctx, x + w / 2, y, x + w / 2, y + 40, 6, '#6c757d')


def fire_escape(ctx, t):
    """Midnight, Park Hill: brick wall, lit window, fire escape, the towers behind."""
    vgrad(ctx, 0, 0, W, H, [(0, '#03045e'), (1, '#0b132b')])
    for k in range(40):
        fill_ellipse(ctx, (k * 233) % W, 260 + (k * 97) % 500, 3, 3, '#ffffff', 0.6)
    fill_ellipse(ctx, 820, 380, 60, 60, '#f1faee', 0.9)
    rnd = random.Random(4)
    for bx in (120, 380, 700):
        rect(ctx, bx, 700, 220, 700, '#22223b')
        for r in range(12):
            for c in range(4):
                if rnd.random() < 0.4:
                    rect(ctx, bx + 18 + c * 50, 720 + r * 52, 26, 22, '#ffd166', 0.6)
    rect(ctx, 0, 1150, W, H - 1150, '#6a2c1e')
    for r in range(14):
        for c in range(10):
            rect(ctx, c * 120 + (r % 2) * 60, 1150 + r * 56, 112, 4, '#000', 0.35)
            rect(ctx, c * 120 + (r % 2) * 60, 1150 + r * 56, 4, 56, '#000', 0.35)
    rect(ctx, 0, 1680, W, 18, '#212529')                       # fire-escape platform
    for k in range(28):
        line(ctx, k * 40, 1480, k * 40, 1690, 5, '#212529')
    line(ctx, 0, 1480, W, 1480, 8, '#212529')


# ------------------------------------------------------------------ vision bubbles
def _vb_school(ctx, t):        # kids laughing at his shoes
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#ffe8a3'), (1, '#f4d58d')])
    fill_rrect(ctx, 230, 600, 360, 150, 6, '#2d6a4f'); text(ctx, 'P.S. 1979', 410, 675, 34, '#ffffff')
    rect(ctx, VBX0, 910, VBX1 - VBX0, 70, '#bc6c25')
    draw_person(ctx, KRAE, O_KRAE, 330, 965, 250, 'r', t, 'slump', 'sad', phase=0.1)
    draw_person(ctx, KID1, O_KID1, 610, 965, 250, 'l', t, 'point', 'cheer', phase=0.3)
    draw_person(ctx, KID2, O_KID2, 760, 965, 245, 'l', t, 'clap', 'cheer', phase=0.6)
    fill_ellipse(ctx, 330, 952, 40, 16, '#8d99ae'); fill_ellipse(ctx, 318, 950, 8, 6, '#111')    # the hole in the shoe
    text(ctx, 'HA HA HA', 690, 640, 40, RED)


def _vb_shots(ctx, t):         # shots outside (just flashes in the dark, nobody hurt on screen)
    _night(ctx, t)
    for k, (x, y) in enumerate(((380, 820), (610, 780), (500, 860))):
        if int(t * 6 + k) % 3 == 0:
            star(ctx, x, y, 60, 22, 8, t, '#ffd166', 0.9)
    text(ctx, 'POP! POP!', 540, 650, 56, '#ffffff')


def _vb_ferry(ctx, t):         # the Staten Island ferry: a fresh start
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#90e0ef'), (1, '#0077b6')])
    rect(ctx, VBX0, 860, VBX1 - VBX0, 120, '#023e8a')
    for k in range(6):
        line(ctx, VBX0 + k * 130 + (t * 40) % 130, 900, VBX0 + k * 130 + 60 + (t * 40) % 130, 900, 4, '#caf0f8', 0.7)
    x = 300 + (t * 30) % 200
    ctx.move_to(x - 200, 820); ctx.line_to(x + 230, 820); ctx.line_to(x + 190, 890); ctx.line_to(x - 170, 890); ctx.close_path()
    col(ctx, '#f77f00'); ctx.fill()
    fill_rrect(ctx, x - 140, 740, 280, 80, 6, '#fcbf49')
    for k in range(7):
        rect(ctx, x - 125 + k * 38, 760, 24, 26, '#023e8a')
    text(ctx, 'STATEN ISLAND', x, 860, 24, '#ffffff')


def _vb_sweater(ctx, t):       # same sweater every day
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#f1faee'), (1, '#dee2e6')])
    for k, d in enumerate(('MON', 'TUE', 'WED')):
        x = 300 + k * 240
        text(ctx, d, x, 630, 34, RED)
        draw_person(ctx, TRAE, O_TRAE, x, 965, 250, 'front', t, 'stand', 'smirk', phase=k * 0.3)


def _vb_benches(ctx, t):       # the hustlers on the benches with the paper
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#adb5bd'), (1, '#6c757d')])
    _bench(ctx, 540, 900, 380)
    for k, x in enumerate((380, 540, 700)):
        draw_person(ctx, HUS, O_HUS, x, 965, 260, 'front', t, 'stand', 'serious', phase=k * 0.4)
    for k in range(5):
        fill_rrect(ctx, 260 + k * 130, 640 + 20 * math.sin(t * 3 + k), 80, 40, 4, '#2d6a4f')
        text(ctx, '$', 300 + k * 130, 660 + 20 * math.sin(t * 3 + k), 26, '#b7e4c7')


def _vb_fiveo(ctx, t):         # Five-O rolling through
    _night(ctx, t)
    draw_car(ctx, 300 + (t * 80) % 400, 930, 360, '#f1faee', facing=1, t=t, kind='sedan', speed=1.0, sirens=True)


BG.update({'bk_apt': bk_apt, 'bk_night': bk_night, 'ph_day': ph_day, 'ph_window': ph_window, 'fire_escape': fire_escape})
LAY['kidmom'] = [(380, 1660, 330), (720, 1650, 460)]
LAY['teens'] = [(330, 1650, 430), (750, 1650, 440)]
LAY['yard'] = [(330, 1650, 430), (600, 1650, 440), (WIN[0] + WIN[2] / 2, 1000, 300)]

LABELS = {0: ('BROOKLYN, NY', 'COREY · AGE 9'), 6: ('PARK HILL, SHAOLIN', 'YEARS LATER')}
SLANG = {5: ('SHAOLIN', '= what the Wu call Staten Island'), 6: ('POLO GOOSE', '= the Polo goose-down coat'),
         7: ('SON', '= my man'), 10: ('PAPER', '= money'), 11: ('FIVE-O', '= the police'),
         14: ('C.R.E.A.M.', '= Cash Rules Everything Around Me')}
VISION = {1: (_vb_school, 'AT SCHOOL'), 4: (_vb_shots, 'OUTSIDE'), 5: (_vb_ferry, 'THE FERRY'), 8: (_vb_sweater, 'EVERY DAY'),
          10: (_vb_benches, 'THE BENCHES'), 11: (_vb_fiveo, 'EVERY HOUR')}
VSPAN = {}
OPEN_LOOP = {3: ('WILL THEY EVER GET OUT?', 640), 12: ('WHAT IS COREY ABOUT TO DO?', 1040)}
LISTEN = {0: {'KRAE': 'sad'}, 1: {'MOM': 'sad'}, 2: {'KRAE': 'sad'}, 3: {'MOM': 'sad'}, 4: {'MOM': 'worried'},
          5: {'KRAE': 'worried'}, 6: {'TRAE': 'serious'}, 7: {'TGHOST': 'smirk'}, 8: {'TRAE': 'angry'},
          9: {'TGHOST': 'shock'}, 10: {'TRAE': 'serious'}, 11: {'TRAE': 'serious'}, 12: {'TGHOST': 'worried'},
          13: {'TRAE': 'shock', 'TGHOST': 'shock'}, 14: {'TGHOST': 'serious'}}
ADDR = {0: 'KRAE', 1: 'MOM', 2: 'KRAE', 3: 'MOM', 4: 'MOM', 5: 'KRAE', 6: 'TRAE', 7: 'TGHOST', 8: 'TRAE', 9: 'TGHOST',
        10: 'TRAE', 11: 'TRAE', 12: 'TGHOST', 13: 'TRAE', 14: 'MOM'}
GROUPS = [
    dict(lines=[0, 1, 2, 3], cast=['KRAE', 'MOM'], lay='kidmom', bg='bk_apt', hand=(), ex='sad', title='CRIME SIDE'),
    dict(lines=[4, 5], cast=['KRAE', 'MOM'], lay='kidmom', bg='bk_night', hand=(), ex='worried', title='THAT NIGHT'),
    dict(lines=[6, 7, 8, 9, 10, 11, 12], cast=['TGHOST', 'TRAE'], lay='teens', bg='ph_day', hand=(), ex='serious',
         title='PARK HILL'),
    dict(lines=[13, 14], cast=['TGHOST', 'TRAE', 'MOM'], lay='yard', bg='ph_window', hand=(), ex='shock',
         custom=('MOM',), props=window_mom, title='C.R.E.A.M.'),
]
HOOK = dict(bg='fire_escape', people=[('TRAE', 540, 1700, 640, 'front', None)], vision=None, vx=540,
            promise=('FROM HAND-ME-DOWNS...', 'TO THE CRIME SIDE'), rewind='10 YEARS EARLIER...', title='MIDNIGHT')
OUTRO = dict(cta='C.R.E.A.M.', cta_sub='for PART 2', banner='TO BE CONTINUED...', title='PART 2 NEXT')

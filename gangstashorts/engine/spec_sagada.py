# ANDINGTV DOKUMENTARYO - "Ang Hanging Coffins ng Sagada"
# Duo episode: KUYA ELGIN (Mountain Province) explains FIRST in Ilocano, then ANDING follows in Tagalog (Batangas).
# Elgin calls Anding "Andro"; Anding calls him "Kuya Elgin". A new Sagada place every transition. Respectful tone:
# the hanging coffins are a sacred Igorot (Applai / Kankanaey) burial tradition - no jokes at the burial sites.
PET_SEED = 23
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_mm_common.py')).read())
exec(open(os.path.join(_HERE, 'pinoy_cast.py')).read())
use_iconic('ELGIN', 'ANDING')
for _n in ('ELGIN', 'ANDING'):
    CAST[_n] = ICONIC[_n]
exec(open(os.path.join(_HERE, 'pets.py')).read())
H_FRONT = 430          # cuter + a little bigger hosts (with HEAD=2.8, BLUSH=0.38)


# ---------------- shared drawing ----------------
def _sky(ctx, t, c0='#5aa9e6', c1='#dff3ff', y1=900):
    vgrad(ctx, 0, 0, W, y1, [(0, c0), (1, c1)])
    for k, (cx, cy) in enumerate(((180, 170), (680, 120), (960, 240))):
        x = (cx + t * 4 + k * 40) % (W + 300) - 150
        for dx, r in ((-40, 34), (0, 48), (45, 36)):
            fill_ellipse(ctx, x + dx, cy, r, r * 0.6, '#ffffff', 0.9)


def _ridge(ctx, y, c, amp=80, n=3, ph=0.0):
    pts = [(0, H)]
    for i in range(0, W + 41, 40):
        pts.append((i, y - amp * (0.55 + 0.45 * math.sin(i / W * n * PI + ph)) - 18 * math.sin(i / 37.0 + ph)))
    pts.append((W, H))
    poly(ctx, pts, c)


def place_sign(ctx, name, sub, x=800, y=1010, wdt=440):
    """Wooden place sign on two posts (the place card of each scene)."""
    rect(ctx, x - wdt * 0.36, y, 12, 150, '#6f4518'); rect(ctx, x + wdt * 0.36 - 12, y, 12, 150, '#6f4518')
    fill_rrect(ctx, x - wdt / 2, y - 92, wdt, 104, 10, '#5a3e2b')
    fill_rrect(ctx, x - wdt / 2 + 6, y - 86, wdt - 12, 92, 8, '#f4e1c1')
    text(ctx, name, x, y - 52, 30 if len(name) < 20 else 24, '#3d2b1f')
    text(ctx, sub, x, y - 16, 20, '#c1121f')


def _pine_floor(ctx):
    rect(ctx, 0, WALL, W, H - WALL, '#8a9a5b')
    for k in range(60):
        x = (k * 157) % W; y = WALL + 20 + (k * 89) % (H - WALL - 20)
        line(ctx, x, y, x + 10, y - 4, 2, '#6b4f2a', 0.7)      # fallen pine needles
        fill_ellipse(ctx, (x * 7) % W, y + 30, 5, 3, '#7a5c3e', 0.6)


def _rock_floor(ctx):
    rect(ctx, 0, WALL, W, H - WALL, '#a5a58d')
    for k in range(40):
        fill_ellipse(ctx, (k * 173) % W, WALL + 20 + (k * 97) % (H - WALL - 20), 14, 6, '#8d8d76')


def pine(ctx, x, y, h, t=0.0, k=0):
    """Benguet pine: straight trunk, layered dark crowns."""
    sway = 4 * math.sin(t * 0.8 + k)
    rect(ctx, x - 7, y - h * 0.35, 14, h * 0.35, '#6b4423')
    for j in range(5):
        yy = y - h * 0.3 - j * h * 0.14
        ww = h * (0.26 - j * 0.04)
        poly(ctx, [(x - ww + sway * j * 0.3, yy), (x + sway * j * 0.3, yy - h * 0.2), (x + ww + sway * j * 0.3, yy)],
             '#1f4d3a' if j % 2 else '#2d6a4f')


def cliff(ctx, x0, x1, ytop, ybot, c='#cfc8b8'):
    """Limestone cliff face with cracks."""
    pts = [(x0, ybot), (x0 + 20, ytop + 60), (x0 + (x1 - x0) * 0.3, ytop), (x0 + (x1 - x0) * 0.7, ytop + 30),
           (x1 - 10, ytop + 10), (x1, ybot)]
    poly(ctx, pts, c)
    for k in range(9):
        cx = x0 + 40 + (k * 97) % max(1, (x1 - x0 - 80))
        cy = ytop + 80 + (k * 61) % max(1, int(ybot - ytop - 120))
        line(ctx, cx, cy, cx + 14, cy + 50, 3, shade(c, 0.78), 0.8)
        line(ctx, cx + 14, cy + 50, cx + 4, cy + 90, 2, shade(c, 0.78), 0.8)
    for k in range(6):                                  # moss / ferns clinging to the rock
        fill_ellipse(ctx, x0 + 30 + (k * 131) % max(1, (x1 - x0 - 60)), ytop + 40 + (k * 83) % max(1, int(ybot - ytop - 80)),
                     22, 10, '#6a994e', 0.8)


def coffin(ctx, x, y, s=1.0, ang=0.0, c='#7f5539'):
    """A wooden coffin (hollowed log style) resting on beams driven into the rock face."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(ang)
    for bx in (-30, 30):                                   # beam ends sticking out of the cliff
        fill_rrect(ctx, (bx - 6) * s, 14 * s, 12 * s, 12 * s, 2 * s, '#3b2a1a')
        line(ctx, bx * s, 26 * s, bx * s + 6 * s, 32 * s, 2 * s, '#2a1d12', 0.6)
    # body: long box, slightly tapered toward the foot
    poly(ctx, [(-46 * s, -14 * s), (44 * s, -10 * s), (44 * s, 16 * s), (-46 * s, 18 * s)], OUTLINE)
    poly(ctx, [(-44 * s, -12 * s), (42 * s, -8 * s), (42 * s, 14 * s), (-44 * s, 16 * s)], c)
    # pitched lid
    poly(ctx, [(-46 * s, -12 * s), (-38 * s, -24 * s), (38 * s, -20 * s), (44 * s, -8 * s)], shade(c, 1.22))
    line(ctx, -38 * s, -24 * s, 38 * s, -20 * s, 1.6 * s, shade(c, 0.6))
    # end caps + wood grain + rope tie
    rect(ctx, -46 * s, -12 * s, 6 * s, 30 * s, shade(c, 0.75)); rect(ctx, 38 * s, -9 * s, 6 * s, 25 * s, shade(c, 0.75))
    for gy in (-2, 6):
        line(ctx, -36 * s, gy * s, 34 * s, gy * s + 2 * s, 1.0 * s, shade(c, 0.68), 0.7)
    line(ctx, -14 * s, -22 * s, -14 * s, 16 * s, 2.2 * s, '#c9a96e'); line(ctx, 16 * s, -21 * s, 16 * s, 15 * s, 2.2 * s, '#c9a96e')
    ctx.restore()


def church(ctx, x, y, s=1.0):
    """Stone church with a bell tower (Sagada's old stone church)."""
    rect(ctx, x - 120 * s, y - 170 * s, 240 * s, 170 * s, '#bfb5a3')
    for j in range(6):
        for i in range(8):
            rect(ctx, x - 118 * s + i * 30 * s + (15 * s if j % 2 else 0), y - 168 * s + j * 28 * s, 26 * s, 24 * s, '#b0a592', 0.6)
    poly(ctx, [(x - 135 * s, y - 170 * s), (x, y - 250 * s), (x + 135 * s, y - 170 * s)], '#6d4c41')
    rect(ctx, x + 70 * s, y - 300 * s, 60 * s, 300 * s, '#b3a894')
    poly(ctx, [(x + 62 * s, y - 300 * s), (x + 100 * s, y - 350 * s), (x + 138 * s, y - 300 * s)], '#6d4c41')
    rect(ctx, x + 97 * s, y - 392 * s, 6 * s, 44 * s, '#3d2b1f'); rect(ctx, x + 86 * s, y - 380 * s, 28 * s, 6 * s, '#3d2b1f')
    fill_rrect(ctx, x - 26 * s, y - 90 * s, 52 * s, 90 * s, 24 * s, '#5a3e2b')
    fill_ellipse(ctx, x + 100 * s, y - 250 * s, 14 * s, 14 * s, '#3d2b1f')


def cave_mouth(ctx, x, y, w, h):
    fill_ellipse(ctx, x, y, w * 0.62, h * 0.6, '#8d8d76')
    fill_ellipse(ctx, x, y + h * 0.05, w * 0.5, h * 0.5, '#1b1b1b')
    vgrad(ctx, x - w * 0.5, y + h * 0.1, w, h * 0.45, [(0, '#1b1b1b'), (1, '#3a3530')])


def stacked_coffins(ctx, x, y, s=1.0, rows=3):
    cols = ('#7f5539', '#6f4518', '#8b5e34', '#5e3c25')
    for j in range(rows):
        for i in range(4 - j % 2):
            coffin(ctx, x - 120 * s + i * 82 * s + (40 * s if j % 2 else 0), y - j * 30 * s, 0.95 * s, 0.0, cols[(i + j) % 4])


def dapay(ctx, x, y, s=1.0, t=0.0):
    """Dap-ay: a stone-paved circle with stone seats and a fire pit, beside a grass-roofed house."""
    fill_ellipse(ctx, x, y, 300 * s, 70 * s, '#9c9c86')
    for k in range(12):
        a = k * 2 * PI / 12
        fill_ellipse(ctx, x + math.cos(a) * 260 * s, y + math.sin(a) * 58 * s, 30 * s, 14 * s, '#7d7d69')
    fill_ellipse(ctx, x, y, 46 * s, 14 * s, '#3a2a1e')
    for k in range(3):
        fl = 1 + 0.15 * math.sin(t * 9 + k)
        poly(ctx, [(x - 22 * s + k * 16 * s, y), (x - 14 * s + k * 16 * s, y - 50 * s * fl), (x - 6 * s + k * 16 * s, y)],
             ('#f77f00', '#fcbf49', '#d62828')[k])


def grass_house(ctx, x, y, s=1.0):
    for d in (-60, 60):
        rect(ctx, x + d * s - 6 * s, y - 60 * s, 12 * s, 60 * s, '#5a3e2b')
    rect(ctx, x - 80 * s, y - 130 * s, 160 * s, 72 * s, '#8b5e34')
    poly(ctx, [(x - 120 * s, y - 120 * s), (x, y - 250 * s), (x + 120 * s, y - 120 * s)], '#c9a227')
    for j in range(8):
        line(ctx, x - 110 * s + j * 30 * s, y - 122 * s, x - 10 * s + j * 4 * s, y - 240 * s, 2, '#a68a1f', 0.6)


def cloud_sea(ctx, y, t, a=1.0):
    for k in range(9):
        x = (k * 150 + t * 10) % (W + 300) - 150
        fill_ellipse(ctx, x, y + (k % 3) * 18, 170, 46, '#ffffff', 0.92 * a)
    rect(ctx, 0, y + 30, W, 120, '#f8f9fa', 0.95 * a)


# ---------------- the places (a new Sagada place every transition) ----------------
def sagada_town(ctx, t):
    _sky(ctx, t, '#4ea8de', '#e3f2fd', 820)
    _ridge(ctx, 700, '#5c7a6b', 140, 3, 0.3)
    _ridge(ctx, 800, '#40695a', 70, 5, 1.1)
    rect(ctx, 0, 860, W, WALL - 860, '#6b8f71')
    church(ctx, 330, 1010, 0.95)
    for k, (x, h) in enumerate(((60, 420), (580, 360), (1030, 440), (900, 330))):
        pine(ctx, x, WALL + 10, h, t, k)
    place_sign(ctx, 'SAGADA', 'MOUNTAIN PROVINCE', 760, 1090, 360)
    _pine_floor(ctx)


def echo_valley(ctx, t):
    _sky(ctx, t, '#6fb1e8', '#e8f4fd', 700)
    _ridge(ctx, 560, '#6c8a7b', 120, 2, 0.6)
    cliff(ctx, 140, 1000, 300, WALL, '#d6cfbf')
    for k, (x, y, a) in enumerate(((330, 520, -0.05), (450, 560, 0.04), (600, 500, 0.0), (720, 600, -0.06),
                                     (520, 690, 0.05), (820, 470, 0.03))):
        coffin(ctx, x, y, 1.0, a, ('#7f5539', '#6f4518', '#8b5e34')[k % 3])
    pine(ctx, 60, WALL + 10, 460, t, 1); pine(ctx, 1040, WALL + 10, 420, t, 2)
    place_sign(ctx, 'ECHO VALLEY', 'HANGING COFFINS • SAGADA', 700, 1100, 420)
    _rock_floor(ctx)


def sugong(ctx, t):
    _sky(ctx, t, '#4cc9f0', '#e0fbfc', 760)
    _ridge(ctx, 640, '#4f6d5e', 150, 3, 1.4)
    cliff(ctx, 520, 1080, 360, WALL, '#c9c2b0')
    for k, (x, y, a) in enumerate(((700, 560, 0.05), (820, 600, -0.04), (930, 540, 0.02), (780, 700, 0.0))):
        coffin(ctx, x, y, 0.95, a, ('#6f4518', '#8b5e34')[k % 2])
    for k, x in enumerate((90, 250, 420)):
        pine(ctx, x, WALL + 10, 380 + 40 * (k % 2), t, k + 3)
    line(ctx, 0, 1060, 520, 1020, 6, '#8b5e34')            # trail railing
    place_sign(ctx, 'SUGONG', 'HANGING COFFINS • SAGADA', 300, 1090, 380)
    _pine_floor(ctx)


def lumiang(ctx, t):
    vgrad(ctx, 0, 0, W, WALL, [(0, '#3d5a50'), (0.5, '#5f7a6e'), (1, '#8da397')])
    for k in range(10):
        fill_ellipse(ctx, (k * 131) % W, 120 + (k * 53) % 240, 150, 80, '#2d4a3e' if k % 2 else '#355848')
    cave_mouth(ctx, 540, 820, 760, 620)
    stacked_coffins(ctx, 540, 960, 1.05, 4)
    pine(ctx, 50, WALL + 10, 420, t, 4); pine(ctx, 1040, WALL + 10, 400, t, 5)
    place_sign(ctx, 'LUMIANG BURIAL CAVE', 'SAGADA', 540, 1120, 440)
    _rock_floor(ctx)


def dapay_set(ctx, t):
    _sky(ctx, t, '#5e9fd6', '#e9f5ff', 780)
    _ridge(ctx, 720, '#53705f', 110, 3, 2.0)
    rect(ctx, 0, 820, W, WALL - 820, '#7b9e74')
    grass_house(ctx, 210, 1000, 1.0)
    grass_house(ctx, 880, 960, 0.75)
    dapay(ctx, 560, 1060, 0.9, t)
    pine(ctx, 1040, WALL + 10, 380, t, 6)
    place_sign(ctx, 'DAP-AY', 'TIPUNAN NG MGA NAKATATANDA', 760, 1110, 420)
    _rock_floor(ctx)


def trail(ctx, t):
    _sky(ctx, t, '#6aa6d8', '#eef6fc', 760)
    _ridge(ctx, 640, '#5b7869', 130, 2, 0.9)
    cliff(ctx, 0, 460, 380, WALL, '#d2cbbb')
    coffin(ctx, 200, 600, 0.9, 0.04); coffin(ctx, 320, 650, 0.9, -0.03)
    for k, x in enumerate((620, 800, 1000)):
        pine(ctx, x, WALL + 10, 360 + 50 * (k % 2), t, k + 7)
    # respect sign
    rect(ctx, 760, 900, 10, 160, '#5a3e2b')
    fill_rrect(ctx, 600, 800, 330, 120, 10, '#fefae0'); fill_rrect(ctx, 600, 800, 330, 26, 10, '#c1121f')
    text(ctx, 'PAALALA', 765, 813, 18, '#ffffff')
    text(ctx, 'IGALANG ANG LUGAR', 765, 852, 22, '#3d2b1f'); text(ctx, 'HUWAG HAWAKAN', 765, 886, 22, '#c1121f')
    place_sign(ctx, 'ECHO VALLEY TRAIL', 'SAGADA', 300, 1110, 380)
    _pine_floor(ctx)


def kiltepan(ctx, t):
    vgrad(ctx, 0, 0, W, 900, [(0, '#ff9e6d'), (0.45, '#ffd29d'), (1, '#fff1d6')])
    fill_ellipse(ctx, 760, 560, 70, 70, '#ffbe0b')
    fill_ellipse(ctx, 760, 560, 110, 110, '#ffd166', 0.3)
    poly(ctx, [(0, 640), (180, 520), (330, 600), (520, 470), (700, 610), (880, 500), (1080, 620), (1080, 760), (0, 760)], '#6d7f8c')
    cloud_sea(ctx, 700, t)
    _ridge(ctx, 960, '#3f5a4c', 90, 2, 0.2)
    rect(ctx, 0, 960, W, WALL - 960, '#4f6f5c')
    pine(ctx, 80, WALL + 10, 420, t, 9); pine(ctx, 1020, WALL + 10, 380, t, 10)
    place_sign(ctx, 'KILTEPAN VIEWPOINT', 'DAGAT NG ULAP • SAGADA', 560, 1110, 440)
    _pine_floor(ctx)


BG.update(sagada_town=sagada_town, echo_valley=echo_valley, sugong=sugong, lumiang=lumiang, dapay_set=dapay_set,
          trail=trail, kiltepan=kiltepan)
LABELS = {}
SLANG = {0: ('NAIMBAG NGA ALDAW', '= magandang araw', 'ILOCANO'), 1: ('ALA EH', '= naku!', 'BATANGAS'),
         2: ('LUNGON', '= kabaong', 'ILOCANO'), 4: ('KAPUONAN', '= mga ninuno', 'ILOCANO'),
         6: ('LALLAKAY', '= matatanda', 'ILOCANO'), 8: ('GASUT A TAWEN', '= daang taon', 'ILOCANO'),
         10: ('PAGTITIPUNAN', '= tipunan', 'ILOCANO'), 12: ('SAAN A SAGIDEN', '= huwag hawakan', 'ILOCANO'),
         14: ('BAYBAY TI ULEP', '= dagat ng ulap', 'ILOCANO')}


# ---------------- vision boards (vivid, detailed) ----------------
def _vbg(ctx, a='#fefae0', b='#e9c46a'):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, a), (1, b)])


def _vclip(ctx):
    ctx.save(); ctx.rectangle(VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0); ctx.clip()


def _vtitle(ctx, s, y=None, size=34, c='#ffffff', o='#1b1b1b'):
    text(ctx, s, 540, VBY0 + 92 if y is None else y, size, c, outline=o, ow=7)


def _rays(ctx, x, y, n, r, c, a, t, spin=0.05):
    for k in range(n):
        an = k * 2 * PI / n + t * spin
        poly(ctx, [(x, y), (x + math.cos(an - 0.07) * r, y + math.sin(an - 0.07) * r),
                   (x + math.cos(an + 0.07) * r, y + math.sin(an + 0.07) * r)], c, a)


def _birds(ctx, t, n=4, y0=None):
    y0 = VBY0 + 140 if y0 is None else y0
    for k in range(n):
        x = VBX0 + ((k * 170 + t * 45) % (VBX1 - VBX0))
        y = y0 + k * 18 + 6 * math.sin(t * 2 + k)
        f = 8 * math.sin(t * 8 + k)
        line(ctx, x - 14, y - f, x, y, 3, '#2b2d42'); line(ctx, x, y, x + 14, y - f, 3, '#2b2d42')


def _mist(ctx, y, t, a=0.55):
    for k in range(7):
        x = VBX0 + ((k * 130 + t * 12) % (VBX1 - VBX0 + 200)) - 100
        fill_ellipse(ctx, x, y + (k % 2) * 14, 120, 26, '#ffffff', a)


def _vb_cliff(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#3a86ff'), (0.55, '#a9d6ff'), (1, '#e8f4fd')])
    radial_glow(ctx, 820, VBY0 + 120, 160, '#fff3b0', 0.7)
    fill_ellipse(ctx, 820, VBY0 + 120, 34, 34, '#ffe066')
    poly(ctx, [(VBX0, VBY1), (VBX0, VBY0 + 260), (300, VBY0 + 220), (420, VBY0 + 270), (560, VBY0 + 230), (VBX1, VBY0 + 280), (VBX1, VBY1)], '#7d9b8a')
    _mist(ctx, VBY0 + 290, t)
    # big limestone cliff with light + shadow faces
    poly(ctx, [(260, VBY1), (300, VBY0 + 170), (420, VBY0 + 130), (600, VBY0 + 150), (760, VBY0 + 120), (830, VBY1)], '#e3dccb')
    poly(ctx, [(600, VBY0 + 150), (760, VBY0 + 120), (830, VBY1), (640, VBY1)], '#c4bba6')
    for k in range(10):
        cx = 320 + (k * 53) % 460; cy = VBY0 + 190 + (k * 37) % 190
        line(ctx, cx, cy, cx + 10, cy + 40, 2.5, '#a99f88'); line(ctx, cx + 10, cy + 40, cx + 2, cy + 70, 2, '#a99f88')
    for k in range(8):
        fill_ellipse(ctx, 330 + (k * 67) % 440, VBY0 + 160 + (k * 51) % 220, 16, 7, '#55a630')
        line(ctx, 330 + (k * 67) % 440, VBY0 + 166 + (k * 51) % 220, 326 + (k * 67) % 440, VBY0 + 196 + (k * 51) % 220, 2, '#38702a')
    for k, (x, y, a, c) in enumerate(((400, VBY0 + 230, -0.04, '#8b5e34'), (520, VBY0 + 270, 0.05, '#6f4518'),
                                       (650, VBY0 + 215, 0.0, '#7f5539'), (720, VBY0 + 300, -0.05, '#5e3c25'), (470, VBY0 + 340, 0.03, '#8b5e34'))):
        coffin(ctx, x, y, 1.05, a, c)
    pine(ctx, 215, VBY1 + 10, 300, t, 1); pine(ctx, 880, VBY1 + 10, 260, t, 2)
    _birds(ctx, t, 3, VBY0 + 170)
    _vtitle(ctx, 'NAKABITIN SA BANGIN', c='#ffd166')
    ctx.restore()


def _vb_sky(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#1d3557'), (0.45, '#457b9d'), (1, '#f1faee')])
    _rays(ctx, 540, VBY0 + 40, 18, 560, '#fff3b0', 0.16, t)
    radial_glow(ctx, 540, VBY0 + 40, 220, '#fff3b0', 0.8)
    for k in range(5):                                    # soft clouds
        fill_ellipse(ctx, VBX0 + 80 + k * 160 + 10 * math.sin(t + k), VBY0 + 170 + (k % 2) * 20, 90, 26, '#ffffff', 0.75)
    poly(ctx, [(380, VBY1), (420, VBY0 + 230), (540, VBY0 + 200), (660, VBY0 + 240), (700, VBY1)], '#e3dccb')
    poly(ctx, [(540, VBY0 + 200), (660, VBY0 + 240), (700, VBY1), (580, VBY1)], '#c4bba6')
    coffin(ctx, 540, VBY0 + 260, 1.25, 0.02, '#7f5539')
    for k in range(7):                                    # rising spirit lights
        q = (t * 0.35 + k / 7.0) % 1.0
        x = 540 + 120 * math.sin(k * 1.7 + t * 0.6)
        y = VBY0 + 250 - q * 220
        radial_glow(ctx, x, y, 26, '#fff3b0', 0.7 * (1 - q))
        fill_ellipse(ctx, x, y, 6, 6, '#ffffff', 1 - q)
    for k in range(3):                                    # upward arrows
        q = (t * 0.6 + k / 3) % 1.0
        y = VBY0 + 330 - q * 160
        poly(ctx, [(800, y), (830, y - 40), (860, y)], '#ffbe0b', 1 - q); rect(ctx, 820, y, 20, 26, '#ffbe0b', 1 - q)
        poly(ctx, [(220, y), (250, y - 40), (280, y)], '#ffbe0b', 1 - q); rect(ctx, 240, y, 20, 26, '#ffbe0b', 1 - q)
    _vtitle(ctx, 'MAS MALAPIT SA LANGIT', c='#ffd166')
    text(ctx, 'AT SA ESPIRITU NG MGA NINUNO', 540, VBY1 - 34, 24, '#ffffff', outline='#1d3557', ow=6)
    ctx.restore()


def _vb_carve(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#ffe8c2'), (1, '#c98a4b')])
    for k in range(9):                                    # wooden workshop wall planks
        rect(ctx, VBX0 + k * 82, VBY0, 78, VBY1 - VBY0, '#b07d4f' if k % 2 else '#a5713f', 0.35)
    rect(ctx, VBX0, VBY1 - 70, VBX1 - VBX0, 70, '#8b5e34')
    # half-carved log becoming a coffin
    fill_rrect(ctx, 330, VBY0 + 190, 420, 110, 30, '#9c6644')
    fill_rrect(ctx, 360, VBY0 + 205, 360, 50, 20, '#5e3c25')            # hollowed inside
    for k in range(6):
        line(ctx, 350 + k * 70, VBY0 + 270, 380 + k * 70, VBY0 + 290, 2, '#7f4f24', 0.8)
    fill_ellipse(ctx, 330, VBY0 + 245, 26, 55, '#c08552'); ellipse(ctx, 330, VBY0 + 245, 26, 55); ctx.set_line_width(3); col(ctx, '#7f4f24'); ctx.stroke()
    for r in (10, 18, 26):
        ellipse(ctx, 330, VBY0 + 245, r * 0.6, r * 1.6); ctx.set_line_width(1.5); col(ctx, '#7f4f24', 0.6); ctx.stroke()
    # an adze chopping (animated) + flying chips
    sw = 0.6 * math.sin(t * 6)
    ctx.save(); ctx.translate(640, VBY0 + 170); ctx.rotate(-0.6 + sw)
    rect(ctx, -5, -80, 10, 90, '#6b4423'); fill_rrect(ctx, -26, -96, 40, 20, 4, '#adb5bd')
    ctx.restore()
    for k in range(7):
        q = (t * 1.5 + k / 7) % 1.0
        x = 620 + (k - 3) * 30 * q; y = VBY0 + 190 - 80 * q + 120 * q * q
        poly(ctx, [(x, y), (x + 10, y + 3), (x + 4, y + 8)], '#f4d58d', 1 - q)
    # protected from animals and flood
    for k, (lbl, x) in enumerate((('HAYOP', 340), ('BAHA', 740))):
        fill_rrect(ctx, x - 125, VBY1 - 62, 250, 52, 14, '#ffffff')
        x = x - 20
        star(ctx, x - 68, VBY1 - 36, 15, 15, 6, 0, '#2a9d8f')
        line(ctx, x - 76, VBY1 - 36, x - 70, VBY1 - 29, 4, '#ffffff'); line(ctx, x - 70, VBY1 - 29, x - 58, VBY1 - 44, 4, '#ffffff')
        text(ctx, 'LIGTAS SA ' + lbl, x + 44, VBY1 - 36, 20, '#1b4332')
    _vtitle(ctx, 'SARILING KABAONG', c='#ffffff', o='#5e3c25')
    ctx.restore()


def _vb_stack(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#2b2522'), (1, '#0f0d0c')])
    for k in range(16):                                   # rock texture
        fill_ellipse(ctx, VBX0 + (k * 97) % (VBX1 - VBX0), VBY0 + (k * 61) % (VBY1 - VBY0), 60, 30, '#3a332e', 0.7)
    # light shaft from the cave opening
    poly(ctx, [(640, VBY0), (760, VBY0), (700, VBY1), (420, VBY1)], '#fff3b0', 0.13)
    poly(ctx, [(670, VBY0), (730, VBY0), (640, VBY1), (500, VBY1)], '#fff3b0', 0.12)
    for k in range(14):                                   # dust in the light
        q = (t * 0.15 + k / 14) % 1.0
        fill_ellipse(ctx, 560 + 60 * math.sin(k * 2.1 + t * 0.5), VBY0 + q * (VBY1 - VBY0), 2.2, 2.2, '#fff3b0', 0.8)
    # torch glow
    radial_glow(ctx, 250, VBY0 + 180, 120, '#f77f00', 0.55 + 0.1 * math.sin(t * 9))
    rect(ctx, 246, VBY0 + 180, 8, 60, '#6b4423')
    poly(ctx, [(240, VBY0 + 182), (250, VBY0 + 140 - 8 * math.sin(t * 11)), (260, VBY0 + 182)], '#fcbf49')
    stacked_coffins(ctx, 560, VBY1 - 50, 1.25, 5)
    _vtitle(ctx, 'DAAN-DAANG TAON NA!', c='#ffd166')
    ctx.restore()


def _vb_dapay(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#4ea8de'), (0.55, '#cfe8ff'), (1, '#9fbf8f')])
    _ridge_vb = [(VBX0, VBY0 + 250), (300, VBY0 + 190), (450, VBY0 + 230), (640, VBY0 + 170), (VBX1, VBY0 + 240), (VBX1, VBY1), (VBX0, VBY1)]
    poly(ctx, _ridge_vb, '#5c7a6b')
    rect(ctx, VBX0, VBY0 + 270, VBX1 - VBX0, VBY1 - VBY0 - 270, '#86a873')
    grass_house(ctx, 270, VBY0 + 300, 0.6); grass_house(ctx, 820, VBY0 + 290, 0.5)
    pine(ctx, 190, VBY0 + 310, 200, t, 2); pine(ctx, 900, VBY0 + 300, 180, t, 3)
    dapay(ctx, 540, VBY1 - 70, 0.85, t)
    for k in range(6):                                    # smoke curling up from the fire
        q = (t * 0.4 + k / 6) % 1.0
        fill_ellipse(ctx, 540 + 30 * math.sin(q * 6 + k), VBY1 - 120 - q * 200, 16 + q * 26, 12 + q * 18, '#e9ecef', 0.55 * (1 - q))
    _vtitle(ctx, 'ANG DAP-AY', c='#ffd166')
    text(ctx, 'RITWAL • TRADISYON • PAGPAPASYA', 540, VBY0 + 136, 22, '#ffffff', outline='#1b1b1b', ow=5)
    ctx.restore()


def _vb_respect(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#fff1f1'), (1, '#ffd6d6')])
    poly(ctx, [(VBX0, VBY1), (VBX0 + 60, VBY0 + 140), (420, VBY0 + 120), (500, VBY1)], '#e3dccb')
    coffin(ctx, 330, VBY0 + 230, 1.2, 0.03); coffin(ctx, 300, VBY0 + 330, 1.0, -0.04, '#6f4518')
    # big stop sign
    cx, cy = 700, VBY0 + 270
    pts = [(cx + 120 * math.cos(PI / 8 + k * PI / 4), cy + 120 * math.sin(PI / 8 + k * PI / 4)) for k in range(8)]
    poly(ctx, pts, '#ffffff'); pts2 = [(cx + 108 * math.cos(PI / 8 + k * PI / 4), cy + 108 * math.sin(PI / 8 + k * PI / 4)) for k in range(8)]
    poly(ctx, pts2, '#c1121f')
    fill_rrect(ctx, cx - 26, cy - 58, 52, 70, 22, '#ffd7b5')                       # an open palm (stop)
    for k in range(4):
        fill_rrect(ctx, cx - 26 + k * 13, cy - 92 + abs(k - 1.5) * 6, 11, 44, 5, '#ffd7b5')
    fill_rrect(ctx, cx + 22, cy - 46, 12, 34, 5, '#ffd7b5')
    text(ctx, 'HUWAG', cx, cy + 40, 22, '#ffffff'); text(ctx, 'HAWAKAN', cx, cy + 66, 22, '#ffffff')
    # gentle pulse + praying hands icons
    radial_glow(ctx, cx, cy, 150 + 8 * math.sin(t * 3), '#ff4d6d', 0.18)
    for k, x in enumerate((300, 530)):
        fill_rrect(ctx, x - 105, VBY1 - 58, 210, 44, 12, '#ffffff')
        text(ctx, ('IGALANG', 'SUMUNOD SA GABAY')[k], x, VBY1 - 36, 18 if k else 22, '#c1121f')
    _vtitle(ctx, 'SAGRADONG LUGAR', c='#ffffff', o='#9d0208')
    ctx.restore()


def _vb_clouds(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#5a189a'), (0.3, '#ff6d00'), (0.6, '#ffb703'), (1, '#fff1d6')])
    _rays(ctx, 700, VBY0 + 230, 16, 520, '#fff3b0', 0.14, t, 0.03)
    radial_glow(ctx, 700, VBY0 + 230, 180, '#ffe066', 0.8)
    fill_ellipse(ctx, 700, VBY0 + 230, 46, 46, '#ffd60a')
    poly(ctx, [(VBX0, VBY0 + 300), (300, VBY0 + 200), (420, VBY0 + 260), (560, VBY0 + 180), (780, VBY0 + 270), (VBX1, VBY0 + 220), (VBX1, VBY1), (VBX0, VBY1)], '#6d597a')
    poly(ctx, [(VBX0, VBY0 + 320), (260, VBY0 + 270), (480, VBY0 + 300), (700, VBY0 + 250), (VBX1, VBY0 + 300), (VBX1, VBY1), (VBX0, VBY1)], '#8e7dbe', 0.9)
    for layer, (yy, sp, a) in enumerate(((VBY0 + 300, 10, 0.85), (VBY0 + 330, 18, 0.95), (VBY0 + 360, 26, 1.0))):
        for k in range(8):
            x = VBX0 + ((k * 120 + t * sp + layer * 50) % (VBX1 - VBX0 + 240)) - 120
            fill_ellipse(ctx, x, yy + (k % 2) * 10, 110, 30, '#ffffff', a)
            fill_ellipse(ctx, x + 10, yy - 10 + (k % 2) * 10, 60, 22, '#fff4e6', a)
    rect(ctx, VBX0, VBY0 + 370, VBX1 - VBX0, VBY1 - VBY0 - 370, '#ffffff')
    for x in (215, 870):                                  # foreground pine silhouettes
        pine(ctx, x, VBY1 + 20, 230, t, 4)
    _birds(ctx, t, 3, VBY0 + 150)
    _vtitle(ctx, 'DAGAT NG ULAP', c='#ffffff', o='#7f2704')
    ctx.restore()


VISION = {2: (_vb_cliff, 'HANGING COFFINS'), 4: (_vb_sky, 'BAKIT NAKATAAS?'), 6: (_vb_carve, 'GAWA NG MATATANDA'),
          8: (_vb_stack, 'LUMIANG BURIAL CAVE'), 10: (_vb_dapay, 'ANG DAP-AY'), 12: (_vb_respect, 'PAALALA'),
          14: (_vb_clouds, 'KILTEPAN')}
VSPAN = {}
OPEN_LOOP = {3: ('BAKIT NAKASABIT SA BANGIN?', 860), 9: ('SUSUNOD: ANG DAP-AY', 860)}


def _p_none(ctx, t, tg):
    pass


GROUPS = [
    dict(lines=[0, 1], **stage(['ELGIN', 'ANDING']), bg='sagada_town', hand=(), ex='happy', props=_p_none, title='ANG HANGING COFFINS NG SAGADA'),
    dict(lines=[2, 3], **stage(['ELGIN', 'ANDING']), bg='echo_valley', hand=('point',), ex='shock', props=_p_none, title='ECHO VALLEY'),
    dict(lines=[4, 5], **stage(['ELGIN', 'ANDING']), bg='sugong', hand=('point',), ex='serious', props=_p_none, title='BAKIT NAKATAAS?'),
    dict(lines=[6, 7], **stage(['ELGIN', 'ANDING']), bg='trail', hand=(), ex='happy', props=_p_none, title='GAWA NG MATATANDA'),
    dict(lines=[8, 9], **stage(['ELGIN', 'ANDING']), bg='lumiang', hand=('point',), ex='serious', props=_p_none, title='LUMIANG BURIAL CAVE'),
    dict(lines=[10, 11], **stage(['ELGIN', 'ANDING']), bg='dapay_set', hand=(), ex='happy', props=_p_none, title='ANG DAP-AY'),
    dict(lines=[12, 13], **stage(['ELGIN', 'ANDING']), bg='echo_valley', hand=(), ex='serious', props=_p_none, title='IGALANG ANG LUGAR'),
    dict(lines=[14, 15], **stage(['ELGIN', 'ANDING']), bg='kiltepan', hand=(), ex='happy', props=_p_none, title='DAGAT NG ULAP'),
]
LISTEN, ADDR = auto_social(GROUPS, {0: 'happy', 1: 'happy', 2: 'shock', 3: 'shock', 9: 'shock', 14: 'happy', 15: 'happy'})
HOOK = dict(bg='echo_valley', people=[('ELGIN', 360, 1670, H_FRONT, 'r', 'happy'), ('ANDING', 760, 1670, H_FRONT, 'l', 'shock')],
            props=_p_none, vision=None, vx=540,
            promise=('MGA KABAONG SA BANGIN', 'BAKIT NAKASABIT?'), rewind='SA SAGADA NAGSIMULA...', title='KABAONG SA BANGIN?!')
OUTRO = dict(cta='SAGADA', cta_sub='nakapunta ka na ba? i-comment mo!', banner='SALAMAT SA PANONOOD', title='WAKAS', comment='COMMENT', on='sa')

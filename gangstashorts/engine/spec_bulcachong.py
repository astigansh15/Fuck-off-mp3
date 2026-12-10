# ANDINGTV DOKUMENTARYO - "Bulcachong vs Balbacua" (SKIT_DIR=ad_bulcachong)
# MAMA (user's mother, heavy Davao Visayan accent, calls them "Nak"), ANDING (thick Batangas) and SHI (Davao Cebuano)
# take turns. Facts: bulcachong = Davao carabao (kalabaw) dish, bulalo-like broth; balbacua = slow-cooked oxtail / ox-skin
# stew, can take ~7 hours; name allegedly from Spanish "barbacoa". Set: Roxas Night Market, Davao City, Christmas lights.
PET_SEED = 13
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_mm_common.py')).read())
exec(open(os.path.join(_HERE, 'pinoy_cast.py')).read())
use_iconic('ANDING', 'SHI', 'MAMA')
for _n in ('ANDING', 'SHI', 'MAMA'):
    CAST[_n] = ICONIC[_n]
    if _n not in ORDER:
        ORDER.append(_n)
exec(open(os.path.join(_HERE, 'pets.py')).read())
H_FRONT = 430


exec(open(os.path.join(_HERE, 'animals.py')).read())   # accurate carabao + cow


def pot(ctx, x, y, s, t, c='#495057', soup='#c9a227'):
    fill_rrect(ctx, x - 90 * s, y - 110 * s, 180 * s, 110 * s, 20 * s, c)
    fill_ellipse(ctx, x, y - 110 * s, 92 * s, 22 * s, '#343a40'); fill_ellipse(ctx, x, y - 108 * s, 80 * s, 16 * s, soup)
    for k in range(3):
        u = (t * 0.5 + k / 3) % 1
        fill_ellipse(ctx, x - 40 * s + k * 40 * s + 10 * math.sin(u * 6), y - 130 * s - u * 120 * s, 18 * s * (1 - u * 0.5), 12 * s, '#ffffff', 0.45 * (1 - u))


def bowl(ctx, x, y, s, soup='#c9a227', bone=True):
    fill_ellipse(ctx, x, y, 70 * s, 18 * s, '#f1f3f5')
    ctx.new_path(); ctx.move_to(x - 70 * s, y); ctx.curve_to(x - 60 * s, y + 60 * s, x + 60 * s, y + 60 * s, x + 70 * s, y)
    ctx.close_path(); col(ctx, '#ffffff'); ctx.fill()
    fill_ellipse(ctx, x, y, 62 * s, 14 * s, soup)
    if bone:
        fill_ellipse(ctx, x - 12 * s, y - 6 * s, 20 * s, 12 * s, '#fefae0'); fill_ellipse(ctx, x - 12 * s, y - 6 * s, 8 * s, 5 * s, '#e76f51')
    fill_ellipse(ctx, x + 22 * s, y - 2 * s, 9 * s, 4 * s, '#52b788')


def _xmas_lights(ctx, t, y0=170):
    """Hanging Christmas light canopies + bulb strings (like a Davao night park in December)."""
    for row, yy in enumerate((y0, y0 + 160)):
        for k in range(14):
            x = 40 + k * 80
            sag = 30 * math.sin(k * 0.9 + row)
            on = (int(t * 3) + k + row) % 4 != 0
            radial_glow(ctx, x, yy + sag, 26, '#fff3b0', 0.55 if on else 0.2)
            fill_ellipse(ctx, x, yy + sag, 7, 7, '#fffbe6' if on else '#bfa76f')
    for cx in (270, 810):              # chandelier-style light drapes
        for k in range(9):
            a = -0.9 + k * 0.225
            ctx.new_path(); ctx.move_to(cx, 260)
            ctx.curve_to(cx + a * 120, 330, cx + a * 200, 380, cx + a * 260, 440)
            ctx.set_line_width(5); col(ctx, '#fffbe6', 0.7); ctx.stroke()
        radial_glow(ctx, cx, 270, 90, '#ffffff', 0.5)


def place_sign(ctx, name, sub, x=800, y=1010, wdt=440):
    rect(ctx, x - wdt * 0.36, y, 12, 150, '#6f4518'); rect(ctx, x + wdt * 0.36 - 12, y, 12, 150, '#6f4518')
    fill_rrect(ctx, x - wdt / 2, y - 92, wdt, 104, 10, '#5a3e2b')
    fill_rrect(ctx, x - wdt / 2 + 6, y - 86, wdt - 12, 92, 8, '#f4e1c1')
    text(ctx, name, x, y - 52, 30 if len(name) < 20 else 24, '#3d2b1f')
    text(ctx, sub, x, y - 16, 20, '#c1121f')


def _night_floor(ctx):
    rect(ctx, 0, 1300, W, H - 1300, '#7a5c4a')
    for r in range(0, H - 1300, 46):
        for c in range(0, W + 90, 90):
            rect(ctx, c - (45 if (r // 46) % 2 else 0), 1300 + r, 86, 42, '#8b6b57', 0.8)


def _stall(ctx, x, y, w, name, sign_bg, sign_fg, awn=('#e63946', '#ffffff')):
    for k in range(int(w // 40)):
        rect(ctx, x + k * 40, y, 40, 60, awn[k % 2])
    fill_rrect(ctx, x, y - 90, w, 86, 10, sign_bg); text(ctx, name, x + w / 2, y - 47, 40 if len(name) < 12 else 32, sign_fg)
    rect(ctx, x + 10, y + 60, w - 20, 240, '#2b2d42', 0.85)
    fill_rrect(ctx, x - 10, y + 280, w + 20, 40, 6, '#6f4518')


def roxas_market(ctx, t):
    """Roxas Night Market, Davao City, at night in December: light canopies, food stalls, steaming pots."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#0b132b'), (1, '#1c2541')])
    for k in range(6):
        fill_ellipse(ctx, 80 + k * 190, 980, 110, 260, '#1b4332', 0.9)        # trees
    _xmas_lights(ctx, t)
    _stall(ctx, 90, 780, 400, 'BULCACHONG', '#ffd60a', '#370617')
    _stall(ctx, 590, 780, 400, 'BALBACUA', '#e63946', '#ffffff', awn=('#ffd60a', '#ffffff'))
    pot(ctx, 290, 1060, 1.0, t); pot(ctx, 790, 1060, 1.0, t, soup='#b5651d')
    _night_floor(ctx)
    place_sign(ctx, 'ROXAS NIGHT MARKET', 'DAVAO CITY', x=540, y=640, wdt=420)


def balbacua_kitchen(ctx, t):
    """Carinderia kitchen: big pot on a wood fire, wall clock spinning through the hours."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#f4a261'), (1, '#e76f51')])
    for k in range(10):
        rect(ctx, k * 110, 300, 100, 1000, '#d4a373', 0.35)
    fill_ellipse(ctx, 820, 470, 110, 110, '#fefae0'); ctx.set_line_width(8); col(ctx, '#3d2b1f'); ctx.arc(820, 470, 110, 0, 2 * PI); ctx.stroke()
    a = t * 1.6
    line(ctx, 820, 470, 820 + 80 * math.sin(a), 470 - 80 * math.cos(a), 8, '#3d2b1f')
    line(ctx, 820, 470, 820 + 55 * math.sin(a / 12), 470 - 55 * math.cos(a / 12), 10, '#c1121f')
    text(ctx, 'HINAY-HINAY', 820, 620, 32, '#3d2b1f')
    for k in range(5):                                       # wood fire
        fl = 14 * math.sin(t * 8 + k)
        poly(ctx, [(380 + k * 40, 1160), (400 + k * 40, 1090 + fl), (420 + k * 40, 1160)], '#ffb703')
    pot(ctx, 460, 1110, 1.6, t, c='#3d2b1f', soup='#b5651d')
    _xmas_lights(ctx, t, y0=120)
    _night_floor(ctx)


def market_table(ctx, t):
    """A table at the night market with both bowls side by side."""
    roxas_market(ctx, t)
    fill_rrect(ctx, 160, 1010, 760, 44, 10, '#8d5524'); rect(ctx, 190, 1054, 22, 246, '#6f4518'); rect(ctx, 868, 1054, 22, 246, '#6f4518')
    bowl(ctx, 360, 1000, 1.5); bowl(ctx, 720, 1000, 1.5, soup='#b5651d')
    text(ctx, 'BULCACHONG', 360, 1110, 30, '#ffd60a', outline='#000', ow=5); text(ctx, 'BALBACUA', 720, 1110, 30, '#ffd60a', outline='#000', ow=5)


BG.update(roxas_market=roxas_market, balbacua_kitchen=balbacua_kitchen, market_table=market_table)
SET_WEATHER.update(roxas_market=None, balbacua_kitchen=None, market_table=None)
SET_SFX.update(roxas_market='crowd', balbacua_kitchen=None, market_table='crowd')

LABELS = {}
SLANG = {0: ('NAK', '= anak', 'DAVAO BISAYA'), 1: ('ALA EH', '= naku!', 'BATANGAS'), 2: ('LAMI', '= masarap', 'DAVAO BISAYA'),
         4: ('MALATA', '= lumambot', 'DAVAO BISAYA'), 5: ('PITO KA ORAS', '= pitong oras', 'DAVAO BISAYA'),
         7: ('KUNO', '= daw / sabi nila', 'DAVAO BISAYA'), 8: ('PILI', '= piliin', 'DAVAO BISAYA')}


def _vbg(ctx, a='#fefae0', b='#e9c46a'):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, a), (1, b)])


def _vb_kalabaw(ctx, t):
    _vbg(ctx, '#e0fbfc', '#a7c957')
    carabao(ctx, 300, VBY1 - 60, 0.95, 1, t); text(ctx, 'KALABAW', 400, VBY0 + 132, 30, '#1b4332')
    cow(ctx, 790, VBY1 - 60, 0.85, -1, t); text(ctx, 'BAKA', 840, VBY0 + 132, 30, '#c1121f')
    text(ctx, 'KALABAW ANG BULCACHONG!', 540, VBY0 + 70, 30, '#1b4332')
    fill_ellipse(ctx, 290, VBY0 + 130, 26, 26, '#2d6a4f'); line(ctx, 276, VBY0 + 130, 286, VBY0 + 142, 6, '#ffffff'); line(ctx, 286, VBY0 + 142, 306, VBY0 + 118, 6, '#ffffff')
    fill_ellipse(ctx, 750, VBY0 + 130, 26, 26, '#e63946'); line(ctx, 738, VBY0 + 118, 762, VBY0 + 142, 6, '#ffffff'); line(ctx, 762, VBY0 + 118, 738, VBY0 + 142, 6, '#ffffff')


def _vb_parts(ctx, t):
    _vbg(ctx, '#fff1e6', '#f4a261')
    cow(ctx, 520, VBY1 - 40, 1.15, 1, t, spots=False, c='#8b5a3c', c2='#6f4530')
    for (x, y, s, ax, ay) in ((230, VBY1 - 250, 'BUNTOT', 380, VBY1 - 170), (760, VBY1 - 290, 'BALAT', 560, VBY1 - 200)):
        line(ctx, x, y + 20, ax, ay, 4, '#c1121f'); fill_ellipse(ctx, ax, ay, 7, 7, '#c1121f')
        fill_rrect(ctx, x - 80, y - 26, 160, 50, 12, '#ffffff'); text(ctx, s, x, y, 28, '#c1121f')
    text(ctx, 'BUNTOT + BALAT NG BAKA', 540, VBY0 + 80, 30, '#3d2b1f')


def _vb_clock(ctx, t):
    _vbg(ctx, '#ffffff', '#e9ecef')
    cx, cy = 540, (VBY0 + VBY1) / 2 + 20
    fill_ellipse(ctx, cx, cy, 120, 120, '#fefae0'); ctx.set_line_width(10); col(ctx, '#3d2b1f'); ctx.arc(cx, cy, 120, 0, 2 * PI); ctx.stroke()
    a = t * 5
    line(ctx, cx, cy, cx + 90 * math.sin(a), cy - 90 * math.cos(a), 8, '#3d2b1f')
    n = 1 + int(t * 2) % 7
    text(ctx, f'{n} ORAS', cx + 270, cy, 44, '#c1121f')
    text(ctx, 'HANGGANG 7 ORAS!', 540, VBY0 + 70, 34, '#3d2b1f')


def _vb_name(ctx, t):
    _vbg(ctx, '#caf0f8', '#90e0ef')
    fill_rrect(ctx, 200, VBY0 + 150, 300, 90, 16, '#ffffff'); text(ctx, 'BARBACOA', 350, VBY0 + 195, 38, '#c1121f')
    for k in range(4):
        q = (t * 0.8 + k / 4) % 1.0
        poly(ctx, [(530 + q * 40, VBY0 + 180), (556 + q * 40, VBY0 + 195), (530 + q * 40, VBY0 + 210)], '#023e8a', 1 - q)
    fill_rrect(ctx, 620, VBY0 + 150, 300, 90, 16, '#ffd60a'); text(ctx, 'BALBACUA', 770, VBY0 + 195, 38, '#370617')
    text(ctx, 'KASTILA (DAW)', 350, VBY0 + 290, 26, '#023e8a'); text(ctx, 'PINOY!', 770, VBY0 + 290, 26, '#023e8a')
    text(ctx, 'SAAN GALING ANG PANGALAN?', 540, VBY0 + 70, 30, '#023e8a')


VISION = {0: (_vb_kalabaw, 'ANG BULCACHONG'), 4: (_vb_parts, 'ANG BALBACUA'), 6: (_vb_clock, 'PITONG ORAS!'), 8: (_vb_name, 'ANG PANGALAN')}
VSPAN = {}
OPEN_LOOP = {3: ('MAY KALABAN PA SIYA...', 860), 7: ('MAY MAS GRABE PA...', 860)}


def _p_none(ctx, t, tg):
    pass


C3 = ['MAMA', 'ANDING', 'SHI']
GROUPS = [
    dict(lines=[0, 1, 2, 3], **stage(C3), bg='roxas_market', hand=(), no_gesture=True, ex='happy', props=_p_none, title='BULCACHONG VS BALBACUA'),
    dict(lines=[4, 5, 6, 7], **stage(C3), bg='balbacua_kitchen', hand=(), no_gesture=True, ex='serious', props=_p_none, title='ANG BALBACUA'),
    dict(lines=[8, 9], **stage(C3), bg='market_table', hand=(), no_gesture=True, ex='happy', props=_p_none, title='ALIN ANG MAS MASARAP?'),
]
LISTEN, ADDR = auto_social(GROUPS, {0: 'shock', 1: 'happy', 4: 'serious', 6: 'shock', 7: 'shock', 8: 'smirk', 9: 'happy'})
ADDR.update({0: 'ANDING', 1: 'viewer', 2: 'ANDING', 3: 'MAMA', 4: 'ANDING', 5: 'viewer', 6: 'ANDING', 7: 'MAMA', 8: 'ANDING', 9: 'viewer'})
HOOK = dict(bg='roxas_market', people=[('MAMA', 300, 1670, H_FRONT, 'r', 'shock'), ('ANDING', 560, 1670, H_FRONT, 'l', 'shock'),
                                       ('SHI', 800, 1670, H_FRONT, 'l', 'shock')],
            props=_p_none, vision=None, vx=540,
            promise=('KALABAW SA SABAW?!', 'BULCACHONG VS BALBACUA'), rewind='SA DAVAO NAGSIMULA...', title='NAK, KALABAW NI!')
OUTRO = dict(cta='BULCACHONG', cta_sub='o BALBACUA? i-comment mo!', banner='SALAMAT SA PANONOOD', title='WAKAS', comment='COMMENT', on='sa')

# ---- animal + scene sound effects (user 2026-12-10): synthesized originals from sfx.py
SFX = [
    (0, 0.9, 'carabao', -19),     # kalabaw bubble: the carabao calls
    (0, 2.6, 'moo', -22),         # ...the crossed-out cow answers
    (1, 0.4, 'carabao', -24),     # "kalabaw daw, hindi baka!"
    (4, 0.1, 'boil', -25),        # balbacua pot simmering
    (4, 0.8, 'moo', -20),         # cow-parts bubble (buntot, balat)
    (6, 0.2, 'tick', -21),        # pitong oras clock
    (6, 3.0, 'boil', -26),
]

# ANDINGTV DOKUMENTARYO - "Ang Misteryo ng Ginamos"
# Anding explains in Tagalog (thick Batangas), Shi translates in Davao Bisaya (thick Cebuano). Pets wander in.
PET_SEED = 7
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_mm_common.py')).read())
exec(open(os.path.join(_HERE, 'pinoy_cast.py')).read())
use_iconic('ANDING', 'SHI')
for _n in ('ANDING', 'SHI'):
    CAST[_n] = ICONIC[_n]
exec(open(os.path.join(_HERE, 'pets.py')).read())


# ---------------- props ----------------
def jar(ctx, x, y, s, fill, label, lid='#c1121f', fish=False):
    """Glass garapon with a label. y = bottom."""
    fill_rrect(ctx, x - 34 * s, y - 92 * s, 68 * s, 92 * s, 14 * s, '#2b2b2b')
    fill_rrect(ctx, x - 31 * s, y - 89 * s, 62 * s, 86 * s, 12 * s, '#e9f5f9')
    fill_rrect(ctx, x - 29 * s, y - 70 * s, 58 * s, 65 * s, 10 * s, fill)
    if fish:
        for k in range(5):
            fill_ellipse(ctx, x - 16 * s + (k % 3) * 15 * s, y - 52 * s + (k // 3) * 20 * s, 9 * s, 3.4 * s, '#d9d9d9', 0.8)
    fill_rrect(ctx, x - 36 * s, y - 104 * s, 72 * s, 16 * s, 5 * s, lid)
    fill_rrect(ctx, x - 26 * s, y - 46 * s, 52 * s, 20 * s, 4 * s, '#fefae0')
    text(ctx, label, x, y - 36 * s, max(8, int(11 * s)), '#111111')


def fish(ctx, x, y, s, c='#adb5bd'):
    fill_ellipse(ctx, x, y, 22 * s, 8 * s, c)
    poly(ctx, [(x - 20 * s, y), (x - 34 * s, y - 9 * s), (x - 34 * s, y + 9 * s)], c)
    fill_ellipse(ctx, x + 13 * s, y - 2 * s, 2.2 * s, 2.2 * s, '#111111')


def plate(ctx, x, y, s, t):
    fill_ellipse(ctx, x, y, 150 * s, 40 * s, '#ffffff'); fill_ellipse(ctx, x, y, 128 * s, 32 * s, '#f1f3f5')
    for k in range(9):                                    # rice
        fill_ellipse(ctx, x - 60 * s + (k % 3) * 22 * s, y - 14 * s - (k // 3) * 10 * s, 18 * s, 12 * s, '#ffffff')
    fill_ellipse(ctx, x + 40 * s, y - 6 * s, 34 * s, 14 * s, '#6b4f3a')     # ginamos
    for k in range(3):
        fish(ctx, x + 30 * s + k * 10 * s, y - 10 * s, 0.45 * s, '#8d7b68')
    fill_ellipse(ctx, x + 95 * s, y - 2 * s, 12 * s, 12 * s, '#80b918'); fill_ellipse(ctx, x + 95 * s, y - 2 * s, 7 * s, 7 * s, '#d4e09b')   # kalamansi
    poly(ctx, [(x + 70 * s, y + 14 * s), (x + 110 * s, y + 6 * s), (x + 112 * s, y + 12 * s)], '#d00000')                                 # sili
    for k in range(3):
        ctx.set_line_width(3 * s); col(ctx, '#c77dff'); ctx.arc(x + 10 * s + k * 12 * s, y + 14 * s, 6 * s, 0, 2 * PI); ctx.stroke()     # sibuyas
    for j in range(3):
        ph = (t * 0.6 + j / 3) % 1
        line(ctx, x - 40 * s + j * 30 * s, y - 40 * s - ph * 50 * s, x - 34 * s + j * 30 * s, y - 52 * s - ph * 50 * s, 3, '#ffffff', 0.6 * (1 - ph))


def stink(ctx, x, y, s, t, a=0.8):
    for k in range(4):
        ph = (t * 0.7 + k / 4) % 1
        ctx.save(); ctx.translate(x + 14 * math.sin(ph * 7 + k), y - ph * 120 * s)
        ctx.set_line_width(4 * s); col(ctx, '#80b918', a * (1 - ph))
        ctx.move_to(-10 * s, 0); ctx.curve_to(0, -10 * s, 0, 10 * s, 10 * s, 0); ctx.stroke(); ctx.restore()


# ---------------- set ----------------
def bankerohan(ctx, t):
    """Bankerohan Public Market, Davao: blue sky, the BANKEROHAN MARKET arch sign, colorful stall awnings, a ginamos stall counter."""
    vgrad(ctx, 0, 0, W, 900, [(0, '#48cae4'), (1, '#caf0f8')])
    for k, (cx, cy) in enumerate(((200, 180), (700, 120), (950, 260))):
        x = (cx + t * 5 + k * 40) % (W + 300) - 150
        for dx, r in ((-40, 38), (0, 52), (45, 40)):
            fill_ellipse(ctx, x + dx, cy, r, r * 0.6, '#ffffff', 0.9)
    m = ppm(WALL)
    rect(ctx, 0, 820, W, WALL - 820, '#d8cbb3')                                   # market building
    for k in range(12):
        rect(ctx, k * 95, 830, 6, WALL - 830, '#b8a98d')
    # arch sign
    ax0, ax1 = floor_x(-4.8, WALL), floor_x(4.8, WALL)
    rect(ctx, ax0, WALL - 9.0 * m, 0.35 * m, 9.0 * m, '#264653'); rect(ctx, ax1 - 0.35 * m, WALL - 9.0 * m, 0.35 * m, 9.0 * m, '#264653')
    fill_rrect(ctx, ax0 - 0.2 * m, WALL - 9.6 * m, ax1 - ax0 + 0.4 * m, 1.5 * m, 10, '#e63946')
    text(ctx, 'BANKEROHAN MARKET', 540, WALL - 9.0 * m, max(22, int(0.75 * m)), '#ffffff')
    text(ctx, 'DAVAO CITY', 540, WALL - 8.35 * m, max(12, int(0.35 * m)), '#ffd60a')
    # stall awnings
    cols = ('#e63946', '#ffb703', '#2a9d8f', '#3a86ff', '#f15bb5')
    for k in range(5):
        x0 = k * W / 5; y0 = WALL - 6.2 * m
        for j in range(6):
            poly(ctx, [(x0 + j * W / 30, y0), (x0 + (j + 1) * W / 30, y0), (x0 + (j + 1) * W / 30, y0 + 0.9 * m), (x0 + j * W / 30, y0 + 0.9 * m)],
                 cols[k] if j % 2 == 0 else '#ffffff')
        for j in range(6):
            ctx.save(); ctx.arc(x0 + (j + 0.5) * W / 30, y0 + 0.9 * m, W / 60, 0, PI); col(ctx, cols[k] if j % 2 == 0 else '#ffffff'); ctx.fill(); ctx.restore()
    for k in range(9):                                                            # hanging dried fish (danggit)
        x = 70 + k * 115; y = WALL - 5.0 * m
        line(ctx, x, y - 0.3 * m, x, y, 2, '#6c584c')
        ctx.save(); ctx.translate(x, y + 0.35 * m); ctx.rotate(PI / 2 + 0.1 * math.sin(t * 2 + k)); fish(ctx, 0, 0, 0.022 * m, '#c9a27e'); ctx.restore()
    # the ginamos stall counter
    cy = WALL - 0.2 * m
    rect(ctx, 0, cy - 1.5 * m, W, 1.5 * m, '#8b5e34'); rect(ctx, 0, cy - 1.6 * m, W, 0.14 * m, '#6f4518')
    for k in range(6):
        rect(ctx, k * 190 + 40, cy - 1.4 * m, 6, 1.4 * m, '#6f4518')
    top = cy - 1.6 * m; s = 0.028 * m
    jar(ctx, floor_x(-4.6, WALL), top, s, '#6b4f3a', 'GINAMOS', fish=True)
    jar(ctx, floor_x(-3.3, WALL), top, s, '#7f5539', 'GINAMOS', lid='#2a9d8f', fish=True)
    jar(ctx, floor_x(3.3, WALL), top, s, '#ff8fab', 'ALAMANG', lid='#ffb703')
    jar(ctx, floor_x(4.6, WALL), top, s, '#a06b4b', 'BAGOONG', lid='#3a86ff', fish=True)
    fill_ellipse(ctx, floor_x(-0.9, WALL), top - 0.12 * m, 1.0 * m, 0.22 * m, '#d4a373')     # bilao of dried fish
    for k in range(5):
        fish(ctx, floor_x(-1.5, WALL) + k * 0.28 * m, top - 0.16 * m, 0.016 * m, '#e9c46a')
    for k in range(7):                                                                      # kalamansi basket
        fill_ellipse(ctx, floor_x(1.1, WALL) + (k % 4) * 0.2 * m, top - 0.12 * m - (k // 4) * 0.15 * m, 0.1 * m, 0.1 * m, '#80b918')
    fill_rrect(ctx, floor_x(-0.3, WALL), top - 1.15 * m, 1.6 * m, 0.55 * m, 6, '#fefae0')
    text(ctx, '₱60 / garapon', floor_x(0.5, WALL), top - 0.87 * m, max(10, int(0.22 * m)), '#c1121f')
    _checker_floor(ctx, '#adb5bd', '#8d99ae')


BG.update(bankerohan=bankerohan)
try:
    SET_WEATHER.update(bankerohan='clear')
except NameError:
    pass

# ---------------- labels / visions ----------------
LABELS = {}
SLANG = {0: ('ALA EH', '= naku!', 'BATANGAS'), 1: ('MAAYONG ADLAW', '= magandang araw', 'DAVAO BISAYA'),
         3: ('GIPABURO', '= pinaburo / binuro', 'DAVAO BISAYA'), 5: ('GISIRAD-AN', '= isinara', 'DAVAO BISAYA'),
         7: ('KATIGULANGAN', '= mga ninuno', 'DAVAO BISAYA'), 9: ('KALAINAN', '= pagkakaiba', 'DAVAO BISAYA'),
         11: ('PARAT', '= maalat', 'DAVAO BISAYA'), 13: ('BAHO', '= amoy', 'DAVAO BISAYA'), 15: ('HINUMDUMI', '= tandaan', 'DAVAO BISAYA')}


def _vb_what(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#fefae0'), (1, '#e9c46a')])
    cy = (VBY0 + VBY1) / 2
    for k in range(4):
        fish(ctx, 250 + (k % 2) * 70, cy - 30 + (k // 2) * 40, 1.2)
    text(ctx, '+', 410, cy, 60, '#111111')
    fill_ellipse(ctx, 510, cy + 10, 60, 30, '#ffffff'); text(ctx, 'ASIN', 510, cy + 10, 26, '#111111')
    text(ctx, '=', 610, cy, 60, '#111111')
    jar(ctx, 760, cy + 90, 1.8, '#6b4f3a', 'GINAMOS', fish=True)


def _vb_process(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#fefae0'), (1, '#e9c46a')])
    cy = (VBY0 + VBY1) / 2
    fish(ctx, 250, cy - 20, 1.4, '#adb5bd'); text(ctx, 'BOLINAW / DILIS', 250, cy + 50, 22, '#111111')
    text(ctx, '→', 400, cy, 54, '#111111')
    jar(ctx, 520, cy + 80, 1.6, '#6b4f3a', 'ASIN', fish=True)
    text(ctx, '→', 640, cy, 54, '#111111')
    fill_rrect(ctx, 700, cy - 70, 150, 140, 10, '#ffffff'); rect(ctx, 700, cy - 70, 150, 36, '#e63946')
    text(ctx, 'ILANG', 775, cy + 0, 26, '#111111'); text(ctx, 'LINGGO', 775, cy + 34, 26, '#111111')
    k = int(t * 2) % 6
    for j in range(k):
        line(ctx, 712 + j * 22, cy - 22, 728 + j * 22, cy - 6, 3, '#c1121f')


def _vb_past(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#ffb703'), (0.6, '#fb8500'), (1, '#219ebc')])
    cy = (VBY0 + VBY1) / 2
    fill_ellipse(ctx, 820, VBY0 + 80, 50, 50, '#fff3b0')
    rect(ctx, VBX0, VBY1 - 90, VBX1 - VBX0, 90, '#023047')
    poly(ctx, [(300, VBY1 - 100), (560, VBY1 - 100), (520, VBY1 - 60), (340, VBY1 - 60)], '#8b5e34')          # bangka
    line(ctx, 250, VBY1 - 90, 610, VBY1 - 90, 4, '#8b5e34')
    fill_ellipse(ctx, 700, VBY1 - 110, 60, 70, '#9c6644'); fill_ellipse(ctx, 700, VBY1 - 172, 36, 10, '#7f5539')   # banga (clay jar)
    text(ctx, 'BANGA', 700, VBY1 - 110, 20, '#fefae0')
    for k in range(4):
        fish(ctx, 300 + k * 60, cy - 40, 1.0, '#e9c46a')
    line(ctx, 260, cy - 52, 540, cy - 52, 2, '#6c584c')


def _vb_vs(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#ffffff'), (1, '#e9ecef')])
    cy = (VBY0 + VBY1) / 2
    jar(ctx, 330, cy + 100, 2.0, '#ff8fab', 'ALAMANG', lid='#ffb703')
    text(ctx, 'HIPON • LUZON', 330, cy + 135, 24, '#c1121f')
    text(ctx, 'VS', 540, cy, 64, '#111111')
    jar(ctx, 750, cy + 100, 2.0, '#6b4f3a', 'GINAMOS', fish=True)
    text(ctx, 'ISDA • VISAYAS', 750, cy + 135, 24, '#c1121f')


def _vb_plate(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#fefae0'), (1, '#e9c46a')])
    plate(ctx, 540, (VBY0 + VBY1) / 2 + 40, 2.2, t)


VISION = {2: (_vb_what, 'ANO ANG GINAMOS?'), 4: (_vb_process, 'PAANO GINAGAWA'), 6: (_vb_past, 'NOONG UNANG PANAHON'),
          8: (_vb_vs, 'ALAMANG VS GINAMOS'), 10: (_vb_plate, 'PAANO KINAKAIN')}
VSPAN = {}
OPEN_LOOP = {5: ('BAKIT ASIN ANG SIKRETO?', 860), 9: ('ALIN ANG MAS MATAPANG?', 860)}


def _p_none(ctx, t, tg):
    pass


def _ace_steal(ctx, t, tg, t0=None):
    """Ace sneaks onto the counter and helps himself to the ginamos."""
    m = ppm(WALL); top = WALL - 1.8 * m
    jx = floor_x(-4.6, WALL)
    t0 = LINES[12]['start'] + 3.0 if t0 is None else t0
    if tg < t0:
        return
    stink(ctx, jx, top - 110, 1.2, tg)
    draw_pet(ctx, 'ACE', jx + 0.9 * m, top, 0.045 * m, -1, tg, 'sit')
    fish(ctx, jx + 0.62 * m, top - 1.25 * m, 0.018 * m, '#8d7b68')
    _pet_tag(ctx, 'ACE', jx + 0.9 * m, top, 0.9)
    for j in range(3):
        ph = (tg * 0.8 + j / 3) % 1
        _heart(ctx, jx + 0.9 * m + 10 * math.sin(ph * 6 + j), top - 1.6 * m - ph * 80, 8, 1 - ph)


GROUPS = [
    dict(lines=[0, 1], **stage(['ANDING', 'SHI']), bg='bankerohan', hand=(), ex='happy', props=_p_none, title='ANG MISTERYO NG GINAMOS'),
    dict(lines=[2, 3, 4, 5], **stage(['ANDING', 'SHI']), bg='bankerohan', hand=(), ex='serious', props=_p_none, title='PAANO GINAGAWA'),
    dict(lines=[6, 7], **stage(['ANDING', 'SHI']), bg='bankerohan', hand=(), ex='serious', props=_p_none, title='NOONG UNANG PANAHON'),
    dict(lines=[8, 9, 10, 11], **stage(['ANDING', 'SHI']), bg='bankerohan', hand=(), ex='smirk', props=_p_none, title='GINAMOS VS BAGOONG'),
    dict(lines=[12, 13], **stage(['ANDING', 'SHI']), bg='bankerohan', sfx=[(13, 3.6, 'gasp')], hand=('point',), ex='smirk', pets=[],
         props=lambda ctx, t, tg: _ace_steal(ctx, t, tg), title='BABALA!'),
    dict(lines=[14, 15], **stage(['ANDING', 'SHI']), bg='bankerohan', hand=(), ex='happy', props=_p_none, title='GINAMOS O BAGOONG?'),
]
LISTEN, ADDR = auto_social(GROUPS, {0: 'happy', 1: 'happy', 8: 'smirk', 12: 'smirk', 13: 'shock', 14: 'happy', 15: 'happy'})
HOOK = dict(bg='bankerohan', people=[('ANDING', 400, 1670, H_FRONT, 'r', 'shock'), ('SHI', 700, 1670, H_FRONT, 'l', 'shock')],
            props=lambda ctx, t, tg: _ace_steal(ctx, t, tg, t0=-1), vision=None, vx=540,
            promise=('ANG SIKRETO NG GINAMOS', 'AT BAKIT KINAIN NI ACE?!'), rewind='2 MINUTO BAGO NITO...', title='HALA, SI ACE!')
OUTRO = dict(cta='GINAMOS', cta_sub='o BAGOONG? i-comment mo!', banner='SALAMAT SA PANONOOD', title='WAKAS', comment='COMMENT', on='sa')

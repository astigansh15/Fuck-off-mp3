# ANDINGTV TOP 4 - "Kakaibang Trivia sa Pampanga" (retention cut: frog hook first, countdown #4->#1, ~60s)
# Duo episode: SIR VINCENT (seaman from Pampanga, Kapampangan only) says it FIRST in Kapampangan, then ANDING follows
# in Tagalog (Batangas). Vincent calls Anding "Sir Andrew"; Anding calls him "Sir Vincent".
# Facts: sisig popularized in Angeles City by Lucia "Aling Lucing" Cunanan (1970s) from pig heads/ears once thrown
# away; betute (stuffed frog) and camaru (mole crickets) dishes; Pampanga = Culinary Capital; Giant Lantern Festival
# (Ligligan Parul), San Fernando = Christmas Capital; San Guillermo Church in Bacolor half-buried by Pinatubo lahar
# (1990s); Kulitan, the old Kapampangan script. Respectful tone; no jokes about the culture itself.
PET_SEED = 31
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_mm_common.py')).read())
exec(open(os.path.join(_HERE, 'pinoy_cast.py')).read())
use_iconic('VINCENT', 'ANDING')
for _n in ('VINCENT', 'ANDING'):
    CAST[_n] = ICONIC[_n]
exec(open(os.path.join(_HERE, 'pets.py')).read())
exec(open(os.path.join(_HERE, 'spec_myth_common.py')).read())      # _vclip/_vtitle/_rays/vb_card/sparkles/auto_social
H_FRONT = 430


# ---------------- sets ----------------
def pampanga_town(ctx, t):
    SS.block_row(ctx, t, sky_kind='day', signs=('SAN FERNANDO', 'PAMPANGA'), seed=71, cars=False,
                 stores=[('SISIG', '#ffd23f', '#9b2226'), ('TOCINO', '#ffafcc', '#6a040f'),
                         ('KAKANIN', '#fefae0', '#2d6a4f'), ('PAROL', '#3a0ca3', '#ffd166')])


def pampanga_sunset(ctx, t):
    SS.block_row(ctx, t, sky_kind='sunset', signs=('PAMPANGA', 'MEKENI!'), seed=73, cars=False,
                 stores=[('CARINDERIA', '#ffd23f', '#9b2226'), ('PAROL', '#3a0ca3', '#ffd166'),
                         ('BAKERY', '#fefae0', '#6f4518'), ('SISIG', '#ffd23f', '#9b2226')])


def _sizzle(ctx, x, y, s, t):
    """Sizzling plate of sisig with an egg on top and rising steam."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    fill_ellipse(ctx, 0, 30, 170, 50, '#3e2723')                         # wooden board
    fill_ellipse(ctx, 0, 10, 140, 50, '#1b1b1b'); fill_ellipse(ctx, 0, 4, 125, 42, '#2b2b2b')
    for k in range(26):                                                 # chopped bits
        a = k * 2.4; r = 20 + (k * 37) % 90
        fill_ellipse(ctx, math.cos(a) * r, 4 + math.sin(a) * r * 0.32, 14, 8,
                     ['#8d5524', '#c68642', '#a0522d', '#e0ac69'][k % 4])
    for k in range(6):
        fill_ellipse(ctx, -60 + k * 24, -6 + (k % 2) * 10, 6, 4, '#2d6a4f')     # chili / onion leaves
    fill_ellipse(ctx, 10, -4, 34, 22, '#ffffff'); fill_ellipse(ctx, 14, -6, 13, 11, '#ffb703')   # egg
    for k in range(5):
        q = (t * 0.6 + k / 5) % 1.0
        x0 = -70 + k * 35
        ctx.set_line_width(5); col(ctx, '#ffffff', 0.5 * (1 - q))
        ctx.move_to(x0, -20 - q * 140)
        ctx.curve_to(x0 + 20, -50 - q * 140, x0 - 20, -80 - q * 140, x0, -110 - q * 140); ctx.stroke()
    ctx.restore()


def sisig_stall(ctx, t):
    """Angeles City night stall with a sizzling sisig counter."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#10002b'), (1, '#3c096c')])
    for k in range(40):
        fill_ellipse(ctx, (k * 211) % W, (k * 97) % 500, 1.5, 1.5, '#ffffff', 0.5)
    rect(ctx, 0, 1300, W, H - 1300, '#4a4e69')
    rect(ctx, 80, 520, 920, 120, '#9b2226'); text(ctx, 'SISIG NG ANGELES', 540, 584, 56, '#ffd166', outline='#370617', ow=6)
    for k in range(9):                                                  # string lights
        on = (k + int(t * 4)) % 2
        fill_ellipse(ctx, 120 + k * 105, 670, 12, 12, '#ffd166' if on else '#f77f00')
        radial_glow(ctx, 120 + k * 105, 670, 40, '#ffd166', 0.3)
    rect(ctx, 80, 640, 18, 660, '#6f4518'); rect(ctx, 982, 640, 18, 660, '#6f4518')
    rect(ctx, 60, 1080, 960, 220, '#8d6e63'); rect(ctx, 50, 1060, 980, 30, '#d7ccc8')
    _sizzle(ctx, 300, 1010, 0.8, t); _sizzle(ctx, 780, 1010, 0.8, t + 1.3)
    text(ctx, 'ANGELES CITY', 540, 760, 30, '#ffffff', outline='#10002b', ow=5)


def carinderia(ctx, t):
    """Kapampangan carinderia: menu board with betute and camaru."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#fefae0'), (1, '#e9c46a')])
    rect(ctx, 0, 1300, W, H - 1300, '#bc6c25')
    fill_rrect(ctx, 200, 480, 680, 430, 18, '#1b4332'); ctx.set_line_width(14); col(ctx, '#6f4518'); rrect(ctx, 200, 480, 680, 430, 18); ctx.stroke()
    text(ctx, 'MENU NGAYON', 540, 545, 46, '#ffd166')
    for k, (a, b) in enumerate((('BETUTE', '₱120'), ('CAMARU', '₱100'), ('SISIG', '₱150'), ('TOCINO', '₱90'))):
        y = 625 + k * 70
        text(ctx, a, 300, y, 40, '#ffffff', align='left'); text(ctx, b, 780, y, 40, '#ffffff', align='right')
    rect(ctx, 60, 1080, 960, 220, '#6f4518'); rect(ctx, 50, 1060, 980, 30, '#d4a373')
    for k in range(4):                                                  # food trays
        fill_rrect(ctx, 110 + k * 230, 990, 190, 80, 12, '#adb5bd'); fill_ellipse(ctx, 205 + k * 230, 1020, 75, 26, ['#8d5524', '#6b4226', '#c68642', '#e63946'][k])
    text(ctx, '(sample prices)', 540, 945, 22, '#1b4332')


def _parol(ctx, x, y, r, t, pal):
    """Giant Kapampangan lantern: concentric star rings with chasing lights."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(t * 0.15)
    radial_glow(ctx, 0, 0, r * 1.6, pal[0], 0.35)
    for ring in range(4):
        rr = r * (1 - ring * 0.22)
        c = pal[(ring + int(t * 3)) % len(pal)]
        star(ctx, 0, 0, rr, rr * 0.55, 5 + ring % 2 * 3, t * (0.3 if ring % 2 else -0.3), c, 0.95)
    for k in range(24):
        a = k * PI / 12 + t
        on = (k + int(t * 10)) % 3 == 0
        fill_ellipse(ctx, math.cos(a) * r * 1.05, math.sin(a) * r * 1.05, r * 0.05, r * 0.05, '#ffffff' if on else pal[1])
    fill_ellipse(ctx, 0, 0, r * 0.18, r * 0.18, '#ffffff')
    ctx.restore()


def lantern_night(ctx, t):
    """San Fernando, Christmas night: giant lanterns."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#03045e'), (1, '#240046')])
    for k in range(50):
        fill_ellipse(ctx, (k * 173) % W, (k * 89) % 700, 1.6, 1.6, '#ffffff', 0.5 + 0.5 * math.sin(t * 3 + k))
    _parol(ctx, 300, 560, 190, t, ['#ff006e', '#ffbe0b', '#3a86ff', '#06d6a0'])
    _parol(ctx, 800, 470, 150, t + 2, ['#ffbe0b', '#e63946', '#8338ec', '#06d6a0'])
    _parol(ctx, 640, 860, 90, t + 4, ['#06d6a0', '#ff006e', '#ffbe0b'])
    rect(ctx, 0, 1300, W, H - 1300, '#2b2d42')
    text(ctx, 'SAN FERNANDO', 540, 1130, 40, '#ffd166', outline='#03045e', ow=6)


def _church(ctx, x, y, s, t, buried=0.42):
    """Baroque church facade; the lower part is buried in grey lahar."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    rect(ctx, -260, -520, 520, 520, '#c9a66b')
    poly(ctx, [(-260, -520), (0, -680), (260, -520)], '#b08950')
    rect(ctx, -330, -640, 90, 640, '#b08950'); rect(ctx, 240, -640, 90, 640, '#b08950')        # bell towers
    for sx in (-285, 285):
        fill_rrect(ctx, sx - 22, -600, 44, 70, 20, '#3d2b1f')
    fill_ellipse(ctx, 0, -590, 40, 40, '#fefae0'); line(ctx, 0, -590, 0, -620, 4, '#1b1b1b'); line(ctx, 0, -590, 18, -590, 4, '#1b1b1b')
    for wx in (-150, 150):
        fill_rrect(ctx, wx - 40, -400, 80, 130, 40, '#3d2b1f')                                    # windows
    fill_rrect(ctx, -70, -260, 140, 260, 70, '#3d2b1f')                                          # main door
    line(ctx, 0, -720, 0, -660, 8, '#6f4518'); line(ctx, -22, -700, 22, -700, 8, '#6f4518')       # cross
    rect(ctx, -420, -520 * buried, 840, 520 * buried + 10, '#8d8d8d')                            # lahar fill
    for k in range(10):
        line(ctx, -420, -520 * buried + 18 + k * 22, 420, -520 * buried + 10 + k * 22, 3, '#6c757d', 0.5)
    ctx.restore()


def bacolor(ctx, t):
    vgrad(ctx, 0, 0, W, 1300, [(0, '#90e0ef'), (1, '#e0fbfc')])
    for k, (cx, cy) in enumerate(((200, 200), (760, 140))):
        xx = (cx + t * 6) % (W + 200) - 100
        for dx, r in ((-40, 34), (0, 48), (45, 36)):
            fill_ellipse(ctx, xx + dx, cy, r, r * 0.6, '#ffffff', 0.9)
    _church(ctx, 540, 1300, 1.0, t)
    rect(ctx, 0, 1300, W, H - 1300, '#8d8d8d')
    for k in range(8):
        line(ctx, 0, 1330 + k * 70, W, 1320 + k * 70, 3, '#6c757d', 0.5)
    text(ctx, 'BACOLOR', 540, 360, 40, '#03045e', outline='#ffffff', ow=6)


def _brush(ctx, x, y, s, t, ink='#1b1b1b'):
    """Decorative brush strokes (calligraphy art, not specific letters)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for k, (a, b, c, d) in enumerate(((-80, -60, -20, 60), (-20, -70, 40, -10), (10, 0, 80, 70), (-60, 20, 30, 30))):
        line(ctx, a, b, c, d, 16 - k * 2, ink)
    fill_ellipse(ctx, 70, -60, 10, 10, ink)
    ctx.restore()


def kulitan_wall(ctx, t):
    vgrad(ctx, 0, 0, W, 1300, [(0, '#f4ecd8'), (1, '#e9d8a6')])
    rect(ctx, 0, 1300, W, H - 1300, '#7f5539')
    fill_rrect(ctx, 160, 460, 760, 520, 12, '#fffdf5'); ctx.set_line_width(12); col(ctx, '#6f4518'); rrect(ctx, 160, 460, 760, 520, 12); ctx.stroke()
    text(ctx, 'KULITAN', 540, 530, 60, '#9b2226')
    for k in range(6):
        _brush(ctx, 270 + (k % 3) * 270, 680 + (k // 3) * 170, 0.7, t)
    text(ctx, 'sining ng sulat Kapampangan', 540, 940, 26, '#6f4518')


BG.update(pampanga_town=pampanga_town, pampanga_sunset=pampanga_sunset, sisig_stall=sisig_stall, carinderia=carinderia,
          lantern_night=lantern_night, bacolor=bacolor, kulitan_wall=kulitan_wall)

LABELS = {}
SLANG = {0: ('MAYAP A ABAK', '= magandang umaga', 'KAPAMPANGAN'), 1: ('ALA EH', '= naku!', 'BATANGAS'),
         2: ('BALU MU?', '= alam mo ba?', 'KAPAMPANGAN'), 6: ('MALAGU', '= maganda', 'KAPAMPANGAN'),
         12: ('MANGAN TAMU', '= kain tayo', 'KAPAMPANGAN')}


# ---------------- vision boards ----------------
def _frog(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    fill_ellipse(ctx, 0, 20, 90, 60, '#6a994e'); fill_ellipse(ctx, 0, 34, 60, 34, '#a7c957')
    for sx in (-1, 1):
        fill_ellipse(ctx, sx * 40, -30, 24, 24, '#6a994e'); fill_ellipse(ctx, sx * 40, -32, 13, 13, '#ffffff'); fill_ellipse(ctx, sx * 40, -32, 6, 6, '#1b1b1b')
        fill_ellipse(ctx, sx * 85, 60, 34, 14, '#6a994e')
    ctx.set_line_width(5); col(ctx, '#386641'); ctx.arc(0, 14, 34, 0.2, PI - 0.2); ctx.stroke()
    fill_rrect(ctx, -70, 0, 140, 16, 8, '#e9c46a', 0.9)                       # the stuffing line
    ctx.restore()


def _cricket(ctx, x, y, s, t):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s); ctx.rotate(0.2 * math.sin(t * 3))
    fill_ellipse(ctx, 0, 0, 50, 18, '#6f4518'); fill_ellipse(ctx, 46, -2, 16, 14, '#3d2b1f')
    for k in range(3):
        line(ctx, -20 + k * 20, 10, -40 + k * 24, 36, 4, '#3d2b1f')
    line(ctx, 58, -8, 90, -30, 3, '#3d2b1f'); line(ctx, 58, -6, 94, -12, 3, '#3d2b1f')
    ctx.restore()


def _vb_food(ctx, t):
    _frog(ctx, 360, VBY0 + 230, 1.0, t)
    for k in range(3):
        _cricket(ctx, 680 + (k % 2) * 90, VBY0 + 170 + k * 70, 0.9, t + k)
    for k, (s, x) in enumerate((('BETUTE', 360), ('CAMARU', 740))):
        fill_rrect(ctx, x - 110, VBY0 + 345, 220, 46, 14, '#ffffff'); text(ctx, s, x, VBY0 + 369, 28, '#9d0208')



_FOOD = (vb_card(_vb_food, ['#d8f3dc', '#95d5b2', '#2d6a4f'], title='PALAKANG MAY PALAMAN?!', tc='#9d0208',
                 caption='CULINARY CAPITAL NG PILIPINAS', cc='#1b4332'), 'BETUTE AT CAMARU')
VISION = {
    3: (vb_card(lambda ctx, t: (_rays(ctx, 540, VBY0 + 230, 18, 500, '#ffffff', 0.1, t), _sizzle(ctx, 540, VBY0 + 270, 1.15, t)),
                ['#ffb703', '#fb8500', '#9d0208'], title='#4 SISIG: GALING ANGELES', tc='#ffffff',
                caption='DATING TINATAPON, NGAYON SIKAT!'), '#4 SISIG'),
    5: (vb_card(lambda ctx, t: (_parol(ctx, 540, VBY0 + 230, 150, t, ['#ff006e', '#ffbe0b', '#3a86ff', '#06d6a0']), sparkles(ctx, t)),
                ['#03045e', '#240046', '#3c096c'], title='#3 GIANT LANTERN', tc='#ffd166',
                caption='CHRISTMAS CAPITAL NG PILIPINAS', cc='#3c096c'), '#3 PAROL'),
    7: (vb_card(lambda ctx, t: _church(ctx, 540, VBY1 - 20, 0.45, t, buried=0.5),
                ['#90e0ef', '#caf0f8', '#e0fbfc'], title='#2 NABAON SA LAHAR', tc='#03045e',
                caption='SAN GUILLERMO CHURCH, BACOLOR', cc='#03045e'), '#2 BACOLOR'),
    9: (_FOOD[0], '#1 BETUTE'),
}
VSPAN = {}
OPEN_LOOP = {1: ('ANG #1, NAKAKAGULAT!', 860), 5: ('2 PA ANG NATITIRA...', 860), 7: ('SUSUNOD: ANG #1!', 860)}
SLANG = {0: ('MAYAP A ABAK', '= magandang umaga', 'KAPAMPANGAN'), 2: ('BALU MU?', '= alam mo ba?', 'KAPAMPANGAN'),
         4: ('MALAGU', '= maganda', 'KAPAMPANGAN'), 10: ('MANGAN TAMU', '= kain tayo', 'KAPAMPANGAN')}


def _p_none(ctx, t, tg):
    pass


_D = ['VINCENT', 'ANDING']
GROUPS = [
    dict(lines=[0, 1], **stage(_D), bg='pampanga_town', hand=(), ex='happy', props=_p_none, title='TOP 4 TRIVIA: PAMPANGA'),
    dict(lines=[2, 3], **stage(_D), bg='sisig_stall', hand=('point',), ex='shock', props=_p_none, title='#4 ANG SISIG'),
    dict(lines=[4, 5], **stage(_D), bg='lantern_night', hand=('point',), ex='happy', props=_p_none, title='#3 GIANT LANTERNS'),
    dict(lines=[6, 7], **stage(_D), bg='bacolor', hand=('point',), ex='shock', props=_p_none, title='#2 NABAONG SIMBAHAN'),
    dict(lines=[8, 9], **stage(_D), bg='carinderia', hand=('point',), ex='shock', props=_p_none, title='#1 BETUTE AT CAMARU'),
    dict(lines=[10, 11], **stage(_D), bg='pampanga_sunset', hand=('point',), ex='happy', props=_p_none, title='KAKAYANIN MO BA?'),
]
LISTEN, ADDR = auto_social(GROUPS, {0: 'happy', 1: 'smirk', 3: 'shock', 7: 'shock', 9: 'shock', 10: 'happy', 11: 'smirk'})
HOOK = dict(bg='carinderia', people=[('VINCENT', 360, 1670, H_FRONT, 'r', 'smirk'), ('ANDING', 760, 1670, H_FRONT, 'l', 'shock')],
            props=_p_none, vision=_FOOD, vx=540,
            promise=('PALAKANG MAY PALAMAN?!', 'TOP 4 KAKAIBANG TRIVIA'), rewind='SA PAMPANGA LANG \'YAN...', title='KINAKAIN \'TO?!')
OUTRO = dict(cta='BETUTE?', cta_sub='kakayanin mo ba? i-comment mo!', banner='SALAMAT SA PANONOOD', title='WAKAS', comment='COMMENT', on='sa')


# ---- hand-offs: the listener hands the explainer a sample while he talks (user rule 2026-12-06)
def _hp_sisig(ctx, x, y, u, t, side, P):
    fill_ellipse(ctx, x + side * 4 * u, y - 3 * u, 8 * u, 3.2 * u, '#1b1b1b')
    for k in range(7):
        fill_ellipse(ctx, x + side * (1 + k) * u, y - 3.6 * u + (k % 2) * 0.8 * u, 1.4 * u, 0.9 * u, ['#8d5524', '#c68642', '#e0ac69'][k % 3])
    fill_ellipse(ctx, x + side * 4.5 * u, y - 4.2 * u, 1.8 * u, 1.2 * u, '#ffb703')
    fill_ellipse(ctx, x, y, 2.4 * u, 2.4 * u, P.skin)


def _hp_parol(ctx, x, y, u, t, side, P):
    line(ctx, x, y, x, y - 6 * u, 0.8 * u, '#6f4518')
    star(ctx, x, y - 11 * u, 6 * u, 3.2 * u, 5, t * 0.6, '#ffbe0b'); star(ctx, x, y - 11 * u, 3.5 * u, 1.8 * u, 5, -t * 0.6, '#ff006e')
    radial_glow(ctx, x, y - 11 * u, 9 * u, '#ffd166', 0.35)
    fill_ellipse(ctx, x, y, 2.4 * u, 2.4 * u, P.skin)


def _hp_betute(ctx, x, y, u, t, side, P):
    fill_ellipse(ctx, x + side * 4 * u, y - 2.2 * u, 8 * u, 2.6 * u, '#f1faee')
    fill_ellipse(ctx, x + side * 4 * u, y - 4.2 * u, 4.6 * u, 2.6 * u, '#6a994e')
    for k in (-1, 1):
        fill_ellipse(ctx, x + side * 4 * u + k * 2 * u, y - 6.4 * u, 1.1 * u, 1.1 * u, '#ffffff')
    fill_ellipse(ctx, x, y, 2.4 * u, 2.4 * u, P.skin)


_big = lambda f: (lambda c, x, y, u, t, s, P: f(c, x, y, u * 1.5, t, s, P))
E.PROP_DRAW.update(pp_sisig=_big(_hp_sisig), pp_parol=_big(_hp_parol), pp_betute=_big(_hp_betute))
HANDOFF = {3: ('VINCENT', 'pp_sisig', 0.25), 5: ('VINCENT', 'pp_parol', 0.25), 9: ('VINCENT', 'pp_betute', 0.3)}

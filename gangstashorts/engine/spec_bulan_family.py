# BULAN FAMILY INTRO — ANDINGTV Documentary Style
# SKIT_DIR=bulan_family  |  Platform: Facebook Reels (ANDINGTV)
# Style: Tagalog-Filipino documentary, Motor City/Ms. Jackson chibi engine (STYLE_25D)
# Characters: Papa Nog · Bunso · Karl · Kylie · Candy · Mama Ana
# Script by Nemotron · Built by Claude

import os, math
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_compton_common.py')).read())
exec(open(os.path.join(_HERE, 'iconic.py')).read())

PALETTE = 'none'

# ── BACKGROUNDS ───────────────────────────────────────────────────────────────

def manila_home(ctx, t):
    """Warm Filipino living room: capiz-shell window light, rattan accents, wood floor."""
    # sky gradient through the window
    vgrad(ctx, 0, 0, W, 850, [(0, '#ffe8a3'), (1, '#ffd166')])
    # walls
    vgrad(ctx, 0, 0, W, 1300, [(0, '#f7ede2'), (0.6, '#e9c46a'), (1, '#c9a84c')])
    # capiz window
    for wy in range(4):
        for wx in range(6):
            fill_rrect(ctx, 160 + wx * 95, 220 + wy * 95, 85, 85, 8, '#fff8e7', 0.65 + 0.1 * math.sin(t + wx + wy))
    rect(ctx, 155, 215, 580, 390, '#8b6914', 0.0); ctx.set_line_width(10); col(ctx, '#8b6914'); rrect(ctx, 155, 215, 580, 390, 12); ctx.stroke()
    # rattan shelf
    fill_rrect(ctx, 780, 420, 240, 24, 6, '#8b5e3c')
    fill_rrect(ctx, 780, 500, 240, 24, 6, '#8b5e3c')
    fill_rrect(ctx, 780, 580, 240, 24, 6, '#8b5e3c')
    # small frames on shelf
    fill_rrect(ctx, 790, 388, 50, 44, 4, '#fefae0'); fill_rrect(ctx, 850, 382, 44, 44, 4, '#fefae0')
    fill_rrect(ctx, 904, 390, 48, 40, 4, '#fefae0')
    # floor
    for k in range(14):
        rect(ctx, 0, 1300 + k * 44, W, 44, '#c9a84c' if k % 2 == 0 else '#b5893c')
    # baseboard
    rect(ctx, 0, 1295, W, 14, '#8b5e3c')


def doc_studio(ctx, t):
    """Clean documentary interview backdrop: deep teal, soft light circle, text banner area."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#0d3b56'), (1, '#062535')])
    # soft light halo
    for r in range(8, 0, -1):
        fill_ellipse(ctx, 540, 650, r * 90, r * 90, '#1a6b8a', 0.07)
    # decorative horizontal lines
    for k in range(6):
        line(ctx, 80, 300 + k * 170, 1000, 300 + k * 170, 2, '#1a6b8a', 0.4)
    # "BULAN FAMILY" documentary title band
    fill_rrect(ctx, 160, 980, 760, 72, 10, '#c9a84c')
    text(ctx, 'PAMILYANG BULAN', 540, 1016, 44, '#062535')
    # floor
    vgrad(ctx, 0, 1300, W, 620, [(0, '#062535'), (1, '#000000')])
    for k in range(5):
        line(ctx, 0, 1300 + k * 60, W, 1300 + k * 60, 2, '#1a6b8a', 0.3)


BG.update(manila_home=manila_home, doc_studio=doc_studio)
SET_WEATHER.update(manila_home=None, doc_studio=None)
SET_SFX.update(manila_home=None, doc_studio=None)

# ── DOC NAME LOWER-THIRD ──────────────────────────────────────────────────────

def doc_lower(ctx, t, name, title, appear=0.0):
    """Animated lower-third: gold bar slides in with name + title."""
    prog = min(1.0, max(0.0, (t - appear) * 4))
    if prog <= 0:
        return
    bw = int(prog * 580)
    fill_rrect(ctx, 100, 1480, bw, 56, 8, '#c9a84c')
    if prog > 0.5:
        text(ctx, name.upper(), 108 + 4, 1508, 32, '#062535')
    if prog > 0.75 and title:
        text(ctx, title, 108 + 4, 1538, 22, '#3d2b1f')


# ── CHARACTERS ────────────────────────────────────────────────────────────────

DOCNARR = Person('#c8956c', 'bun', '#1a0f0a', female=True, heritage='filipino', build=0.90)
O_DOCNARR = O_(shirt='#fefae0', jacket='#8b5e3c', pants='#3d2b1f', shoes='#5c4033',
               tag='NARRATOR', fit='regular')

PAPABOG = Person('#9c6440', 'short', '#1a0f0a', glasses=True, heritage='filipino', build=1.05)
O_PAPABOG = O_(shirt='#ffffff', jacket='#c0392b', pants='#2c3e50', shoes='#1a0f0a',
               tag='PAPA NOG', fit='regular')

BUNSO = Person('#c8956c', 'long', '#1a0f0a', female=True, heritage='filipino', build=0.88)
O_BUNSO = O_(shirt='#f5f0e8', jacket='#f5f0e8', pants='#8b6914', shoes='#c8956c',
             tag='BUNSO', fit='regular')

KARL = Person('#a0724a', 'short', '#1a0f0a', heritage='filipino', build=1.0)
O_KARL = O_(shirt='#f8f9fa', jacket='#212529', pants='#212529', shoes='#111111',
            hat=('cap', '#111111'), tag='KARL', fit='baggy')

KYLIE = Person('#a0724a', 'ponytail', '#1a0f0a', female=True, heritage='filipino', build=0.88)
O_KYLIE = O_(shirt='#f8f9fa', jacket='#f8f9fa', pants='#4a5240', shoes='#a0724a',
             tag='KYLIE', fit='baggy', tex={'pants': 'camo'})

CANDY = Person('#a0724a', 'long', '#1a0f0a', female=True, heritage='filipino', build=0.90)
O_CANDY = O_(shirt='#f8f9fa', jacket='#111111', pants='#f8f9fa', shoes='#111111',
             tag='CANDY', fit='regular')

MAMAANA = Person('#c8956c', 'bun', '#1a0f0a', female=True, heritage='filipino', build=0.95)
O_MAMAANA = O_(shirt='#f8f9fa', jacket='#c9a84c', pants='#3d2b1f', shoes='#5c4033',
               tag='MAMA ANA', fit='regular', tex={'jacket': 'knit'})

for _n, _pc in [
    ('DOCNARR', (DOCNARR, O_DOCNARR)),
    ('PAPABOG', (PAPABOG, O_PAPABOG)),
    ('BUNSO',   (BUNSO,   O_BUNSO)),
    ('KARL',    (KARL,    O_KARL)),
    ('KYLIE',   (KYLIE,   O_KYLIE)),
    ('CANDY',   (CANDY,   O_CANDY)),
    ('MAMAANA', (MAMAANA, O_MAMAANA)),
]:
    CAST[_n] = _pc
    if _n not in ORDER:
        ORDER.append(_n)

NICK.update(
    DOCNARR='Narrator', PAPABOG='Papa Nog', BUNSO='Bunso',
    KARL='Karl', KYLIE='Kylie', CANDY='Candy', MAMAANA='Mama Ana',
)

# ── LAYOUTS ───────────────────────────────────────────────────────────────────

LAY['narr_c']    = [(540, 1660, 460)]
LAY['papa_c']    = [(540, 1660, 450)]
LAY['bunso_c']   = [(540, 1660, 440)]
LAY['karl_c']    = [(540, 1660, 450)]
LAY['kylie_c']   = [(540, 1660, 440)]
LAY['candy_c']   = [(540, 1660, 450)]
LAY['mamaana_c'] = [(540, 1660, 450)]
LAY['all_six']   = LAY['six']     # (170,1640,320)..(925,1640,320)
LAY['narr_six']  = [(540, 1200, 240)] + list(LAY['six'])   # narrator floats above

# ── SCRIPT / GROUPS ───────────────────────────────────────────────────────────
# Lines (0-7) — Tagalog documentary script (from Nemotron, reviewed by Claude):
# 0  DOCNARR: opener
# 1  PAPABOG: "Hello, ako si Papa Nog…"
# 2  BUNSO:   "Ako si Bunso, CEO ng pamilya…"
# 3  KARL:    "Ako si Karl, ang gwapo ng pamilya…"
# 4  KYLIE:   "Ako si Kylie, dancer ng pamilya…"
# 5  CANDY:   "Ako si Candy, field manager sa Pru Life…"
# 6  MAMAANA: "Ako si Mama Ana, accountant ng pamilya…"
# 7  DOCNARR: closer

VO = ('DOCNARR',)

GROUPS = [
    # Opener — all 6 family revealed
    dict(lines=[0], cast=['PAPABOG', 'BUNSO', 'KARL', 'KYLIE', 'CANDY', 'MAMAANA'],
         vo=VO, lay='all_six', bg='manila_home', hand=(), ex='happy',
         title='PAMILYANG BULAN'),
    # Papa Nog solo
    dict(lines=[1], cast=['PAPABOG'],
         vo=(), lay='papa_c', bg='doc_studio', hand=(), ex='happy',
         title='PAPA NOG · AREA MANAGER'),
    # Bunso solo
    dict(lines=[2], cast=['BUNSO'],
         vo=(), lay='bunso_c', bg='doc_studio', hand=(), ex='cheer',
         title='BUNSO · CEO'),
    # Karl solo
    dict(lines=[3], cast=['KARL'],
         vo=(), lay='karl_c', bg='doc_studio', hand=(), ex='smirk',
         title='KARL · GWAPO'),
    # Kylie solo
    dict(lines=[4], cast=['KYLIE'],
         vo=(), lay='kylie_c', bg='doc_studio', hand=(), ex='cheer',
         title='KYLIE · DANCER'),
    # Candy solo
    dict(lines=[5], cast=['CANDY'],
         vo=(), lay='candy_c', bg='doc_studio', hand=(), ex='happy',
         title='CANDY · PRU LIFE FIELD MGR'),
    # Mama Ana solo
    dict(lines=[6], cast=['MAMAANA'],
         vo=(), lay='mamaana_c', bg='doc_studio', hand=(), ex='happy',
         title='MAMA ANA · ACCOUNTANT'),
    # Closer — all together again
    dict(lines=[7], cast=['PAPABOG', 'BUNSO', 'KARL', 'KYLIE', 'CANDY', 'MAMAANA'],
         vo=VO, lay='all_six', bg='manila_home', hand=(), ex='cheer',
         title='ISANG PAMILYA'),
]

LISTEN = {}
for _G in GROUPS:
    for _i in _G['lines']:
        LISTEN[_i] = {c: _G['ex'] for c in _G['cast'] if c != 'DOCNARR'}
ADDR = {i: None for G in GROUPS for i in G['lines']}

LABELS = {0: ('BULAN FAMILY', 'TAIPEI, TAIWAN')}
VISION = {}
VSPAN  = {}
OPEN_LOOP = {}
SLANG  = {}

HOOK = dict(
    bg='manila_home',
    people=[
        ('PAPABOG', 170, 1640, 320, 'front', 'happy'),
        ('BUNSO',   345, 1655, 330, 'front', 'cheer'),
        ('KARL',    515, 1662, 335, 'front', 'smirk'),
        ('KYLIE',   655, 1662, 335, 'front', 'cheer'),
        ('CANDY',   790, 1652, 330, 'front', 'happy'),
        ('MAMAANA', 925, 1640, 320, 'front', 'happy'),
    ],
    vision=None, vx=540,
    promise=('PAMILYANG BULAN', 'IPINAPAKILALA NAMIN!'),
    rewind='MAKILALA SILA...',
    title='BULAN FAMILY',
)

OUTRO = dict(cta='SUBSCRIBE', cta_sub='para sa susunod na family!', banner='PAMILYANG BULAN', title='ANDINGTV')

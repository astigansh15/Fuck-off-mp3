# MYTH BUSTED #3 - "Ja Rule never had a #1 hit" (SKIT_DIR=myth_jarule)
# Facts: Two Jennifer Lopez songs featuring Ja Rule hit #1 on Billboard Hot 100 (2001, 2002).
# "Can I Get A..." (Jay-Z feat. Ja Rule, 1998 Rush Hour soundtrack) peaked at #19.
# Ja Rule (Jeffrey Atkins) is from Hollis, Queens, New York.
import os, math
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_compton_common.py')).read())
exec(open(os.path.join(_HERE, 'iconic.py')).read())
exec(open(os.path.join(_HERE, 'spec_myth_common.py')).read())

use_iconic('JAY')
PALETTE = 'none'

# -- NARR: female New York host, same look as Myth Busted #2 --
NARR = Person('#8d5524', 'long', '#1b1110', female=True, heritage='black', build=0.95, earrings='hoop_gold')
O_NARR = O_(shirt='#f8f9fa', jacket='#7209b7', pants='#111111', shoes='#111111', tag='MYTH HOST', fit='baggy')

# -- JA RULE: dark skin, fade haircut, early 2000s, gold chain, tank + baggy jeans --
JRULE = Person('#2e1503', 'fade', '#0a0604', heritage='black', build=1.0)
O_JRULE = O_(shirt='#1a1a2e', pants='#2b2d42', shoes='#111111', tag='JA RULE', fit='baggy',
              chain='gold', sleeves='none', tex={'pants': 'denim'})

# -- J. LOPEZ: Latina, long dark hair, 2001 era --
JLOPEZ = Person('#c48c5c', 'long', '#2b1d14', female=True, heritage='latin', build=0.90)
O_JLOPEZ = O_(shirt='#ffd6a5', jacket='#e9c46a', pants='#264653', shoes='#ffffff', tag='J. LOPEZ', fit='slim')

# -- ANDING: OG with LIKE & SUBSCRIBE shirt (copied from mythbusted2) --
ANDING = Person('#a8744f', 'short', '#151010', glasses=True, heritage='east_asian', build=1.05)
O_ANDING = O_(shirt='#f8f9fa', pants='#3d405b', shoes='#c68b59',
              hat=('cap_text', '#d00000', 'NYC', '#ffffff', 'Anton'),
              tag='OG ANDING', chain='gold', fit='baggy', tex={'pants': 'denim'})
O_ANDING['graphic'] = 'subscribe'
O_ANDING['footwear'] = 'boots_leather'

for _n, _pc in (('NARR', (NARR, O_NARR)), ('ANDING', (ANDING, O_ANDING)),
                ('JRULE', (JRULE, O_JRULE)), ('JLOPEZ', (JLOPEZ, O_JLOPEZ))):
    CAST[_n] = _pc
    if _n not in ORDER:
        ORDER.append(_n)

NICK.update(NARR='Host', ANDING='OG', JRULE='Ja', JAY='Hov', JLOPEZ='Lopez')

LAY['host']      = [(540, 1660, 460)]
LAY['host2']     = [(300, 1660, 440), (720, 1650, 430)]
LAY['host3']     = [(250, 1660, 420), (560, 1650, 410), (830, 1640, 400)]
LAY['anding_end'] = [(330, 1665, 470)]


# ============================================================
# BACKGROUNDS
# ============================================================

def _floor(ctx, c1='#2b2d42', c2='#3a3d5c', y0=1300):
    rect(ctx, 0, y0, W, H - y0, c1)
    for k in range(11):
        line(ctx, 0, y0 + k * 60, W, y0 + k * 60, 3, c2, 0.6)


def myth_desk(ctx, t):
    """Myth Busted studio: deep purple wall, spinning MYTH BUSTED sign, floor lights."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#240046'), (1, '#10002b')])
    for k in range(7):
        rect(ctx, 60 + k * 150, 300, 8, 1000, '#7b2cbf', 0.35)
    fill_rrect(ctx, 220, 480, 640, 400, 20, '#111111')
    vgrad(ctx, 240, 500, 600, 360, [(0, '#3a0ca3'), (1, '#7209b7')])
    on = 0.7 + 0.3 * math.sin(t * 5)
    text(ctx, 'MYTH', 540, 620, 92, '#ffffff', outline='#10002b', ow=8)
    ctx.save(); ctx.translate(540, 750); ctx.rotate(-0.12)
    ctx.set_line_width(10); col(ctx, '#ffd60a', on)
    rrect(ctx, -220, -55, 440, 110, 16); ctx.stroke()
    text(ctx, 'BUSTED', 0, 4, 70, '#ffd60a', a=on)
    ctx.restore()
    for k in range(10):
        on2 = (int(t * 4) + k) % 3 == 0
        fill_ellipse(ctx, 120 + k * 93, 1240, 14, 14, '#ffd60a' if on2 else '#5a189a')
    _floor(ctx, '#1b1b3a', '#3c096c')


def hollis(ctx, t):
    """Hollis, Queens, early 2000s: NYC block row with corner stores and deli signs."""
    SS.block_row(ctx, t, sky_kind='day', signs=('HOLLIS AVE', 'QUEENS, NY'), seed=42,
                 stores=[('DELI', '#ffd23f', '#9b2226'), ('BARBER', '#fefae0', '#b5121b'),
                         ('RECORDS', '#1d3557', '#ffd166'), ('CORNER STORE', '#fefae0', '#2d6a4f')])


def chart_room(ctx, t):
    """Radio station / chart room 2001-2002: glowing Billboard #1 chart, gold record on wall."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#0d1b2a'), (1, '#1b2838')])
    # Background wall grid lines
    for k in range(8):
        line(ctx, 0, 400 + k * 110, W, 400 + k * 110, 2, '#1f2d3d', 0.6)
    # Billboard chart panel
    fill_rrect(ctx, 160, 350, 760, 540, 18, '#111c27')
    vgrad(ctx, 175, 365, 730, 510, [(0, '#0d2137'), (1, '#06111f')])
    # Chart header
    fill_rrect(ctx, 170, 358, 740, 60, 12, '#ffd60a')
    text(ctx, 'BILLBOARD HOT 100', 540, 390, 34, '#0d1b2a')
    # Chart bars - top 3 entries
    for i, (rank, lbl, barlen, hilight) in enumerate([
        (1, '#1  NUMBER ONE', 580, True),
        (2, '#2', 420, False),
        (3, '#3', 320, False),
    ]):
        y = 450 + i * 130
        bc = '#ffd60a' if hilight else '#457b9d'
        pulsed = barlen + (20 * math.sin(t * 4) if hilight else 0)
        fill_rrect(ctx, 185, y, int(pulsed), 80, 10, bc, 0.9 if hilight else 0.5)
        text(ctx, lbl, 200 + int(pulsed / 2), y + 44, 28 if hilight else 22,
             '#0d1b2a' if hilight else '#8fa3b1')
    # Pulsing glow behind #1 bar
    if True:
        gl = 0.18 + 0.12 * math.sin(t * 6)
        fill_rrect(ctx, 180, 448, 592, 86, 12, '#ffd60a', gl)
    # Gold record on wall (right)
    fill_ellipse(ctx, 820, 530, 110, 110, '#d4a017')
    fill_ellipse(ctx, 820, 530, 70, 70, '#b08d57')
    fill_ellipse(ctx, 820, 530, 24, 24, '#0d1b2a')
    text(ctx, 'GOLD', 820, 532, 22, '#ffd60a')
    _floor(ctx, '#0a1120', '#152030')


def rush_hour_set(ctx, t):
    """1998 NYC street / movie vibe: film-reel border, 'RUSH HOUR' marquee, night city."""
    SS.block_row(ctx, t, sky_kind='night', signs=('NEW YORK', '1998'), seed=19,
                 stores=[('RUSH HOUR', '#ffd23f', '#9b2226'), ('MOVIE SET', '#1d3557', '#ffd166'),
                         ('SOUNDTRACK', '#fefae0', '#b5121b'), ('RECORDS', '#fefae0', '#9b2226')])


def awards_big(ctx, t):
    """Big stage, 2002: LED wall, confetti, crowd glow."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#03045e'), (1, '#000814')])
    for r in range(8):
        for c in range(12):
            on = (int(t * 6) + r + c) % 5 == 0
            rect(ctx, 30 + c * 86, 260 + r * 100, 80, 94,
                 ('#ffd60a', '#4cc9f0', '#f72585')[(r + c) % 3] if on else '#0d1b2a', 0.85)
    for k in range(4):
        a = 0.13 + 0.05 * math.sin(t * 3 + k)
        x = 140 + k * 270
        poly(ctx, [(x - 25, 200), (x + 25, 200), (x + 200, 1300), (x - 200, 1300)], '#ffffff', a)
    for k in range(28):
        q = (t * 0.35 + k / 28) % 1.0
        rect(ctx, (k * 137) % W, 200 + q * 1100, 12, 6,
             ('#ffd60a', '#f72585', '#4cc9f0', '#ffffff')[k % 4])
    _floor(ctx, '#14213d', '#1d3557')


BG.update(myth_desk=myth_desk, hollis=hollis, chart_room=chart_room,
          rush_hour_set=rush_hour_set, awards_big=awards_big)
SET_WEATHER.update(myth_desk=None, hollis='clear', chart_room=None,
                   rush_hour_set=None, awards_big=None)
SET_SFX.update(myth_desk=None, hollis='car_pass', chart_room=None,
               rush_hour_set='car_pass', awards_big='crowd')


# ============================================================
# VISION BOARDS
# ============================================================

def _vb_no1(ctx, t):
    """Myth claim: 'Never #1' — crossed out."""
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#212529'), (1, '#000000')])
    fill_rrect(ctx, VBX0 + 60, VBY0 + 100, VBX1 - VBX0 - 120, 200, 16, '#1b1b2e')
    text(ctx, 'NEVER #1', 540, VBY0 + 210, 72, '#adb5bd')
    # Big red X over it
    lw = 16
    ctx.set_line_width(lw); col(ctx, '#d00000', 0.9)
    ctx.move_to(VBX0 + 80, VBY0 + 100); ctx.line_to(VBX1 - 80, VBY0 + 300); ctx.stroke()
    ctx.move_to(VBX1 - 80, VBY0 + 100); ctx.line_to(VBX0 + 80, VBY0 + 300); ctx.stroke()
    fill_rrect(ctx, 260, VBY1 - 62, 560, 48, 14, '#ffffff')
    text(ctx, 'THE MYTH', 540, VBY1 - 38, 28, '#d00000')
    ctx.restore()


def _vb_chart1(ctx, t):
    """Chart climbing: arrow rising to #1, glowing gold."""
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#ffd166'), (1, '#f77f00')])
    _rays(ctx, 540, VBY0 + 210, 18, 500, '#ffffff', 0.15, t)
    # Arrow pointing up
    ax, ay = 540, VBY0 + 240
    poly(ctx, [(ax, ay - 130), (ax - 70, ay - 30), (ax - 30, ay - 30),
               (ax - 30, ay + 90), (ax + 30, ay + 90), (ax + 30, ay - 30), (ax + 70, ay - 30)],
         '#d00000', 0.95)
    text(ctx, '#1', 540, VBY0 + 100, 80, '#0d1b2a')
    fill_rrect(ctx, 260, VBY1 - 62, 560, 48, 14, '#ffffff')
    text(ctx, 'BILLBOARD HOT 100', 540, VBY1 - 38, 26, '#d00000')
    ctx.restore()


def _vb_busted3(ctx, t):
    """Myth Busted stamp — gold rays, bouncing MYTH BUSTED text."""
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#ffd166'), (1, '#f77f00')])
    _rays(ctx, 540, VBY0 + 210, 22, 600, '#ffffff', 0.18, t)
    sc = 1.0 + 0.25 * max(0.0, 1 - (t % 3) * 3)
    ctx.save(); ctx.translate(540, VBY0 + 200); ctx.rotate(-0.18); ctx.scale(sc, sc)
    ctx.set_line_width(12); col(ctx, '#d00000', 0.9)
    rrect(ctx, -250, -70, 500, 140, 18); ctx.stroke()
    text(ctx, 'MYTH BUSTED', 0, 4, 66, '#d00000')
    ctx.restore()
    fill_rrect(ctx, 250, VBY1 - 62, 580, 48, 14, '#ffffff')
    text(ctx, 'JA RULE HIT #1 TWICE', 540, VBY1 - 38, 28, '#d00000')
    ctx.restore()


LABELS = {0: ('MYTH BUSTED #3', 'JA RULE — NUMBER ONE?')}
SLANG = {}
VISION = {1: (_vb_no1, 'THE MYTH'), 4: (_vb_chart1, 'SEPTEMBER 2001'), 11: (_vb_busted3, 'THE TRUTH')}
VSPAN = {}
OPEN_LOOP = {3: ('BUT WAS IT TRUE?', 640), 7: ('HOW DID HE BREAK IN?', 640)}
VO = ('NARR',)


# ============================================================
# LIKE & SUBSCRIBE BANNER (copied from mythbusted2)
# ============================================================

def sub_banner(ctx, t, tg, li=None, pos=None):
    x, y, h = (pos or {}).get('ANDING', (330, 1665, 470))
    px, top, bot = x + 0.24 * h, y - 1.55 * h, y - 0.3 * h
    line(ctx, px, top, px, bot, 12, '#6f4518')
    fill_ellipse(ctx, px, top - 8, 14, 14, '#ffd60a')
    fw, fh = 420, 210
    ctx.save(); ctx.new_path()
    ctx.move_to(px, top)
    for k in range(0, fw + 1, 20):
        ctx.line_to(px + k, top + 16 * math.sin(k / 70 - t * 5) * k / fw)
    for k in range(fw, -1, -20):
        ctx.line_to(px + k, top + fh + 16 * math.sin(k / 70 - t * 5) * k / fw)
    ctx.close_path(); col(ctx, '#e63946'); ctx.fill_preserve()
    ctx.set_line_width(6); col(ctx, '#ffffff'); ctx.stroke()
    ctx.restore()
    cx, cy = px + fw / 2, top + fh / 2 + 5 * math.sin(t * 5)
    fill_rrect(ctx, cx - 175, cy - 70, 66, 48, 14, '#ffffff')
    poly(ctx, [(cx - 152, cy - 60), (cx - 152, cy - 32), (cx - 126, cy - 46)], '#e63946')
    text(ctx, 'LIKE &', cx + 20, cy - 44, 44, '#ffffff', outline='#7a0010', ow=5)
    text(ctx, 'SUBSCRIBE', cx, cy + 30, 58, '#ffd60a', outline='#7a0010', ow=6)
    bx, by = cx + 165, cy - 46
    poly(ctx, [(bx - 18, by + 12), (bx - 13, by - 14), (bx, by - 22),
               (bx + 13, by - 14), (bx + 18, by + 12)], '#ffd60a')
    fill_ellipse(ctx, bx, by + 17, 5, 5, '#ffd60a')


# ============================================================
# GROUPS (7 scenes → ~60 s)
# ============================================================
GROUPS = [
    # Hook / intro at myth desk
    dict(lines=[0, 1], cast=['JRULE', 'NARR'], vo=VO, lay='host', bg='myth_desk', hand=(), ex='shock',
         title='MYTH BUSTED #3'),
    # Ja Rule's Queens origins
    dict(lines=[2, 3], cast=['JRULE', 'NARR'], vo=VO, lay='host', bg='hollis', hand=(), ex='serious',
         title='HOLLIS, QUEENS'),
    # The two #1 hits
    dict(lines=[4, 5], cast=['JLOPEZ', 'JRULE', 'NARR'], vo=VO, lay='host2', bg='chart_room', hand=(), ex='cheer',
         title='BILLBOARD HOT 100'),
    # Featured artist, not lead
    dict(lines=[6], cast=['JRULE', 'NARR'], vo=VO, lay='host', bg='chart_room', hand=(), ex='serious',
         title='FEATURED ARTIST'),
    # Rush Hour / Jay-Z feature
    dict(lines=[7, 8], cast=['JAY', 'JRULE', 'NARR'], vo=VO, lay='host2', bg='rush_hour_set', hand=(), ex='happy',
         title='RUSH HOUR (1998)'),
    # Career launch
    dict(lines=[9, 10], cast=['JRULE', 'NARR'], vo=VO, lay='host', bg='rush_hour_set', hand=(), ex='smirk',
         title='THE BREAKOUT'),
    # Myth busted + Anding ending
    dict(lines=[11, 12], cast=['ANDING', 'NARR'], vo=VO, lay='anding_end', bg='myth_desk', hand=(), ex='cheer',
         title='MYTH BUSTED', front=sub_banner),
]

ACT_OVR = {}
LISTEN = {}
for _G in GROUPS:
    for _i in _G['lines']:
        LISTEN[_i] = {
            c: {0: 'shock', 1: 'smirk', 3: 'shock', 4: 'cheer', 5: 'cheer',
                6: 'serious', 7: 'happy', 10: 'smirk', 11: 'cheer'}.get(_i, _G['ex'])
            for c in _G['cast'] if c != 'NARR'
        }
ADDR = {i: None for G in GROUPS for i in G['lines']}

HOOK = dict(
    bg='myth_desk',
    people=[('JRULE', 540, 1660, 460, 'front', 'shock')],
    vision=None, vx=540,
    promise=('JA RULE', 'NEVER HIT #1?!'),
    rewind='THE TRUTH...',
    title='MYTH BUSTED #3',
)
OUTRO = dict(cta='MYTH #4', cta_sub='comment the next myth!', banner='MYTH BUSTED!', title='MYTH BUSTED')

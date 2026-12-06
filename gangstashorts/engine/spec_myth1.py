# HIP-HOP MYTHS #1 - "50 Cent's name is about money" (SKIT_DIR=myth1)
# First-person solo: 50 Cent busts the myth. Facts: he took the nickname of Kelvin Martin (Brooklyn stick-up kid,
# 1964-1987, shot and killed at 23); origin of Martin's nickname is disputed; 50 has called the name a metaphor for change
# and said "it says everything I want it to say... I provide for myself by any means". Martin drawn only as a silhouette.
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_nyc_common.py')).read())
exec(open(os.path.join(_HERE, 'spec_cream_common.py')).read())     # studio set


def queens_block(ctx, t):
    """South Jamaica, Queens: sunny block of houses and stores."""
    SS.block_row(ctx, t, sky_kind='day', signs=('LINDEN BLVD', 'GUY R BREWER'), seed=21,
                 stores=[('DELI', '#ffd23f', '#9b2226'), ('SNEAKERS', '#1d3557', '#ffd166'),
                         ('BARBER', '#fefae0', '#b5121b'), ('CHINESE', '#fefae0', '#9b2226')])


def bk_night(ctx, t):
    """Brooklyn, 1980s, at night."""
    SS.block_row(ctx, t, night=True, signs=('BROOKLYN', '1980s'), seed=5,
                 stores=[('BODEGA', '#ffd23f', '#9b2226'), ('ARCADE', '#3a0ca3', '#f72585'),
                         ('LIQUORS', '#fefae0', '#b5121b'), ('RECORDS', '#1d3557', '#ffd166')])


def bk_memorial(ctx, t):
    """Quiet night street with a candle memorial against a wall (respectful, no jokes)."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#03045e'), (1, '#1b263b')])
    for k in range(40):
        fill_ellipse(ctx, (k * 211) % W, (k * 97) % 520, 1.5, 1.5, '#ffffff', 0.5)
    rect(ctx, 0, 520, W, 780, '#5c3a2e')                    # brick wall
    for r in range(0, 780, 40):
        for c in range(0, W + 80, 80):
            rect(ctx, c - (40 if (r // 40) % 2 else 0), 520 + r, 76, 36, '#6f4436', 0.9)
    radial_glow(ctx, 540, 520, 300, '#ffd166', 0.18)       # street lamp
    rect(ctx, 0, 1300, W, H - 1300, '#3d3d3d')
    for k in range(9):                                     # candles along the wall
        x = 330 + k * 52
        rect(ctx, x - 8, 1230, 16, 50, '#f8f9fa')
        fl = 6 * math.sin(t * 9 + k)
        radial_glow(ctx, x, 1215, 40, '#ffb703', 0.5)
        poly(ctx, [(x - 6, 1230), (x, 1205 + fl * 0.3), (x + 6, 1230)], '#ffb703')
    for k, c in enumerate(('#e63946', '#ffffff', '#ffd166')):     # flowers
        fill_ellipse(ctx, 360 + k * 170, 1290, 22, 14, c, 0.9)
    text(ctx, 'R.I.P.', 540, 760, 70, '#f8f9fa', outline='#1b1b1b', ow=6)
    text(ctx, 'BROOKLYN  1987', 540, 840, 30, '#ffd166', outline='#1b1b1b', ow=5)


BG.update(queens_block=queens_block, bk_night=bk_night, bk_memorial=bk_memorial)

LABELS = {0: ('HIP-HOP MYTHS #1', 'THE NAME "50 CENT"')}
SLANG = {1: ('FIF', "= 50 Cent's nickname", 'QUEENS'), 3: ('STICK-UP KID', '= a robber', 'NEW YORK'),
         8: ('BY ANY MEANS', '= whatever it takes', 'QUEENS'), 10: ('THE HOOD', '= the neighborhood', 'QUEENS')}


# ---------------- vision boards (vivid, detailed) ----------------
def _vclip(ctx):
    ctx.save(); ctx.rectangle(VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0); ctx.clip()


def _vtitle(ctx, s, y=None, size=34, c='#ffffff', o='#1b1b1b'):
    text(ctx, s, 540, VBY0 + 92 if y is None else y, size, c, outline=o, ow=7)


def _rays(ctx, x, y, n, r, c, a, t, spin=0.05):
    for k in range(n):
        an = k * 2 * PI / n + t * spin
        poly(ctx, [(x, y), (x + math.cos(an - 0.07) * r, y + math.sin(an - 0.07) * r),
                   (x + math.cos(an + 0.07) * r, y + math.sin(an + 0.07) * r)], c, a)


def _coin(ctx, x, y, r, t, spin=True, label='50¢'):
    sx = abs(math.cos(t * 2.2)) * 0.85 + 0.15 if spin else 1.0
    ctx.save(); ctx.translate(x, y); ctx.scale(sx, 1)
    radial_glow(ctx, 0, 0, r * 1.5, '#fff3b0', 0.35)
    fill_ellipse(ctx, 0, 0, r, r, '#b08d57'); fill_ellipse(ctx, 0, 0, r * 0.9, r * 0.9, '#d4af37')
    fill_ellipse(ctx, -r * 0.25, -r * 0.3, r * 0.35, r * 0.2, '#fff3b0', 0.45)
    for k in range(36):
        a = k * PI / 18
        line(ctx, math.cos(a) * r * 0.92, math.sin(a) * r * 0.92, math.cos(a) * r, math.sin(a) * r, 2, '#8a6d3b')
    if sx > 0.45:
        text(ctx, label, 0, 4, int(r * 0.62), '#5c4a1e')
    ctx.restore()


def _silhouette(ctx, x, y, s, tag=None, a=1.0):
    """A faceless dark figure (used for Kelvin Martin: never a face, never a likeness)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    fill_ellipse(ctx, 0, -150, 34, 40, '#0b0b12', a)
    fill_rrect(ctx, -48, -112, 96, 130, 30, '#0b0b12', a)
    rect(ctx, -40, 10, 30, 110, '#0b0b12', a); rect(ctx, 10, 10, 30, 110, '#0b0b12', a)
    fill_rrect(ctx, -36, -196, 72, 26, 8, '#0b0b12', a)            # 80s cap
    ctx.restore()
    if tag:
        fill_rrect(ctx, x - 110, y + 125 * s, 220, 40, 10, '#e63946', a)
        text(ctx, tag, x, y + 125 * s + 21, 22, '#ffffff', a=a)


def _vb_myth(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#1b4332'), (0.55, '#2d6a4f'), (1, '#081c15')])
    _rays(ctx, 540, VBY0 + 230, 20, 520, '#b7e4c7', 0.1, t)
    for k in range(10):                                      # falling dollar bills
        q = (t * 0.25 + k / 10) % 1.0
        x = VBX0 + 40 + (k * 83) % (VBX1 - VBX0 - 80); y = VBY0 + q * (VBY1 - VBY0)
        ctx.save(); ctx.translate(x, y); ctx.rotate(math.sin(t * 2 + k) * 0.6)
        fill_rrect(ctx, -34, -16, 68, 32, 4, '#95d5b2', 0.85); text(ctx, '$', 0, 1, 20, '#1b4332'); ctx.restore()
    _coin(ctx, 540, VBY0 + 235, 115, t)
    if (t * 1.2) % 2 > 0.6:                                  # big red X stamps in
        line(ctx, 410, VBY0 + 110, 670, VBY0 + 360, 22, '#e63946', 0.9)
        line(ctx, 670, VBY0 + 110, 410, VBY0 + 360, 22, '#e63946', 0.9)
    fill_rrect(ctx, 250, VBY1 - 64, 580, 50, 14, '#ffffff')
    text(ctx, 'MYTH: "IT\'S ABOUT MONEY"', 540, VBY1 - 39, 26, '#e63946')
    ctx.restore()


def _vb_bk80(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#10002b'), (0.6, '#3c096c'), (1, '#7b2cbf')])
    rnd = random.Random(9); x = VBX0
    while x < VBX1:                                          # 80s Brooklyn skyline with lit windows
        w = rnd.uniform(70, 120); h = rnd.uniform(120, 260)
        rect(ctx, x, VBY1 - 90 - h, w, h, '#240046')
        for wy in range(int(VBY1 - 90 - h + 16), int(VBY1 - 100), 30):
            for wx in range(int(x + 10), int(x + w - 14), 24):
                if rnd.random() < 0.4:
                    rect(ctx, wx, wy, 11, 15, '#ffd166', 0.6 + 0.3 * math.sin(t * 3 + wx))
        x += w + 4
    rect(ctx, VBX0, VBY1 - 90, VBX1 - VBX0, 90, '#2b2d42')
    radial_glow(ctx, 300, VBY1 - 260, 130, '#ffd166', 0.35); rect(ctx, 296, VBY1 - 260, 8, 170, '#495057')
    fill_rrect(ctx, 650, VBY1 - 250, 200, 56, 8, '#f72585', 0.85 + 0.15 * math.sin(t * 7))   # neon
    text(ctx, 'BROOKLYN', 750, VBY1 - 222, 28, '#ffffff')
    _silhouette(ctx, 500, VBY1 - 210, 1.0, 'KELVIN MARTIN')
    _vtitle(ctx, 'THE FIRST "50 CENT"', c='#ffd166')
    ctx.restore()


def _vb_rumor(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#ffe8a3'), (0.5, '#f4a261'), (1, '#9d0208')])
    _rays(ctx, 540, VBY1 - 120, 16, 500, '#ffffff', 0.1, t, 0.03)
    _silhouette(ctx, 540, VBY1 - 140, 0.95)
    for k, (s, x, y) in enumerate((('ROBBED ANYBODY?', 330, VBY0 + 170), ('SMALL GUY?', 760, VBY0 + 230))):
        bob = 6 * math.sin(t * 2 + k)
        fill_rrect(ctx, x - 140, y - 38 + bob, 280, 76, 34, '#ffffff')
        poly(ctx, [(x - 20, y + 36 + bob), (x + 10, y + 36 + bob), (x + (60 if k == 0 else -60), y + 90 + bob)], '#ffffff')
        text(ctx, s, x, y + bob, 26, '#9d0208')
    for k in range(6):                                       # floating question marks
        q = (t * 0.4 + k / 6) % 1.0
        text(ctx, '?', VBX0 + 60 + k * 120, VBY1 - 40 - q * 300, 46, '#ffffff', outline='#9d0208', ow=4, a=1 - q)
    _vtitle(ctx, 'NOBODY KNOWS FOR SURE', y=VBY1 - 36, size=30, c='#ffffff', o='#370617')
    ctx.restore()


def _vb_name(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#03071e'), (1, '#370617')])
    for k in range(9):                                       # studio acoustic foam
        rect(ctx, VBX0 + k * 82, VBY0, 76, VBY1 - VBY0, '#1b1b1b' if k % 2 else '#212529', 0.6)
    on = 0.75 + 0.25 * math.sin(t * 6)
    radial_glow(ctx, 540, VBY0 + 140, 260, '#ff006e', 0.35 * on)
    fill_rrect(ctx, 300, VBY0 + 90, 480, 110, 24, '#ff006e', 0.2)
    text(ctx, '50 CENT', 540, VBY0 + 146, 78, '#ffffff', outline='#ff006e', ow=10, a=on)
    rect(ctx, 535, VBY0 + 250, 10, 150, '#adb5bd')           # mic on a stand
    fill_rrect(ctx, 505, VBY0 + 220, 70, 90, 34, '#6c757d'); fill_rrect(ctx, 512, VBY0 + 228, 56, 74, 28, '#343a40')
    for k in range(5):
        ellipse(ctx, 540, VBY0 + 265, 60 + k * 30 + (t * 40) % 30, 40 + k * 20); ctx.set_line_width(2); col(ctx, '#ffbe0b', 0.4 - k * 0.07); ctx.stroke()
    fill_rrect(ctx, 260, VBY1 - 60, 560, 46, 14, '#ffffff')
    text(ctx, '"IT SAYS EVERYTHING I WANT TO SAY"', 540, VBY1 - 37, 22, '#370617')
    ctx.restore()


def _vb_change(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#023e8a'), (0.5, '#0096c7'), (1, '#caf0f8')])
    radial_glow(ctx, 770, VBY0 + 170, 170, '#fff3b0', 0.6)
    rect(ctx, VBX0, VBY1 - 70, VBX1 - VBX0, 70, '#52796f')
    fill_rrect(ctx, 220, VBY1 - 190, 150, 120, 6, '#6f4436')              # small house ->
    poly(ctx, [(205, VBY1 - 190), (295, VBY1 - 250), (385, VBY1 - 190)], '#3d2b1f')
    rect(ctx, 280, VBY1 - 130, 34, 60, '#2b2d42')
    for k in range(4):                                       # animated arrow
        q = (t * 0.8 + k / 4) % 1.0
        poly(ctx, [(420 + q * 150, VBY1 - 150), (450 + q * 150, VBY1 - 130), (420 + q * 150, VBY1 - 110)], '#ffd166', 1 - q)
    fill_rrect(ctx, 620, VBY1 - 260, 260, 190, 6, '#f8f9fa')              # -> big house with columns
    poly(ctx, [(600, VBY1 - 260), (750, VBY1 - 330), (900, VBY1 - 260)], '#adb5bd')
    for k in range(5):
        rect(ctx, 640 + k * 52, VBY1 - 240, 14, 170, '#dee2e6')
    _coin(ctx, 300, VBY0 + 190, 70, t, label='50¢')
    text(ctx, '=', 430, VBY0 + 192, 70, '#ffffff', outline='#023e8a', ow=6)
    text(ctx, 'CHANGE', 640, VBY0 + 192, 64, '#ffd166', outline='#023e8a', ow=8)
    for k in range(8):                                       # sparkles
        q = (t * 0.7 + k / 8) % 1.0
        star(ctx, 560 + 220 * math.sin(k * 2.3), VBY0 + 130 + 140 * math.cos(k * 1.7), 12 * (1 - q), 5 * (1 - q), 4, t, '#ffffff')
    ctx.restore()


def _vb_busted(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#ffd166'), (1, '#f77f00')])
    _rays(ctx, 540, VBY0 + 210, 22, 600, '#ffffff', 0.18, t)
    _coin(ctx, 540, VBY0 + 210, 100, t)
    sc = 1.0 + 0.25 * max(0.0, 1 - (t % 3) * 3)
    ctx.save(); ctx.translate(540, VBY0 + 220); ctx.rotate(-0.18); ctx.scale(sc, sc)
    ctx.set_line_width(12); col(ctx, '#d00000', 0.9); rrect(ctx, -250, -70, 500, 140, 18); ctx.stroke()
    text(ctx, 'MYTH BUSTED', 0, 4, 66, '#d00000')
    ctx.restore()
    for k in range(14):                                      # confetti
        q = (t * 0.5 + k / 14) % 1.0
        rect(ctx, VBX0 + (k * 53) % (VBX1 - VBX0), VBY0 + q * (VBY1 - VBY0), 12, 6, ['#e63946', '#06d6a0', '#118ab2', '#ffffff'][k % 4])
    fill_rrect(ctx, 230, VBY1 - 62, 620, 48, 14, '#ffffff')
    text(ctx, 'NAME FROM A BROOKLYN LEGEND + "CHANGE"', 540, VBY1 - 38, 21, '#9d0208')
    ctx.restore()


def auto_social(groups, mood=None):      # solo-safe: a lone speaker talks straight to the viewer
    mood = mood or {}
    lis, adr = {}, {}
    for G in groups:
        for i in G['lines']:
            s = LINES[i]['who']
            others = [c for c in G['cast'] if c != s]
            adr[i] = others[0] if others else None
            m = mood.get(i, G.get('ex', 'serious'))
            lis[i] = {c: m for c in others}
    return lis, adr


VISION = {0: (_vb_myth, 'THE MYTH'), 2: (_vb_bk80, 'BROOKLYN, 1980s'), 4: (_vb_rumor, 'WHY "50 CENT"?'),
          7: (_vb_name, 'HE TOOK THE NAME'), 9: (_vb_change, 'THE OTHER MEANING'), 11: (_vb_busted, 'THE TRUTH')}
VSPAN = {}
OPEN_LOOP = {3: ('SO WHY "50 CENT"?', 640), 8: ("BUT THAT'S NOT ALL...", 640)}

GROUPS = [
    dict(lines=[0, 1], **stage(['FIFTY']), bg='queens_block', hand=('point',), ex='smirk', title='HIP-HOP MYTHS #1'),
    dict(lines=[2, 3], **stage(['FIFTY']), bg='bk_night', hand=(), ex='serious', title='BROOKLYN, 1980s'),
    dict(lines=[4, 5], **stage(['FIFTY']), bg='brooklyn', hand=(), ex='serious', title='WHY "50 CENT"?'),
    dict(lines=[6], **stage(['FIFTY']), bg='bk_memorial', hand=(), ex='sad', title='1987'),
    dict(lines=[7, 8], **stage(['FIFTY']), bg='studio', hand=(), ex='serious', title='THE NAME'),
    dict(lines=[9, 10, 11], **stage(['FIFTY']), bg='rooftop', hand=('point',), ex='smirk', title='THE TRUTH'),
]
LISTEN, ADDR = auto_social(GROUPS, {0: 'smirk', 1: 'happy', 6: 'sad', 9: 'smirk', 10: 'cheer', 11: 'smirk'})
HOOK = dict(bg='bk_night', people=[('FIFTY', 540, 1670, 430, 'l', 'serious')],
            vision=None, vx=540, promise=('THE NAME "50 CENT"', "IT'S NOT ABOUT MONEY"), rewind='LET ME TELL YOU...',
            title='WHO WAS THE FIRST 50?')
OUTRO = dict(cta='MYTH #2', cta_sub='comment the next myth!', banner='MYTH #2 NEXT...', title='MYTH BUSTED')

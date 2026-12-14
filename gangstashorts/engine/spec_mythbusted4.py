# MYTH BUSTED #4 - "Eminem accepted his Oscar" (SKIT_DIR=mythbusted4)
# Same package as Myth Busted #2: Sulafat NY narrator (voice only), featured artist on screen, OG Anding LIKE & SUBSCRIBE end.
# Facts: 75th Academy Awards, March 23 2003; "Lose Yourself" (8 Mile) won Best Original Song, the first rap song to win;
# Eminem reportedly did not attend (reportedly believed a rap song could not win); co-writer Luis Resto accepted;
# nominees included Paul Simon and U2; Eminem first performed it at the Oscars in Feb 2020.
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_mythbusted2.py')).read())      # NARR, ANDING, PRESENTER, sub_banner, myth_desk, layouts
use_iconic('EM')
exec(open(os.path.join(_HERE, 'andingtv_env.py')).read())       # ANDINGTV environment engine (cache, motion, animals)
exec(open(os.path.join(_HERE, 'room3d.py')).read())            # ANDINGTV-style 3D rooms + stages
H_FRONT = 430                                                     # Pampanga-style chibi hosts
import random as _rnd, sys
NICK.update(EM='Slim', EM20='Slim', RESTO='Luis', BARBRA='Barbra')
# Eminem at home that night (grey hoodie, black sweatpants) - from the reference photo
O_EM_HOME = O_(shirt='#9aa0a6', pants='#14161a', shoes='#d9d9d9', tag='EMINEM', sleeves='long', tex={'shirt': 'hoodie'})
CAST['EM'] = (CAST['EM'][0], O_EM_HOME)
# Eminem at the 2020 Oscars: black cap, black zip jacket over dark hoodie, gold rope chain, gold watch, beard, mic
EM20 = Person('#f1c27d', 'buzz', '#c9b27a', facial='beard', beard_color='#6b4f2a', build=1.0, heritage='white', eye='#3a6ea5')
O_EM20 = O_(shirt='#1d1f24', jacket='#0e0f12', pants='#0b0c0e', shoes='#111111', hat=('cap', '#101214'), chain='gold', watch=True,
            tag='EMINEM', sleeves='long', tex={'shirt': 'hoodie'})
# Barbra Streisand presenting (blonde, black sheer evening gown)
BARBRA = Person('#f1c27d', 'long_sidepart', '#d8b878', female=True, heritage='white', build=0.95, earrings='stud_silver')
O_BARBRA = O_(shirt='#0e0e10', dress='#0e0e10', pants='#0e0e10', shoes='#111111', tag='BARBRA STREISAND', sleeves='long', fit='regular')
# Luis Resto (co-writer): long dark curly hair, glasses, grey blazer
RESTO = Person('#c9965f', 'waves_long', '#1b1210', glasses=True, heritage='latino', build=1.0)
O_RESTO = O_(shirt='#4a1f3a', jacket='#6b6f78', pants='#2b2b30', shoes='#111111', tag='LUIS RESTO', sleeves='long', collar=True)
for _n, _pc in (('EM20', (EM20, O_EM20)), ('BARBRA', (BARBRA, O_BARBRA)), ('RESTO', (RESTO, O_RESTO))):
    CAST[_n] = _pc
    if _n not in ORDER:
        ORDER.append(_n)
LAY['em_r'] = [(290, 1660, 430)]
LAY['em_c'] = [(540, 1660, 440)]
LAY['duo2'] = [(300, 1660, 430), (780, 1660, 430)]
LAY['stage_c'] = [(540, 1440, 400)]
LAY['stage_duo'] = [(330, 1440, 385), (750, 1440, 385)]


def _audience(ctx, t, seed, y0=None, rows=3, n=None, h=None, acts=('clap', 'cheer', 'clap', 'clap'), seated=True):
    """Theatre audience seen from behind, below the stage lip (never on the stage, never over the presenter): proper
    back-of-head hair (short, bald, bun, ponytail, long, curly, gray), black tux backs and bare-shouldered gowns of every
    skin tone, red velvet seat backs, three rows shrinking toward the stage, clapping and waving hands."""
    lip = 1470                                                                   # stage front edge (gold lip + dark pit)
    rect(ctx, 0, lip, W, H - lip, '#0b0806')
    rect(ctx, 0, lip - 10, W, 12, '#c9a227'); rect(ctx, 0, lip + 2, W, 5, '#6b4f12')
    rng = _rnd.Random(seed)
    skins = ['#f1c27d', '#c68642', '#8d5524', '#e0ac69', '#a8744f', '#6b3e26', '#d9a066', '#ffdbac']
    hairc = ['#1a0f0a', '#3b2314', '#6b4423', '#c9b27a', '#e6c068', '#d6d6d6', '#2b1a12', '#8a3b12']
    gowns = ['#7209b7', '#c1121f', '#0b525b', '#e0aaff', '#1d3557', '#f4a261', '#2b2d42', '#e9c46a']
    rows_ = [(1500, 11, 24), (1538, 13, 21), (1580, 15, 19), (1628, 17, 17), (1682, 19, 15), (1742, 22, 13), (1810, 25, 12), (1886, 28, 10)]
    for row, (hy, r, cnt) in enumerate(rows_):                                   # dense rows from the photo, shrinking to the stage
        rect(ctx, 0, hy + r * 1.6, W, r * 1.1, '#5a0b16')                         # the red seat row behind this one
        dx = W / cnt
        for i in range(cnt):
            x = dx * (i + 0.5) + (dx * 0.5 if row % 2 else 0) + rng.uniform(-4, 4)
            if abs(x - 540) < r * 1.2 or x > W + 20:                              # centre aisle (stairs to the stage)
                continue
            fem = rng.random() < 0.45
            sk = rng.choice(skins); hc = rng.choice(hairc)
            style = rng.choice(['bun', 'long', 'ponytail', 'curly', 'bob'] if fem else ['short', 'short', 'bald', 'curly', 'gray', 'fade'])
            if style == 'gray':
                hc = '#cfcfcf'
            act = acts[(i + row) % len(acts)] if seated else 'cheer'
            ph = i * 0.9 + row * 0.6
            sh_w = r * 2.5; sy = hy + r * 0.95
            # shoulders / back
            if fem:
                fill_rrect(ctx, x - sh_w / 2, sy, sh_w, r * 2.2, r * 0.7, sk)                         # bare shoulders
                fill_rrect(ctx, x - sh_w / 2 + 2, sy + r * 0.7, sh_w - 4, r * 2, r * 0.5, rng.choice(gowns))
                line(ctx, x - r * 0.5, sy + r * 0.75, x - r * 0.35, sy + r * 0.05, 2, '#000000', 0.25)
            else:
                fill_rrect(ctx, x - sh_w / 2, sy, sh_w, r * 2.4, r * 0.7, '#121214')                   # tux jacket back
                line(ctx, x, sy + r * 0.6, x, sy + r * 2.4, 1.5, '#2a2a2e', 0.8)                       # centre seam
                fill_rrect(ctx, x - r * 0.42, sy - r * 0.08, r * 0.84, r * 0.3, 3, '#f8f9fa')            # white collar
            fill_rrect(ctx, x - r * 0.32, hy + r * 0.5, r * 0.64, r * 0.55, 3, sk)                        # neck
            # hands: clapping in front of the face, or waving up high
            if act == 'cheer':
                for sg in (-1, 1):
                    wv = 0.25 * math.sin(t * 6 + ph + sg)
                    ex, ey = x + sg * sh_w * 0.45, sy + r * 0.2
                    hx, hy2 = ex + sg * r * (0.6 + wv), hy - r * (1.9 + 0.2 * math.sin(t * 5 + ph))
                    line(ctx, ex, ey, hx, hy2, r * 0.42, '#121214' if not fem else sk)
                    fill_ellipse(ctx, hx, hy2, r * 0.3, r * 0.34, sk)
            else:
                k = abs(math.sin(t * 7 + ph)); gap = r * (0.15 + 0.45 * k)
                for sg in (-1, 1):
                    ex, ey = x + sg * sh_w * 0.42, sy + r * 0.4
                    hx, hy2 = x + sg * (r * 1.05 + gap), hy - r * 0.15
                    line(ctx, ex, ey, hx, hy2, r * 0.42, '#121214' if not fem else sk)
                    fill_ellipse(ctx, hx, hy2, r * 0.28, r * 0.33, sk)
            # back of the head: ears, then hair covering the skull in the right style
            for sg in (-1, 1):
                fill_ellipse(ctx, x + sg * r * 0.95, hy + r * 0.1, r * 0.2, r * 0.3, sk)
            fill_ellipse(ctx, x, hy, r, r * 1.08, sk)
            if style == 'bald':
                fill_ellipse(ctx, x - r * 0.3, hy - r * 0.4, r * 0.3, r * 0.2, '#ffffff', 0.25)
            elif style in ('short', 'gray', 'fade'):
                fill_ellipse(ctx, x, hy - r * 0.12, r * 1.02, r * 0.98, hc)
                if style == 'fade':
                    rect(ctx, x - r * 0.9, hy + r * 0.5, r * 1.8, r * 0.3, _r3_mix(hc, sk, 0.5))
            elif style == 'curly':
                for a_ in range(9):
                    an = math.pi * (0.9 + a_ * 1.2 / 8)
                    fill_ellipse(ctx, x + r * 0.85 * math.cos(an), hy - r * 0.1 + r * 0.85 * math.sin(an), r * 0.42, r * 0.42, hc)
                fill_ellipse(ctx, x, hy - r * 0.1, r * 0.95, r * 1.0, hc)
            elif style == 'bun':
                fill_ellipse(ctx, x, hy - r * 0.05, r * 1.04, r * 1.08, hc); fill_ellipse(ctx, x, hy - r * 0.95, r * 0.45, r * 0.4, hc)
            elif style == 'ponytail':
                fill_ellipse(ctx, x, hy - r * 0.05, r * 1.04, r * 1.08, hc)
                fill_rrect(ctx, x - r * 0.22, hy + r * 0.3, r * 0.44, r * 1.4, r * 0.2, hc)
            elif style == 'bob':
                fill_rrect(ctx, x - r * 1.08, hy - r * 1.05, r * 2.16, r * 1.85, r * 0.8, hc)
            else:                                                                   # long hair over the shoulders
                fill_ellipse(ctx, x, hy - r * 0.05, r * 1.06, r * 1.1, hc)
                fill_rrect(ctx, x - r * 1.0, hy, r * 2.0, r * 2.0, r * 0.6, hc)
            fill_ellipse(ctx, x - r * 0.35, hy - r * 0.55, r * 0.35, r * 0.18, '#ffffff', 0.12)       # stage-light sheen
            if seated:                                                                                # red velvet seat back
                fill_rrect(ctx, x - sh_w * 0.62, sy + r * 1.25, sh_w * 1.24, r * 2.2, r * 0.5, '#7a0f1c')
                fill_rrect(ctx, x - sh_w * 0.62 + 3, sy + r * 1.25 + 3, sh_w * 1.24 - 6, r * 0.35, r * 0.2, '#a4162a')
    rect(ctx, 0, lip, W, 40, '#fff3b0', 0.06)                                    # stage spill on the first row
    rect(ctx, 520, lip, 40, H - lip, '#2a1a10', 0.85)                             # aisle carpet with step lights
    for k in range(6):
        fill_ellipse(ctx, 530, lip + 30 + k * 72, 3, 3, '#ffd166'); fill_ellipse(ctx, 550, lip + 30 + k * 72, 3, 3, '#ffd166')
    for cx_, fc in ((70, 1), (1010, -1)):                                          # camera operators at the stage edge
        fill_ellipse(ctx, cx_, 1482, 15, 16, '#2b1a12'); fill_rrect(ctx, cx_ - 20, 1494, 40, 60, 10, '#121214')
        fill_rrect(ctx, cx_ + fc * 6 - 22, 1472, 44, 26, 4, '#1b1c20'); fill_ellipse(ctx, cx_ + fc * 30, 1485, 9, 9, '#3a86ff', 0.9)
        fill_ellipse(ctx, cx_ - fc * 18, 1475, 3, 3, '#ff3b3b', 0.6 + 0.4 * math.sin(t * 6))     # tally light


def _statue(ctx, x, y, s, t, glow=True):
    """Original golden award statuette: knight-like figure, arms crossed on a sword, on a film-reel base."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s / 340.0, s / 340.0)
    if glow:
        radial_glow(ctx, 0, -170, 260, '#fff3b0', 0.40 + 0.08 * math.sin(t * 4))
    gold, hi, sh = '#f4c20d', '#fff3b0', '#a87400'
    fill_ellipse(ctx, 0, -2, 96, 18, '#4a3500')                              # base: reel disc
    fill_rrect(ctx, -86, -48, 172, 46, 10, '#2a2a2e')
    for k in range(6):
        fill_ellipse(ctx, -64 + k * 25.6, -26, 7, 7, '#d4a017')
    fill_rrect(ctx, -40, -86, 80, 40, 8, '#d4a017')
    fill_rrect(ctx, -26, -116, 52, 34, 8, gold)                              # feet block
    poly(ctx, [(-26, -116), (26, -116), (22, -190), (-22, -190)], gold)      # legs
    poly(ctx, [(-24, -190), (24, -190), (32, -270), (-32, -270)], gold)      # torso
    fill_ellipse(ctx, 0, -300, 22, 27, gold)                                  # head
    line(ctx, -30, -262, -12, -226, 15, gold); line(ctx, 30, -262, 12, -226, 15, gold)   # arms crossed
    line(ctx, 0, -330, 0, -140, 10, '#ffe27a')                               # sword
    line(ctx, -16, -176, 16, -176, 8, '#ffe27a')
    fill_rrect(ctx, -12, -262, 6, 62, 3, hi, 0.55)                           # highlight
    fill_rrect(ctx, 18, -262, 5, 62, 2, sh, 0.5)
    ctx.restore()


def _stage_spots(ctx, t, c='#fff3b0'):
    for k in range(4):
        a = 0.12 + 0.06 * math.sin(t * 2 + k)
        x = 180 + k * 240 + 60 * math.sin(t * 0.8 + k)
        poly(ctx, [(x - 20, 250), (x + 20, 250), (x + 160, 1300), (x - 160, 1300)], c, a)


R3_VY, R3_EYE = 1000.0, 2.2          # camera on chibi scale: cast feet at y 1660 ~ Z 3.3 m


# ----------------------------------------------------------------- 3D AWARD STAGE (2003 + 2020)
def _stage_shell(ctx, pal):
    """Stage in one-point perspective: glossy deck, side drapes, receding gold portals, LED wall, overhead truss."""
    bg, drape, gold, deck, deck2 = pal
    vgrad(ctx, 0, 0, W, H, [(0, bg), (1, _r3_mix(bg, '#000000', 0.5))])
    Xs, Zb = 5.2, 12.0
    for sgn in (-1, 1):                                                         # side drapes with folds
        X = sgn * Xs
        r3_quad(ctx, [r3(X, 0, 1.0), r3(X, 0, Zb), r3(X, 7.5, Zb), r3(X, 7.5, 1.0)], drape, lw=0)
        Z = 1.3
        while Z < Zb:
            a, b = r3(X, 0, Z), r3(X, 7.5, Z)
            line(ctx, a[0], a[1], b[0], b[1], 3, _r3_mix(drape, '#000000', 0.35), 0.6)
            Z *= 1.12
    r3_quad(ctx, [r3(-Xs, 0, 1.0), r3(Xs, 0, 1.0), r3(Xs, 0, Zb), r3(-Xs, 0, Zb)], deck, lw=0)     # glossy deck
    X = -Xs
    while X <= Xs:
        a, b = r3(X, 0, Zb), r3(X, 0, 1.0)
        line(ctx, a[0], a[1], b[0], b[1], 1.5, deck2, 0.45); X += 0.6
    for Z in (2.5, 3.2, 4.2, 5.6, 7.5, 10.0):
        a, b = r3(-Xs, 0, Z), r3(Xs, 0, Z); line(ctx, a[0], a[1], b[0], b[1], 1.2, deck2, 0.3)
    for Z, Xp, Yp, wdt in ((10.5, 4.2, 6.2, 0.45), (8.0, 4.5, 6.6, 0.5), (6.0, 4.8, 7.0, 0.55)):  # gold portals
        for sgn in (-1, 1):
            r3_box(ctx, sgn * Xp - wdt / 2, sgn * Xp + wdt / 2, 0, Yp, Z, Z + 0.3, gold, shadow=False)
        r3_box(ctx, -Xp - wdt / 2, Xp + wdt / 2, Yp, Yp + wdt, Z, Z + 0.3, gold, shadow=False)
        for k in range(1, 9):                                                   # bulb dots on the portal
            p = r3(-Xp + 2 * Xp * k / 9, Yp + wdt / 2, Z)
            fill_ellipse(ctx, p[0], p[1], 3, 3, '#fff3b0', 0.9)
    tl, br = r3(-4.0, 6.0, Zb), r3(4.0, 0.7, Zb)                                # LED wall frame
    fill_rrect(ctx, tl[0] - 8, tl[1] - 8, br[0] - tl[0] + 16, br[1] - tl[1] + 16, 6, '#0b0b0e')
    for Y in (6.9, 7.4):                                                        # overhead truss with lattice
        a, b = r3(-Xs, Y, 4.5), r3(Xs, Y, 4.5); line(ctx, a[0], a[1], b[0], b[1], 5, '#2b2d33')
    X = -Xs
    while X < Xs:
        a, b = r3(X, 6.9, 4.5), r3(X + 0.5, 7.4, 4.5); line(ctx, a[0], a[1], b[0], b[1], 3, '#3a3d45')
        a, b = r3(X + 0.5, 6.9, 4.5), r3(X + 1.0, 7.4, 4.5); line(ctx, a[0], a[1], b[0], b[1], 3, '#3a3d45'); X += 1.0


def _stage_beams(ctx, t, c, n=6):
    """Moving-head lights on the truss: cones sweep the deck, haze, hot spots on the floor."""
    for k in range(n):
        X = -4.5 + 9.0 * k / (n - 1)
        src = r3(X, 6.8, 4.5)
        fx = X * 0.4 + 2.2 * math.sin(t * 0.7 + k * 1.3); fz = 4.5 + 1.2 * math.cos(t * 0.5 + k)
        hit = r3(fx, 0, fz)
        a = 0.10 + 0.05 * math.sin(t * 1.7 + k)
        poly(ctx, [(src[0] - 8, src[1]), (src[0] + 8, src[1]), (hit[0] + 120, hit[1]), (hit[0] - 120, hit[1])], c, a)
        fill_ellipse(ctx, hit[0], hit[1], 120, 26, c, a * 1.4)
        fill_rrect(ctx, src[0] - 11, src[1] - 10, 22, 20, 4, '#1b1c20'); fill_ellipse(ctx, src[0], src[1] + 8, 7, 5, '#ffffff', 0.9)
    rect(ctx, 0, 0, W, H, c, 0.035 + 0.015 * math.sin(t * 0.6))                # haze


def _lectern3d(ctx, t, X0=-1.85, Z=5.3):
    r3_shadow(ctx, X0, X0 + 0.9, Z, Z + 0.4)
    r3_face(ctx, 'left' if X0 > 0 else 'right', X0, X0 + 0.9, 0, 1.1, Z, Z + 0.4, '#d9ecf2', a=0.35)
    P = r3_face(ctx, 'front', X0, X0 + 0.9, 0, 1.1, Z, Z, '#e6f4f8', a=0.38)
    r3_face(ctx, 'top', X0 - 0.05, X0 + 0.95, 1.1, 1.16, Z - 0.05, Z + 0.4, '#f1e6cf')
    r3_face(ctx, 'front', X0 - 0.05, X0 + 0.95, 1.1, 1.16, Z - 0.05, Z - 0.05, '#e8dcc2')
    a, b = r3(X0 + 0.45, 1.16, Z + 0.1), r3(X0 + 0.45, 1.55, Z + 0.05)
    line(ctx, a[0], a[1], b[0], b[1], 5, '#111111'); fill_ellipse(ctx, b[0], b[1], 11, 8, '#111111')      # mic
    e = r3(X0 + 0.25, 1.17, Z + 0.15); fill_rrect(ctx, e[0], e[1] - 10, 46, 12, 2, '#e9c46a')               # gold envelope
    cx = (P[0][0] + P[1][0]) / 2; text(ctx, '2003', cx, (P[0][1] + P[2][1]) / 2, 30, '#c9a227', a=0.8)


def _oscar_static(ctx):
    _stage_shell(ctx, ('#2a1205', '#8a2c0a', '#d4a017', '#1c0d05', '#6b3a12'))
    tl, br = r3(-4.0, 6.0, 12.0), r3(4.0, 0.7, 12.0)
    vgrad(ctx, tl[0], tl[1], br[0] - tl[0], br[1] - tl[1], [(0, '#6b3a12'), (0.55, '#c8781c'), (1, '#4a2208')])
    for k, r in enumerate((300, 230, 160)):                                     # gold arch rings on the LED wall
        ctx.save(); ctx.new_path(); ctx.arc(540, br[1], r, math.pi, 2 * math.pi); ctx.set_line_width(14)
        col(ctx, ('#f4a261', '#e9c46a', '#ffd166')[k], 0.8); ctx.stroke(); ctx.restore()
    p = r3(0, 6.2, 12.0); fill_rrect(ctx, p[0] - 300, p[1] - 70, 600, 56, 8, '#d4a017')
    text(ctx, 'MOVIE MUSIC AWARDS  2003', p[0], p[1] - 42, 34, '#2b1503')
    st = r3(1.9, 0, 5.2)                                                         # statue plinth
    r3_box(ctx, 1.55, 2.25, 0, 0.75, 5.0, 5.5, '#1b1b1f', top='#2c2c31')


def oscar_stage(ctx, t):
    """2003 ceremony in 3D: amber stage, receding gold portals, LED wall with gold arches, moving lights, a clear lectern
    with the mic and the gold envelope, the golden statuette on a plinth, formal audience in the foreground."""
    av_cached(ctx, 'mb4_oscar03', _oscar_static)
    tl, br = r3(-4.0, 6.0, 12.0), r3(4.0, 0.7, 12.0)
    for k in range(10):                                                         # LED shimmer
        x = tl[0] + (br[0] - tl[0]) * ((k * 0.11 + t * 0.05) % 1.0)
        rect(ctx, x, tl[1], 18, br[1] - tl[1], '#fff3b0', 0.07)
    _stage_beams(ctx, t, '#ffe8a3')
    p = r3(1.9, 0.75, 5.25); _statue(ctx, p[0], p[1], 300, t)
    _lectern3d(ctx, t)
    _audience(ctx, t, 11)


def _oscar20_static(ctx):
    _stage_shell(ctx, ('#04070d', '#0d1b2a', '#c9a227', '#080c14', '#1f3149'))


def oscar_2020(ctx, t):
    """2020 performance in 3D: LED wall pixels chasing, gold rings glowing on the deck, cool moving lights, crowd up."""
    av_cached(ctx, 'mb4_oscar20', _oscar20_static)
    tl, br = r3(-4.0, 6.0, 12.0), r3(4.0, 0.7, 12.0)
    cw, ch = (br[0] - tl[0]) / 14, (br[1] - tl[1]) / 8
    for r in range(8):
        for c in range(14):
            on = (int(t * 6) + r * 2 + c) % 7 == 0
            rect(ctx, tl[0] + c * cw + 2, tl[1] + r * ch + 2, cw - 4, ch - 4, ('#ffd60a', '#4cc9f0')[(r + c) % 2] if on else '#0f1b2d', 0.9)
    for k, R in enumerate((1.2, 1.9, 2.6)):                                    # gold rings on the floor in perspective
        pts = [r3(R * math.cos(a), 0.01, 5.6 + R * 0.55 * math.sin(a)) for a in [i * 2 * math.pi / 48 for i in range(49)]]
        ctx.new_path(); ctx.move_to(*pts[0])
        for q in pts[1:]:
            ctx.line_to(*q)
        ctx.set_line_width(7 - k * 1.5); col(ctx, '#ffd60a', (0.85 - 0.2 * k) * (0.8 + 0.2 * math.sin(t * 4 + k))); ctx.stroke()
    _stage_beams(ctx, t, '#cfe8ff')
    _audience(ctx, t, 29, acts=('cheer', 'cheer', 'clap', 'cheer'), seated=False)


def _leather(ctx, x, y, w, h, r, base='#2a1d17', hi='#4a3328'):
    fill_rrect(ctx, x, y, w, h, r, base)
    fill_rrect(ctx, x + w * 0.08, y + h * 0.08, w * 0.84, h * 0.22, r * 0.6, hi, 0.55)


# ----------------------------------------------------------------- EMINEM'S LIVING ROOM IN 3D (from the photo)
_RX, _RC, _RZ = 2.8, 3.0, 6.5           # half width, ceiling, back wall (metres)


def _home_back(ctx):
    r3_room(ctx, _RX, _RC, _RZ, '#ece2cc', '#d8cbb0', '#f3ede0', '#9c8b76', trim='#f7f3ea', floor_lines=('carpet', '#7d6d5a'))
    # wall panel lines (wainscot rail) on the back wall
    a, b = r3(-_RX, 0.95, _RZ), r3(_RX, 0.95, _RZ); line(ctx, a[0], a[1], b[0], b[1], 3, '#f7f3ea'); line(ctx, a[0], a[1] + 3, b[0], b[1] + 3, 1.2, '#b7a98c')
    # white panel door (back, centre-right)
    r3_face(ctx, 'front', 0.22, 1.22, 0, 2.2, _RZ, _RZ, '#e2dccd')
    P = r3_face(ctx, 'front', 0.3, 1.14, 0, 2.12, _RZ - 0.01, _RZ - 0.01, '#f6f2e9')
    for (y0, y1) in ((1.2, 2.0), (0.15, 1.05)):
        for (x0, x1) in ((0.38, 0.69), (0.75, 1.06)):
            q = [r3(x0, y0, _RZ - 0.02), r3(x1, y0, _RZ - 0.02), r3(x1, y1, _RZ - 0.02), r3(x0, y1, _RZ - 0.02)]
            ctx.new_path(); ctx.move_to(*q[0]); [ctx.line_to(*u) for u in q[1:]]; ctx.close_path(); ctx.set_line_width(2.5); col(ctx, '#d6cfbf'); ctx.stroke()
    k = r3(1.04, 1.0, _RZ - 0.03); fill_ellipse(ctx, k[0], k[1], 5, 5, '#c9a227')
    # window (back right) recess + sill (glass + curtains are animated)
    r3_face(ctx, 'front', 1.5, 2.65, 0.85, 2.3, _RZ, _RZ, '#f7f3ea')
    r3_box(ctx, 1.45, 2.7, 0.8, 0.88, _RZ - 0.22, _RZ, '#f4efe4', shadow=False)
    # framed gold record over the TV, family photo over the mantel, landscape by the door, wall clock above the door
    r3_face(ctx, 'front', -1.55, -0.65, 1.55, 2.35, _RZ - 0.02, _RZ - 0.02, '#1d1d1d')
    r3_face(ctx, 'front', -1.48, -0.72, 1.62, 2.28, _RZ - 0.03, _RZ - 0.03, '#2c2c2c', lw=0)
    c = r3(-1.25, 1.95, _RZ - 0.04); fill_ellipse(ctx, c[0], c[1], 40, 40, '#e0b22b'); fill_ellipse(ctx, c[0], c[1], 29, 29, '#c99a1a'); fill_ellipse(ctx, c[0], c[1], 7, 7, '#2c2c2c')
    pl = r3(-0.85, 1.72, _RZ - 0.04); fill_rrect(ctx, pl[0] - 16, pl[1] - 8, 30, 16, 2, '#d9d2c3')
    r3_face(ctx, 'front', -2.6, -2.05, 1.6, 2.2, _RZ - 0.02, _RZ - 0.02, '#3b2a1c')
    r3_face(ctx, 'front', -2.54, -2.11, 1.66, 2.14, _RZ - 0.03, _RZ - 0.03, '#9fb7c9', lw=0)
    for i, cc in enumerate(('#c1121f', '#ffffff', '#1d3557')):
        h_ = r3(-2.45 + i * 0.15, 1.95, _RZ - 0.04); fill_ellipse(ctx, h_[0], h_[1], 6, 7, '#f1c27d')
        b_ = r3(-2.45 + i * 0.15, 1.75, _RZ - 0.04); fill_rrect(ctx, b_[0] - 6, b_[1] - 10, 12, 22, 4, cc)
    r3_face(ctx, 'front', 1.55, 2.65, 2.42, 2.85, _RZ - 0.02, _RZ - 0.02, '#b8860b')
    r3_face(ctx, 'front', 1.6, 2.6, 2.47, 2.8, _RZ - 0.03, _RZ - 0.03, '#7d9d6a', lw=0)
    cl = r3(0.72, 2.55, _RZ - 0.02); fill_ellipse(ctx, cl[0], cl[1], 22, 22, '#3b2a1c'); fill_ellipse(ctx, cl[0], cl[1], 18, 18, '#fbf7ee')
    # brick fireplace on the back-left corner: firebox, mantel, chimney breast up to the ceiling
    r3_box(ctx, -2.8, -1.85, 0, 1.15, _RZ - 0.45, _RZ, '#9a4a35', side='#7d3a29', shadow=False)
    q = r3_face(ctx, 'front', -2.8, -1.85, 0, 1.15, _RZ - 0.45, _RZ - 0.45, '#9a4a35')
    for yb in [i * 0.11 for i in range(11)]:
        a, b = r3(-2.8, yb, _RZ - 0.45), r3(-1.85, yb, _RZ - 0.45); line(ctx, a[0], a[1], b[0], b[1], 1.5, '#6e3022', 0.8)
        for xb in [-2.8 + j * 0.22 + (0.11 if int(yb / 0.11) % 2 else 0) for j in range(5)]:
            if -2.8 < xb < -1.85:
                a, b = r3(xb, yb, _RZ - 0.45), r3(xb, yb + 0.11, _RZ - 0.45); line(ctx, a[0], a[1], b[0], b[1], 1.5, '#6e3022', 0.8)
    r3_face(ctx, 'front', -2.58, -2.07, 0, 0.72, _RZ - 0.46, _RZ - 0.46, '#1b1311')                          # firebox
    r3_box(ctx, -2.9, -1.75, 1.15, 1.25, _RZ - 0.55, _RZ, '#3b2a1c', shadow=False)                          # mantel
    r3_box(ctx, -2.8, -2.0, 1.25, _RC, _RZ - 0.3, _RZ, '#a65a43', side='#7d3a29', shadow=False)             # chimney breast
    for i, cc in enumerate(('#c9a227', '#e9ecef', '#6a994e')):                                               # mantel things
        m_ = r3(-2.65 + i * 0.25, 1.25, _RZ - 0.3); fill_rrect(ctx, m_[0] - 7, m_[1] - 26, 14, 26, 3, cc)
    # black TV stand with a VCR and tapes, CRT TV on top with the cable box
    r3_box(ctx, -1.6, -0.3, 0, 0.55, _RZ - 0.55, _RZ - 0.05, '#151515', top='#2a2a2a')
    s1 = r3(-1.5, 0.45, _RZ - 0.55); s2 = r3(-0.85, 0.33, _RZ - 0.55); fill_rrect(ctx, s1[0], s1[1], s2[0] - s1[0], s2[1] - s1[1], 3, '#2b2b2b')
    fill_ellipse(ctx, s2[0] - 8, (s1[1] + s2[1]) / 2, 3, 3, '#39ff14')
    for i in range(3):
        t1 = r3(-1.5 + i * 0.22, 0.27, _RZ - 0.55); t2 = r3(-1.33 + i * 0.22, 0.06, _RZ - 0.55)
        fill_rrect(ctx, t1[0], t1[1], t2[0] - t1[0], t2[1] - t1[1], 2, ('#222', '#2d2d2d', '#1a1a1a')[i])
    r3_box(ctx, -1.48, -0.42, 0.55, 1.28, _RZ - 0.5, _RZ - 0.1, '#1f1f22', top='#34343a', shadow=False)      # CRT body
    r3_box(ctx, -1.25, -0.65, 1.28, 1.36, _RZ - 0.42, _RZ - 0.15, '#151515', shadow=False)                   # cable box
    # plant in the right corner, rug, soda spill stain
    pc = r3(2.55, 0, _RZ - 0.35); m = r3_s(_RZ - 0.35)
    poly(ctx, [(pc[0] - 0.2 * m, pc[1] - 0.42 * m), (pc[0] + 0.2 * m, pc[1] - 0.42 * m), (pc[0] + 0.15 * m, pc[1]), (pc[0] - 0.15 * m, pc[1])], '#9c6644')
    for i in range(9):
        a_ = -1.2 + i * 0.3
        fill_ellipse(ctx, pc[0] + math.sin(a_) * 0.3 * m, pc[1] - 0.42 * m - (0.35 + 0.4 * math.cos(a_)) * m, 0.08 * m, 0.2 * m, '#2d6a4f' if i % 2 else '#40916c')
    r3_quad(ctx, [r3(-1.3, 0.005, 3.6), r3(2.3, 0.005, 3.6), r3(2.3, 0.005, 5.7), r3(-1.3, 0.005, 5.7)], '#7a2e2e', lw=1.5)
    r3_quad(ctx, [r3(-1.15, 0.006, 3.75), r3(2.15, 0.006, 3.75), r3(2.15, 0.006, 5.55), r3(-1.15, 0.006, 5.55)], '#a24936', lw=0)
    for i in range(6):
        a, b = r3(-1.15, 0.007, 3.75 + i * 0.36), r3(2.15, 0.007, 3.75 + i * 0.36); line(ctx, a[0], a[1], b[0], b[1], 2, '#e9c46a', 0.5)
    st = r3(-0.9, 0.008, 3.85); fill_ellipse(ctx, st[0], st[1], 34, 9, '#5a1e14', 0.55)                     # soda spill
    # lamp-side end table + floor lamp
    r3_box(ctx, 2.2, 2.75, 0, 0.6, 4.7, 5.2, '#6a4226', top='#8b5a35')
    lb = r3(2.45, 0.6, 4.95); lt = r3(2.45, 1.55, 4.95)
    line(ctx, lb[0], lb[1], lt[0], lt[1], 4, '#3b2a1c')
    poly(ctx, [(lt[0] - 38, lt[1] + 34), (lt[0] + 38, lt[1] + 34), (lt[0] + 26, lt[1] - 14), (lt[0] - 26, lt[1] - 14)], '#f4e3c1')


def _home_sofa(ctx):
    """Dark leather sofa with rolled arms (3D boxes), beige pillow, coffee table with the snack spread."""
    L, Lt, Ls = '#3a281f', '#57402f', '#24180f'
    Z0, Z1 = 4.35, 5.25
    r3_shadow(ctx, 0.15, 2.45, Z0, Z1, a=0.35)
    r3_box(ctx, 0.35, 2.25, 0.12, 0.95, Z1 - 0.28, Z1, '#2e2019', top='#45302a', shadow=False)               # back
    for X0, X1 in ((0.4, 1.3), (1.32, 2.2)):                                                                 # back cushions
        r3_box(ctx, X0, X1, 0.42, 0.88, Z1 - 0.45, Z1 - 0.28, '#33231b', top='#4a3328', shadow=False)
    r3_box(ctx, 0.35, 2.25, 0.0, 0.42, Z0 + 0.05, Z1, L, top=Lt, shadow=False)                               # base + seat
    for X0, X1 in ((0.38, 1.3), (1.32, 2.22)):                                                               # seat cushions
        r3_face(ctx, 'top', X0, X1, 0.42, 0.47, Z0 + 0.06, Z1 - 0.45, '#5a4232')
        r3_face(ctx, 'front', X0, X1, 0.3, 0.47, Z0 + 0.06, Z0 + 0.06, '#47332a')
    for X0, X1 in ((0.12, 0.38), (2.22, 2.48)):                                                              # rolled arms
        r3_box(ctx, X0, X1, 0, 0.62, Z0, Z1, Ls, top='#3d2a20', shadow=False)
        p = r3((X0 + X1) / 2, 0.62, Z0); fill_ellipse(ctx, p[0], p[1], (X1 - X0) * r3_s(Z0) * 0.55, 14, '#4a3328')
    pw = r3(0.48, 0.47, Z0 + 0.35); fill_rrect(ctx, pw[0] - 6, pw[1] - 62, 112, 70, 22, '#cdb58c')         # beige pillow
    line(ctx, pw[0] + 6, pw[1] - 28, pw[0] + 96, pw[1] - 28, 2, '#b39a70', 0.6)
    # coffee table (wood) with cans, remotes, salt shaker, chip bowl, magazines
    T0, T1 = 3.55, 4.0
    r3_shadow(ctx, -0.45, 1.35, T0, T1, a=0.3)
    for (lx, lz) in ((-0.38, T0 + 0.05), (1.28, T0 + 0.05), (-0.38, T1 - 0.05), (1.28, T1 - 0.05)):
        r3_box(ctx, lx - 0.03, lx + 0.03, 0, 0.4, lz - 0.03, lz + 0.03, '#6a4226', shadow=False)
    r3_box(ctx, -0.45, 1.35, 0.4, 0.46, T0, T1, '#8b5a35', top='#a8724a', shadow=False)

    def on(X, Z):
        return r3(X, 0.46, Z)
    p = on(-0.3, T0 + 0.2); fill_rrect(ctx, p[0] - 10, p[1] - 12, 90, 22, 3, '#c94f3d'); fill_rrect(ctx, p[0] - 2, p[1] - 18, 80, 8, 2, '#e9d8a6')   # magazines
    for X in (0.2, 1.05):                                                                                     # soda cans
        p = on(X, T0 + 0.15); fill_rrect(ctx, p[0] - 13, p[1] - 46, 26, 46, 6, '#cfd3d8'); rect(ctx, p[0] - 13, p[1] - 34, 26, 14, '#b3001b'); fill_ellipse(ctx, p[0], p[1] - 46, 12, 4, '#e9ecef')
    p = on(0.45, T0 + 0.25); fill_rrect(ctx, p[0] - 30, p[1] - 9, 74, 10, 4, '#1e1e1e')                      # remotes
    p = on(0.5, T0 + 0.1); fill_rrect(ctx, p[0] - 30, p[1] - 9, 70, 10, 4, '#d6d6d6')
    p = on(0.05, T0 + 0.3); fill_rrect(ctx, p[0] - 6, p[1] - 26, 12, 26, 5, '#f8f9fa')                      # salt shaker
    p = on(0.8, T0 + 0.25); fill_ellipse(ctx, p[0], p[1] - 6, 44, 13, '#f1f1f1'); fill_ellipse(ctx, p[0], p[1] - 11, 38, 8, '#ffffff')
    for i in range(7):
        fill_ellipse(ctx, p[0] - 28 + i * 9, p[1] - 15 + (i % 3) * 3, 9, 6, '#f2c14e')


def em_home(ctx, t):
    """His Detroit-area living room that night, in 3D (after the reference photo): cream walls with crown molding and a
    wainscot rail, white panel door, framed gold record and family photo, brick fireplace with a live fire, CRT TV with
    a cartoon on a black stand with a VCR, dark leather sofa with rolled arms where his daughter sleeps on a beige pillow,
    wooden coffee table with soda cans, remotes and chips, lamp light, snow falling outside, the cat asleep on the sill."""
    av_cached(ctx, 'mb4_home_back', _home_back)
    # window glass with snowy Detroit night, frame bars, swaying curtains
    g = [r3(1.58, 0.92, _RZ - 0.01), r3(2.57, 0.92, _RZ - 0.01), r3(2.57, 2.22, _RZ - 0.01), r3(1.58, 2.22, _RZ - 0.01)]
    r3_snow_window(ctx, t, g)
    a, b = r3(2.075, 0.92, _RZ - 0.02), r3(2.075, 2.22, _RZ - 0.02); line(ctx, a[0], a[1], b[0], b[1], 5, '#f7f3ea')
    a, b = r3(1.58, 1.6, _RZ - 0.02), r3(2.57, 1.6, _RZ - 0.02); line(ctx, a[0], a[1], b[0], b[1], 5, '#f7f3ea')
    rl, rr_ = r3(1.4, 2.35, _RZ - 0.05), r3(2.75, 2.35, _RZ - 0.05); line(ctx, rl[0], rl[1], rr_[0], rr_[1], 4, '#3b2a1c')
    r3_curtain(ctx, t, (rl[0], rl[1]), (rl[0] - 4, r3(0, 0.8, _RZ)[1]), 34, '#5b6c8f', side=0)
    r3_curtain(ctx, t, (rr_[0] - 34, rr_[1]), (rr_[0] - 30, r3(0, 0.8, _RZ)[1]), 34, '#5b6c8f', side=1)
    cat = r3(2.2, 0.88, _RZ - 0.12)
    av_cat(ctx, AV_STRAYCAT[0], cat[0], cat[1], r3_s(_RZ) * 0.42 / 70, -1, t, mode='sleep')
    # live fire in the firebox
    fb = r3(-2.325, 0.05, _RZ - 0.47); r3_fire(ctx, t, fb[0], fb[1], 0.4 * r3_s(_RZ - 0.47), 0.5 * r3_s(_RZ - 0.47))
    # CRT screen: cartoon living room playing, scanlines + flicker
    sc = [r3(-1.38, 0.65, _RZ - 0.51), r3(-0.52, 0.65, _RZ - 0.51), r3(-0.52, 1.2, _RZ - 0.51), r3(-1.38, 1.2, _RZ - 0.51)]
    x0, y0 = sc[3]; x1, y1 = sc[1]
    fill_rrect(ctx, x0, y0, x1 - x0, y1 - y0, 10, '#9fc5e8')
    vgrad(ctx, x0 + 4, y0 + 4, x1 - x0 - 8, (y1 - y0) * 0.65, [(0, '#bde0fe'), (1, '#ffe8c2')])
    rect(ctx, x0 + 4, y0 + (y1 - y0) * 0.68, x1 - x0 - 8, (y1 - y0) * 0.28, '#a68a64')
    bob = 4 * math.sin(t * 5)
    fill_ellipse(ctx, x0 + (x1 - x0) * 0.35, y0 + (y1 - y0) * 0.62 + bob, 12, 16, '#4a6fa5'); fill_ellipse(ctx, x0 + (x1 - x0) * 0.35, y0 + (y1 - y0) * 0.38 + bob, 9, 9, '#f1c27d')
    fill_ellipse(ctx, x0 + (x1 - x0) * 0.68, y0 + (y1 - y0) * 0.66 - bob, 10, 13, '#ffd166'); fill_ellipse(ctx, x0 + (x1 - x0) * 0.68, y0 + (y1 - y0) * 0.45 - bob, 8, 8, '#f1c27d')
    for k in range(int(y0), int(y1), 4):
        line(ctx, x0 + 4, k, x1 - 4, k, 1, '#000000', 0.08)
    rect(ctx, x0, y0, x1 - x0, y1 - y0, '#ffffff', 0.05 + 0.05 * abs(math.sin(t * 9)))
    # ceiling fan turning
    hub = r3(0, 2.7, 4.6); top = r3(0, _RC, 4.6)
    line(ctx, top[0], top[1], hub[0], hub[1], 4, '#3b2a1c')
    for k in range(4):
        a_ = t * 2.4 + k * math.pi / 2
        tip = r3(0.75 * math.cos(a_), 2.7, 4.6 + 0.75 * math.sin(a_))
        ctx.save(); ctx.set_line_cap(1); line(ctx, hub[0], hub[1], tip[0], tip[1], 12, '#6a4226'); ctx.restore()
    fill_ellipse(ctx, hub[0], hub[1] + 6, 22, 12, '#c9a227'); fill_ellipse(ctx, hub[0], hub[1] + 18, 16, 10, '#fff3b0', 0.9)
    av_cached(ctx, 'mb4_home_sofa', _home_sofa)
    # his daughter asleep under a pastel blanket, head on the pillow (breathing, closed eyes, little z's)
    br = 1 + 0.02 * math.sin(t * 2.0)
    hd = r3(0.65, 0.6, 4.75); hx, hy = hd[0], hd[1] - 6
    fill_ellipse(ctx, hx, hy, 26, 25, '#f6d3ad')
    fill_ellipse(ctx, hx - 10, hy - 16, 30, 18, '#e6c068'); fill_ellipse(ctx, hx + 18, hy - 6, 14, 20, '#e6c068')
    ctx.save(); ctx.set_line_width(2.5); col(ctx, '#7a5434')
    for ex_ in (hx - 10, hx + 6):
        ctx.new_path(); ctx.arc(ex_, hy + 2, 5, 0.2, math.pi - 0.2); ctx.stroke()
    ctx.restore()
    fill_ellipse(ctx, hx - 2, hy + 14, 4, 2, '#d97b7b')
    bl0 = r3(0.85, 0.5, 4.7); bl1 = r3(2.1, 0.5, 4.55)
    ctx.save(); ctx.translate(bl0[0], bl0[1]); ctx.scale(1, br)
    fill_rrect(ctx, -6, -40, bl1[0] - bl0[0] + 10, 66, 30, '#f4dbe6')
    for k in range(7):
        fill_ellipse(ctx, 18 + k * (bl1[0] - bl0[0] - 20) / 7, -14 + (k % 2) * 20, 6, 6, '#ffffff', 0.8)
    ctx.restore()
    text(ctx, 'z', hx + 30, hy - 48 - 8 * math.sin(t * 2), 30, '#6c5d4e', a=0.6); text(ctx, 'z', hx + 52, hy - 78 - 8 * math.sin(t * 2 + 1), 22, '#6c5d4e', a=0.5)
    # lights: lamp warmth, TV blue spill, fire flicker on the floor
    lt = r3(2.45, 1.5, 4.95); r3_lamp_glow(ctx, lt[0], lt[1], 420, t=t)
    radial_glow(ctx, (x0 + x1) / 2, (y0 + y1) / 2, 380, '#9fd3ff', 0.10 + 0.04 * math.sin(t * 7))
    radial_glow(ctx, fb[0], fb[1], 360, '#ff9e40', 0.10 + 0.04 * math.sin(t * 11))
    rect(ctx, 0, 0, W, H, '#1b1f3a', 0.10)                                                                   # night tint


def detroit_block(ctx, t):
    SS.block_row(ctx, t, sky_kind='day', signs=('DETROIT', '8 MILE'), seed=77,
                 stores=[('PIZZA', '#ffd23f', '#9b2226'), ('RECORDS', '#1d3557', '#ffd166'),
                         ('BARBER', '#fefae0', '#b5121b'), ('DINER', '#fefae0', '#2d6a4f')])


BG.update(oscar_stage=oscar_stage, oscar_2020=oscar_2020, em_home=em_home, detroit_block=detroit_block)
SET_WEATHER.update(oscar_stage=None, oscar_2020=None, em_home=None, detroit_block='clear')
SET_SFX.update(oscar_stage='crowd', oscar_2020='crowd', em_home=None, detroit_block='car_pass')


def _vb_empty_seat(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#ffbe0b'), (1, '#fb5607')])
    for k in range(3):
        x = 360 + k * 180
        fill_rrect(ctx, x - 60, VBY0 + 150, 120, 140, 16, '#9d0208'); rect(ctx, x - 60, VBY0 + 290, 120, 30, '#6a040f')
    text(ctx, 'RESERVED', 540, VBY0 + 220, 22, '#ffffff')
    fill_rrect(ctx, 250, VBY1 - 62, 580, 48, 14, '#ffffff'); text(ctx, 'HIS SEAT STAYED EMPTY', 540, VBY1 - 38, 26, '#9d0208')
    ctx.restore()


def _vb_song(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#240046'), (1, '#10002b')])
    sparkles(ctx, t)
    fill_rrect(ctx, 270, VBY0 + 130, 540, 150, 20, '#ffffff')
    text(ctx, '"LOSE YOURSELF"', 540, VBY0 + 185, 54, '#10002b'); text(ctx, 'FROM THE MOVIE 8 MILE', 540, VBY0 + 245, 30, '#7209b7')
    fill_rrect(ctx, 250, VBY1 - 62, 580, 48, 14, '#ffd60a'); text(ctx, 'BEST ORIGINAL SONG NOMINEE', 540, VBY1 - 38, 24, '#10002b')
    ctx.restore()


def _vb_first(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#ffd166'), (1, '#f77f00')])
    _rays(ctx, 540, VBY0 + 210, 22, 600, '#ffffff', 0.18, t)
    _statue(ctx, 540, VBY0 + 400, 330, t)
    fill_rrect(ctx, 250, VBY1 - 62, 580, 48, 14, '#ffffff'); text(ctx, 'FIRST RAP SONG TO WIN', 540, VBY1 - 38, 26, '#9d0208')
    ctx.restore()


def _vb_credit(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#2b1503'), (1, '#0b0602')])
    sparkles(ctx, t, c='#ffd166')
    fill_rrect(ctx, 200, VBY0 + 110, 680, 40, 6, '#d4a017'); text(ctx, 'ORIGINAL SONG', 540, VBY0 + 131, 26, '#2b1503')
    text(ctx, '"LOSE YOURSELF"', 540, VBY0 + 215, 58, '#ffffff', outline='#000000', ow=6)
    text(ctx, '8 MILE', 540, VBY0 + 270, 30, '#ffd166')
    fill_rrect(ctx, 150, VBY0 + 320, 780, 70, 8, '#d4a017')
    for k in range(10):                                                        # film-strip holes
        rect(ctx, 165 + k * 78, VBY0 + 324, 28, 10, '#2b1503'); rect(ctx, 165 + k * 78, VBY0 + 376, 28, 10, '#2b1503')
    text(ctx, 'EMINEM  •  JEFF BASS  •  LUIS RESTO', 540, VBY0 + 356, 28, '#2b1503')
    _pill(ctx, 'THE CO-WRITERS ON THE CREDIT', '#9d0208', size=22)
    ctx.restore()


def _vb_busted4(ctx, t):
    _vclip(ctx)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#ffd166'), (1, '#f77f00')])
    _rays(ctx, 540, VBY0 + 210, 22, 600, '#ffffff', 0.18, t)
    _statue(ctx, 540, VBY0 + 400, 260, t)
    sc = 1.0 + 0.25 * max(0.0, 1 - (t % 3) * 3)
    ctx.save(); ctx.translate(540, VBY0 + 200); ctx.rotate(-0.18); ctx.scale(sc, sc)
    ctx.set_line_width(12); col(ctx, '#d00000', 0.9); rrect(ctx, -250, -70, 500, 140, 18); ctx.stroke()
    text(ctx, 'MYTH BUSTED', 0, 4, 66, '#d00000')
    ctx.restore()
    fill_rrect(ctx, 220, VBY1 - 62, 640, 48, 14, '#ffffff'); text(ctx, 'HE WON IT, BUT DIDN\'T ACCEPT IT', 540, VBY1 - 38, 24, '#9d0208')
    ctx.restore()


LABELS = {0: ('MYTH BUSTED #4', 'EMINEM\'S OSCAR')}
SLANG = {3: ('NOMINEE', '= up for the award', 'HOLLYWOOD'), 7: ('LIVE', '= happening in real time', 'HIP HOP')}
VISION = {1: (_vb_empty_seat, 'THE TWIST'), 3: (_vb_song, 'THE SONG'), 5: (_vb_first, 'A FIRST'), 6: (_vb_credit, 'THE CREDIT'), 8: (_vb_busted4, 'THE TRUTH')}
VSPAN = {}
OPEN_LOOP = {4: ('WOULD IT WIN?', 640), 6: ('WHO TOOK IT?', 640)}
VO = ('NARR',)
GROUPS = [
    dict(lines=[0, 1], cast=['EM', 'NARR'], vo=VO, lay='em_r', bg='em_home', hand=(), ex='happy', title='MYTH BUSTED #4'),
    dict(lines=[2, 3], cast=['BARBRA', 'NARR'], vo=VO, lay='stage_c', bg='oscar_stage', hand=(), ex='happy', title='MARCH 23, 2003'),
    dict(lines=[4], cast=['EM', 'NARR'], vo=VO, lay='em_r', bg='em_home', hand=(), ex='serious', title='AT HOME'),
    dict(lines=[5], cast=['BARBRA', 'NARR'], vo=VO, lay='stage_c', bg='oscar_stage', hand=(), ex='cheer', title='AND THE WINNER IS...'),
    dict(lines=[6], cast=['RESTO', 'BARBRA', 'NARR'], vo=VO, lay='stage_duo', bg='oscar_stage', hand=(), ex='serious', title='ON STAGE'),
    dict(lines=[7], cast=['EM20', 'NARR'], vo=VO, lay='stage_c', bg='oscar_2020', hand=(), ex='happy', title='FEBRUARY 2020'),
    dict(lines=[8, 9], cast=['ANDING', 'NARR'], vo=VO, lay='anding_end', bg='myth_desk', hand=(), ex='happy', title='MYTH BUSTED',
         front=sub_banner),
]
ACT_OVR = {'BARBRA': (5, 5, 'present'), 'EM20': (7, 7, 'mic')}



def _p_statuette(ctx, x, y, u, t, side, P):
    """The golden statuette held in the hand, big enough to read on a phone."""
    _statue(ctx, x, y + 3 * u, 56 * u, t, glow=True)
    fill_ellipse(ctx, x, y - 1 * u, 1.9 * u, 1.9 * u, P.skin)


E.PROP_DRAW['statuette'] = _p_statuette


def CHOREO(n, li, f, x, act, face, t):
    """Line 6: Luis Resto walks up from the side, Barbra Streisand steps over and hands him the statue, he lifts it up
    and she claps for him."""
    if li != 6:
        return None
    if n == 'RESTO':
        if f < 0.42:                                   # walks in from the left edge of the stage
            u = smooth(clamp(f / 0.42))
            return (x - 300 * (1 - u), 'walk', 'r', None)
        if f < 0.66:                                   # waits, hands out, facing her
            return (x, 'stand', 'r', None)
        return (x, 'hold', 'front', 'statuette')       # shows the statue to the audience, chest high
    if n == 'BARBRA':
        if f < 0.42:
            return (x, 'hold', 'l', 'statuette')          # holds the statue, waiting for him
        if f < 0.66:                                   # steps toward him, arm out with the statue
            u = smooth(clamp((f - 0.42) / 0.12))
            return (x - 120 * u, 'hold_out', 'l', 'statuette')
        u = 1 - smooth(clamp((f - 0.66) / 0.15))
        return (x - 120 * u, 'clap', 'l', None)        # steps back and claps
    return None
LISTEN = {}
for _G in GROUPS:
    for _i in _G['lines']:
        LISTEN[_i] = {c: {1: 'shock', 4: 'serious', 5: 'cheer', 6: 'serious', 7: 'cheer', 8: 'smirk', 9: 'happy'}.get(_i, _G['ex'])
                      for c in _G['cast'] if c != 'NARR'}
ADDR = {i: None for G in GROUPS for i in G['lines']}
HOOK = dict(bg='em_home', people=[('EM', 290, 1660, 430, 'front', 'shock')],
            vision=None, vx=540, promise=('EMINEM WON AN OSCAR', 'BUT NEVER ACCEPTED IT?!'), rewind='LET ME EXPLAIN...',
            title='MYTH BUSTED #4')
OUTRO = dict(cta='MYTH #5', cta_sub='comment the next myth!', banner='MYTH BUSTED!', title='MYTH BUSTED')

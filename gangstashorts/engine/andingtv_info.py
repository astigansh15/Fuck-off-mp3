# ANDINGTV comic INFO BUBBLES (user 2026-12-11): when Anding names an ingredient / fact, a comic panel pops up with an
# accurate, vivid drawing of it + a short label. Decent size (~300 px), never covering the whole background; a little
# tail points back at Anding. Needs andingtv_env.py (av_bowl, av_plate, av_steam, av_oell) exec'd first.

def _ib_ink(ctx, w=5):
    ctx.set_line_width(w); col(ctx, '#141010'); ctx.stroke()


def _ib_soy(ctx, t):        # toyo bottle: dark glass, red cap, label, a drip
    ctx.new_path(); ctx.move_to(-38, 80); ctx.line_to(-38, -10); ctx.curve_to(-38, -40, -14, -46, -14, -70)
    ctx.line_to(14, -70); ctx.curve_to(14, -46, 38, -40, 38, -10); ctx.line_to(38, 80); ctx.close_path()
    col(ctx, '#2a120a'); ctx.fill_preserve(); _ib_ink(ctx)
    rect(ctx, -30, -6, 12, 74, '#ffffff', 0.18)
    SS.box(ctx, -18, -96, 36, 28, '#c1121f', 3)
    SS.box(ctx, -34, 8, 68, 50, '#fefae0', 3)
    text(ctx, 'TOYO', 0, 40, 24, '#c1121f', family='Bangers')
    fill_ellipse(ctx, 50, 70 + 8 * ((t * 1.3) % 1), 6, 9, '#3d1f0f')


def _ib_anise(ctx, t):      # star anise: 8 boat-shaped carpels, a glossy seed in each, woody centre
    ctx.save(); ctx.rotate(0.15 * math.sin(t * 1.5))
    for k in range(8):
        ctx.save(); ctx.rotate(k * PI / 4)
        ctx.new_path(); ctx.move_to(0, -10); ctx.curve_to(26, -18, 58, -12, 74, 0); ctx.curve_to(58, 12, 26, 18, 0, 10); ctx.close_path()
        col(ctx, '#7a3b1a'); ctx.fill_preserve(); _ib_ink(ctx, 4)
        ctx.new_path(); ctx.move_to(18, 0); ctx.line_to(66, 0); ctx.set_line_width(3); col(ctx, '#4a1f0c'); ctx.stroke()
        fill_ellipse(ctx, 44, 0, 10, 6, '#c08a4a'); fill_ellipse(ctx, 42, -2, 3, 2, '#ffffff', 0.6)
        ctx.restore()
    fill_ellipse(ctx, 0, 0, 14, 14, '#5c2a10'); ctx.restore()


def _ib_sugar(ctx, t):      # asukal: brown sugar heap in a bowl + a spoon
    ctx.new_path(); ctx.move_to(-80, 10); ctx.curve_to(-80, 90, 80, 90, 80, 10); ctx.close_path()
    col(ctx, '#f8f9fa'); ctx.fill_preserve(); _ib_ink(ctx)
    line(ctx, -74, 30, 74, 30, 4, '#1d4ed8', 0.8)
    ctx.new_path(); ctx.move_to(-72, 10); ctx.curve_to(-50, -48, 50, -48, 72, 10); ctx.close_path()
    col(ctx, '#c68b42'); ctx.fill_preserve(); _ib_ink(ctx, 4)
    for k in range(26):
        fill_ellipse(ctx, -55 + (k * 37) % 110, -20 + (k * 13) % 28, 3, 3, '#f1c27d')
    line(ctx, 40, -20, 96, -76, 8, '#adb5bd'); av_oell(ctx, 36, -16, 18, 11, '#ced4da', 3)


def _ib_flame(ctx, t):      # mahinang apoy: small steady blue burner flames under a pot bottom
    SS.box(ctx, -90, -80, 180, 70, '#adb5bd', 4)
    rect(ctx, -80, -72, 18, 56, '#ffffff', 0.35)
    for k in range(7):
        fx = -72 + k * 24; fh = 30 + 6 * math.sin(t * 10 + k)
        poly(ctx, [(fx - 9, 10), (fx, 10 - fh), (fx + 9, 10)], '#4cc9f0', 0.95)
        poly(ctx, [(fx - 4, 10), (fx, 10 - fh * 0.5), (fx + 4, 10)], '#ffffff', 0.85)
    SS.box(ctx, -96, 10, 192, 16, '#343a40', 3)
    text(ctx, 'LOW', 0, 62, 30, '#1d4ed8', family='Bangers')


def _ib_braise(ctx, t):     # braising: covered pot, liquid halfway up the beef, steam from the lid gap
    SS.box(ctx, -90, -30, 180, 100, '#6c757d', 4)
    av_oell(ctx, 0, -30, 90, 18, '#495057', 4)
    poly(ctx, [(-96, -40), (96, -48), (96, -56), (-96, -48)], '#adb5bd'); ctx.new_path()
    fill_ellipse(ctx, 0, -62, 14, 8, '#212529')
    rect(ctx, -84, 10, 168, 56, '#6f3b1d', 0.9)
    for k in range(4):
        SS.box(ctx, -70 + k * 38, -6 + (k % 2) * 6, 30, 26, '#5a2d12', 2)
    av_steam(ctx, t, 60, -56, w=40, n=4, a=0.7, hgt=70, s=0.8)


def _ib_brisket(ctx, t):    # beef brisket slab: lean red-brown meat, fat cap, grain lines
    ctx.new_path(); ctx.move_to(-100, 30); ctx.curve_to(-96, -40, 60, -58, 100, -20); ctx.curve_to(104, 30, 60, 56, -100, 30); ctx.close_path()
    col(ctx, '#b5452f'); ctx.fill_preserve(); _ib_ink(ctx)
    ctx.new_path(); ctx.move_to(-98, -6); ctx.curve_to(-80, -46, 60, -62, 100, -22); ctx.curve_to(60, -42, -60, -30, -98, -6); ctx.close_path()
    col(ctx, '#f6e7c8'); ctx.fill_preserve(); _ib_ink(ctx, 3)
    for k in range(6):
        ctx.new_path(); ctx.move_to(-80 + k * 30, -10); ctx.curve_to(-70 + k * 30, 10, -78 + k * 30, 30, -70 + k * 30, 40)
        ctx.set_line_width(3); col(ctx, '#7f2a1a'); ctx.stroke()
    for k in range(5):
        fill_ellipse(ctx, -60 + k * 34, 8 + (k % 2) * 12, 8, 3, '#f6e7c8', 0.9)


def _ib_litid(ctx, t):      # litid (beef tendon): glossy translucent amber chunks
    for k, (x, y, r) in enumerate(((-50, 10, 38), (20, -20, 34), (50, 30, 30), (-10, 40, 26))):
        ctx.new_path(); ctx.save(); ctx.translate(x, y); ctx.scale(1.2, 0.8); ctx.arc(0, 0, r, 0, 2 * PI); ctx.restore()
        col(ctx, '#e9b872'); ctx.fill_preserve(); _ib_ink(ctx, 4)
        fill_ellipse(ctx, x, y, r * 0.8, r * 0.45, '#f3d5a0', 0.8)
        fill_ellipse(ctx, x - r * 0.4, y - r * 0.3, r * 0.3, r * 0.12, '#ffffff', 0.75)


def _ib_sabaw(ctx, t):      # thick glossy brown sabaw with beef, onion leeks, steam
    av_bowl(ctx, 0, -10, 1300, t, steam=False)
    av_steam(ctx, t, 0, -30, w=80, n=4, a=0.7, hgt=80, s=1.0)


def _ib_70s(ctx, t):        # dekada sitenta: a wall calendar page "197_" + a vintage jeepney horse ornament star
    SS.box(ctx, -80, -80, 160, 160, '#fefae0', 4)
    SS.box(ctx, -80, -80, 160, 40, '#c1121f', 4)
    text(ctx, "DEKADA", 0, -52, 26, '#ffffff', family='Bangers')
    text(ctx, "'70s", 0, 30, 72, '#141010', family='Bangers')
    for k in range(3):
        fill_ellipse(ctx, -50 + k * 50, -80, 7, 7, '#343a40')


def _ib_pairs(ctx, t):      # PARES = beef bowl + sinangag plate side by side (the answer)
    av_bowl(ctx, -60, -10, 1000, t, steam=False)
    text(ctx, '+', 0, 10, 54, '#c1121f', family='Bangers')
    av_plate(ctx, 66, 10, 900, t)
    av_steam(ctx, t, -60, -30, w=40, n=3, a=0.6, hgt=50, s=0.6)


def _ib_price(ctx, t):      # mura: hanging price tag
    ctx.save(); ctx.rotate(-0.15 + 0.05 * math.sin(t * 2))
    poly(ctx, [(-70, -40), (60, -40), (96, 0), (60, 40), (-70, 40)], '#ffd166'); ctx.new_path()
    ctx.move_to(-70, -40); ctx.line_to(60, -40); ctx.line_to(96, 0); ctx.line_to(60, 40); ctx.line_to(-70, 40); ctx.close_path(); _ib_ink(ctx)
    fill_ellipse(ctx, 66, 0, 8, 8, '#ffffff'); text(ctx, 'MURA!', -6, 12, 40, '#c1121f', family='Bangers')
    ctx.restore()


def _ib_clock(ctx, t):      # bukas hanggang madaling-araw: clock at 3 o'clock with a moon
    fill_ellipse(ctx, 0, 0, 80, 80, '#fefae0'); ctx.new_path(); ctx.arc(0, 0, 80, 0, 2 * PI); _ib_ink(ctx, 6)
    for k in range(12):
        a = k * PI / 6; line(ctx, 66 * math.cos(a), 66 * math.sin(a), 74 * math.cos(a), 74 * math.sin(a), 4, '#141010')
    line(ctx, 0, 0, 0, -40, 7, '#141010'); line(ctx, 0, 0, 56 * math.cos(t * 2), 56 * math.sin(t * 2), 4, '#c1121f')
    fill_ellipse(ctx, 70, -70, 26, 26, '#ffe066'); fill_ellipse(ctx, 82, -78, 22, 22, '#ffffff')


def _ib_aroma(ctx, t):      # amoy hanggang kanto: aroma wisps drifting off a bowl
    av_bowl(ctx, -40, 30, 900, t, steam=False)
    for k in range(3):
        u = (t * 0.6 + k / 3) % 1
        ctx.new_path(); x0 = -40 + k * 18; y0 = 10 - u * 40
        ctx.move_to(x0, y0); ctx.curve_to(x0 + 40, y0 - 40, x0 + 10, y0 - 70, x0 + 90, y0 - 100)
        ctx.set_line_width(7); col(ctx, '#8d6e63', 0.8 * (1 - u)); ctx.stroke()
    text(ctx, '~ AMOY ~', 50, -70, 26, '#6d4c41', family='Bangers')


def _ib_baon(ctx, t):       # kapos sa baon: nearly empty coin purse with two coins
    ctx.new_path(); ctx.move_to(-70, -10); ctx.curve_to(-70, 70, 70, 70, 70, -10); ctx.close_path()
    col(ctx, '#e76f51'); ctx.fill_preserve(); _ib_ink(ctx)
    ctx.new_path(); ctx.arc(-26, -14, 14, PI, 2 * PI); ctx.arc(26, -14, 14, PI, 2 * PI); _ib_ink(ctx, 5)
    for k, (x, y) in enumerate(((-30, 76), (20, 82))):
        fill_ellipse(ctx, x, y, 18, 18, '#e9c46a'); ctx.new_path(); ctx.arc(x, y, 18, 0, 2 * PI); _ib_ink(ctx, 3)
        text(ctx, '₱', x, y + 7, 20, '#7f5539')


def _ib_mami(ctx, t):       # pares mami: noodle soup with egg noodles, beef, egg half
    av_bowl(ctx, 0, -10, 1300, t, steam=False)
    for k in range(5):
        ctx.new_path(); ctx.move_to(-70 + k * 28, -14); ctx.curve_to(-60 + k * 28, -40, -50 + k * 28, 10, -40 + k * 28, -16)
        ctx.set_line_width(5); col(ctx, '#f4d35e'); ctx.stroke()
    fill_ellipse(ctx, 40, -16, 20, 13, '#ffffff'); fill_ellipse(ctx, 40, -16, 9, 8, '#f4a261')
    av_steam(ctx, t, 0, -30, w=70, n=3, a=0.6, hgt=60, s=0.8)


def _ib_chicken(ctx, t):    # chicken pares: braised chicken drumstick
    ctx.new_path(); ctx.move_to(-80, 20); ctx.curve_to(-90, -60, 20, -70, 30, -10); ctx.curve_to(36, 20, -20, 50, -80, 20); ctx.close_path()
    col(ctx, '#8a4b25'); ctx.fill_preserve(); _ib_ink(ctx)
    fill_ellipse(ctx, -40, -24, 22, 9, '#b8743a', 0.8)
    line(ctx, 20, 0, 80, 34, 16, '#141010'); line(ctx, 20, 0, 80, 34, 10, '#fefae0')
    fill_ellipse(ctx, 84, 30, 12, 12, '#fefae0'); fill_ellipse(ctx, 82, 44, 11, 11, '#fefae0')


def _ib_qc(ctx, t):         # Quezon City mystery: map pin with a question mark
    SS.box(ctx, -90, -40, 180, 120, '#d8f3dc', 4)
    for k in range(4):
        line(ctx, -90, -10 + k * 26, 90, -20 + k * 30, 4, '#ffffff')
    b = 6 * abs(math.sin(t * 4))
    ctx.new_path(); ctx.arc(0, -60 - b, 36, PI * 0.85, PI * 2.15); ctx.line_to(0, -6 - b); ctx.close_path()
    col(ctx, '#c1121f'); ctx.fill_preserve(); _ib_ink(ctx)
    text(ctx, '?', 0, -46 - b, 44, '#ffffff', family='Bangers')


IB_ICON = dict(soy=_ib_soy, anise=_ib_anise, sugar=_ib_sugar, flame=_ib_flame, braise=_ib_braise, brisket=_ib_brisket,
               litid=_ib_litid, sabaw=_ib_sabaw, s70=_ib_70s, pairs=_ib_pairs, price=_ib_price, clock=_ib_clock,
               aroma=_ib_aroma, baon=_ib_baon, mami=_ib_mami, chicken=_ib_chicken, qc=_ib_qc)


def info_bubble(ctx, tg, t0, t1, icon, label, cx, cy, toward, t):
    """Comic info panel: jagged-free round-rect card, drop shadow, picture, label strip, tail to Anding."""
    if not (t0 <= tg < t1):
        return
    pin = E.ease_out_back(clamp((tg - t0) / 0.28)); out = 1 - smooth(clamp((tg - (t1 - 0.22)) / 0.22))
    sc = pin * out
    if sc <= 0.01:
        return
    w, h = 300, 300
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(0.03 * math.sin(tg * 2.2)); ctx.scale(sc, sc)
    tx, ty = toward[0] - cx, toward[1] - cy                                  # tail toward Anding
    L = math.hypot(tx, ty) or 1; ux, uy = tx / L, ty / L
    base = (ux * 120, uy * 120)
    def card():
        rrect(ctx, -w / 2, -h / 2, w, h, 34)
    ctx.save(); ctx.translate(9, 10); card(); col(ctx, '#000000', 0.4); ctx.fill(); ctx.restore()
    ctx.new_path(); ctx.move_to(base[0] - uy * 28, base[1] + ux * 28); ctx.line_to(base[0] + ux * 90, base[1] + uy * 90)
    ctx.line_to(base[0] + uy * 28, base[1] - ux * 28); ctx.close_path(); col(ctx, '#ffffff'); ctx.fill_preserve(); _ib_ink(ctx, 8)
    card(); col(ctx, '#ffffff'); ctx.fill_preserve(); _ib_ink(ctx, 9)
    ctx.save(); card(); ctx.clip()
    for k in range(-8, 9):                                                   # halftone comic dots
        for j in range(-8, 9):
            fill_ellipse(ctx, k * 20, j * 20, 3, 3, '#ffd6a5', 0.5)
    ctx.restore()
    ctx.save(); ctx.translate(0, -24); ctx.scale(0.95, 0.95); IB_ICON[icon](ctx, t); ctx.restore()
    fs = min(42, 42 * 250 / max(1, E.text_w(ctx, label, 42)))
    lw = min(276, E.text_w(ctx, label, fs) + 30)
    rect(ctx, -lw / 2, h / 2 - 72, lw, 56, '#ffe45c'); ctx.rectangle(-lw / 2, h / 2 - 72, lw, 56); _ib_ink(ctx, 4)
    text(ctx, label, 0, h / 2 - 44 + fs * 0.36, fs, '#141010', family='Bangers')
    ctx.restore()

"""ANDINGTV Facebook branding: cover banner (1640x624) + profile picture (1080x1080).
usage: python3 fb_brand.py <out_dir>
"""
import cairo, sys, math, random, os
import engine as B
import pinoy_cast as PC

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
PI = math.pi
B.STYLE.update(head=2.8, eye=1.28, blush=0.38, legs=0.62, norm=0.93, shade=True, face='ref', safe=False)
ns = {k: getattr(B, k) for k in dir(B) if not k.startswith('__')}
ns.update(math=math, random=random, PI=PI, W=1080, H_FRONT=430)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pets.py')).read(), ns)
draw_pet, pet_tag = ns['draw_pet'], ns['_pet_tag']
ANDING, SHI = PC.PINOY['ANDING'], PC.PINOY['SHI']
FLAG_B, FLAG_R, FLAG_Y = '#0038a8', '#ce1126', '#fcd116'


def sun(c, x, y, r, rays=8, a=0.9, ray_a=0.35):
    for k in range(rays):
        ang = k * 2 * PI / rays - PI / 2
        for w, aa in ((0.11, ray_a), (0.06, ray_a * 1.4)):
            B.poly(c, [(x + math.cos(ang - w) * r * 1.2, y + math.sin(ang - w) * r * 1.2), (x + math.cos(ang) * r * 4.2, y + math.sin(ang) * r * 4.2),
                       (x + math.cos(ang + w) * r * 1.2, y + math.sin(ang + w) * r * 1.2)], FLAG_Y, aa)
    B.fill_ellipse(c, x, y, r * 1.25, r * 1.25, '#fff3b0', 0.5)
    B.fill_ellipse(c, x, y, r, r, FLAG_Y, a)


def banderitas(c, x0, x1, y, sag, n, s=1.0):
    cols = (FLAG_B, FLAG_R, FLAG_Y, '#ffffff', '#2a9d8f', '#f15bb5')
    pts = [(x0 + (x1 - x0) * i / n, y + sag * math.sin(PI * i / n)) for i in range(n + 1)]
    for i in range(n + 1 - 1):
        B.line(c, pts[i][0], pts[i][1], pts[i + 1][0], pts[i + 1][1], 2.5 * s, '#5a3e2b')
    for i in range(n):
        (ax, ay), (bx, by) = pts[i], pts[i + 1]
        B.poly(c, [(ax + 3, ay), (bx - 3, by), ((ax + bx) / 2, (ay + by) / 2 + 34 * s)], cols[i % len(cols)])


def parol(c, x, y, r, col='#e63946', t=0.0):
    B.line(c, x, y - r * 3.2, x, y - r, 2, '#5a3e2b')
    B.fill_ellipse(c, x, y, r * 1.8, r * 1.8, '#ffd166', 0.25)
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.45
        ang = -PI / 2 + k * PI / 5
        pts.append((x + math.cos(ang) * rr, y + math.sin(ang) * rr))
    B.poly(c, pts, col)
    B.fill_ellipse(c, x, y, r * 0.3, r * 0.3, '#fff3b0')
    for d in (-0.35, 0, 0.35):
        B.line(c, x + d * r, y + r * 0.7, x + d * r * 1.5, y + r * 1.9, 3, FLAG_Y)


def palm(c, x, y, h, s=1.0):
    c.save(); c.set_line_width(14 * s); B.col(c, '#7a5c3e')
    c.move_to(x, y); c.curve_to(x + 10 * s, y - h * 0.4, x + 28 * s, y - h * 0.7, x + 22 * s, y - h); c.stroke(); c.restore()
    tx, ty = x + 22 * s, y - h
    for a in range(7):
        ang = -PI + a * PI / 6
        ex, ey = tx + math.cos(ang) * 110 * s, ty + math.sin(ang) * 45 * s + 40 * s
        c.save(); c.set_line_width(12 * s); B.col(c, '#2d6a4f')
        c.move_to(tx, ty); c.curve_to(tx + math.cos(ang) * 55 * s, ty - 28 * s, ex, ey - 18 * s, ex, ey); c.stroke(); c.restore()
    for d in (-10, 6):
        B.fill_ellipse(c, tx + d * s, ty + 10 * s, 9 * s, 9 * s, '#6b4f1d')


def kubo(c, x, y, s):
    for d in (-55, -18, 18, 55):
        B.rect(c, x + d * s - 4 * s, y - 50 * s, 8 * s, 50 * s, '#6f4518')
    B.rect(c, x - 70 * s, y - 120 * s, 140 * s, 72 * s, '#d4a373')
    for j in range(8):
        B.line(c, x - 70 * s + j * 20 * s, y - 120 * s, x - 70 * s + j * 20 * s, y - 48 * s, 2, '#a07850', 0.6)
    B.rect(c, x - 40 * s, y - 104 * s, 32 * s, 26 * s, '#5a3e2b'); B.rect(c, x + 14 * s, y - 112 * s, 26 * s, 64 * s, '#5a3e2b')
    B.poly(c, [(x - 95 * s, y - 116 * s), (x - 40 * s, y - 190 * s), (x + 40 * s, y - 190 * s), (x + 95 * s, y - 116 * s)], '#b08968')
    for j in range(10):
        B.line(c, x - 90 * s + j * 20 * s, y - 118 * s, x - 70 * s + j * 16 * s, y - 186 * s, 2, '#8d6e4f', 0.5)
    for j in range(4):                                   # bamboo stairs
        B.line(c, x - 30 * s - j * 10 * s, y - 50 * s + j * 12 * s, x - 6 * s - j * 10 * s, y - 50 * s + j * 12 * s, 3 * s, '#8b5e34')


def terraces(c, x0, x1, y_top, y_bot, n=6):
    for k in range(n):
        yy = y_top + (y_bot - y_top) * k / n
        col = ('#2d6a4f', '#40916c', '#52b788', '#74c69d')[k % 4]
        pts = [(x0, y_bot + 40)]
        for i in range(0, 41):
            x = x0 + (x1 - x0) * i / 40
            pts.append((x, yy + 18 * math.sin(i / 40 * PI * 2.2 + k * 0.7) + 10 * k * (i / 40)))
        pts.append((x1, y_bot + 40))
        B.poly(c, pts, col)
        B.line(c, x0, yy + 2, x1, yy + 2, 2, '#d8f3dc', 0.25)


def mayon(c, x, y, w, h):
    B.poly(c, [(x - w / 2, y), (x - 14, y - h), (x + 14, y - h), (x + w / 2, y)], '#7d8fa3')
    B.poly(c, [(x - w * 0.08, y - h * 0.84), (x - 14, y - h), (x + 14, y - h), (x + w * 0.08, y - h * 0.84)], '#eef2f5')
    for k in range(3):
        B.fill_ellipse(c, x + 14 + k * 26, y - h - 16 - k * 14, 20 + k * 8, 10 + k * 3, '#ffffff', 0.55 - k * 0.12)


def hosts_and_pets(c, cx, foot, h, pets=True, sp=0.5):
    """Draw in 'video space' (front row h=380 at y=1670 around x=540), then scale into place."""
    H0 = 380.0; f = h / H0
    c.save(); c.translate(cx, foot); c.scale(f, f); c.translate(-540, -1670)
    B.draw_person(c, ANDING[0], ANDING[1], 540 - H0 * sp, 1670, H0, 'front', 0.3, 'stand', 'happy')
    B.draw_person(c, SHI[0], SHI[1], 540 + H0 * sp, 1670, H0, 'front', 0.3, 'stand', 'happy')
    if pets:
        s = 0.42 * H0 / 60; sc = 0.38 * H0 / 60; y = 1670
        layout = [('DONG', 540 - H0 * 1.25, y, s, 1, 'sit'), ('JURIES', 540 + H0 * 1.2, y, s, -1, 'sit'),
                  ('POMPOM', 540, y + 12, s, 1, 'sit'), ('ACE', 540 - H0 * 0.85, y + 14, sc, 1, 'sit'),
                  ('GINGER', 540 + H0 * 1.6, y - 4, sc, -1, 'sit'), ('ALFIE', 540 + H0 * 0.8, y + 18, sc, -1, 'sleep')]
        for n, x, yy, ss, fc, m in layout:
            draw_pet(c, n, x, yy, ss, fc, 0.3, m)
            pet_tag(c, n, x, yy, 1.6)
    c.restore()


# ---------------- COVER 1640 x 624 ----------------
CW, CH = 1640, 624
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, CW, CH); c = cairo.Context(s)
B.vgrad(c, 0, 0, CW, CH, [(0, '#3a0ca3'), (0.35, '#f72585'), (0.62, '#ff9e00'), (1, '#ffd166')])
sun(c, 1090, 300, 62)
mayon(c, 330, 470, 560, 300)
terraces(c, -20, 700, 430, 624)
B.rect(c, 0, 520, CW, CH - 520, '#52b788')
kubo(c, 1490, 545, 1.05)
palm(c, 1360, 560, 330, 1.0); palm(c, 1600, 570, 290, 0.9); palm(c, 60, 590, 300, 0.95)
banderitas(c, -10, 820, 18, 50, 16)
banderitas(c, 800, 1650, 14, 46, 16)
for x, y, r, col in ((150, 120, 30, '#e63946'), (760, 110, 26, '#3a86ff'), (1580, 120, 30, '#ffd60a')):
    parol(c, x, y, r, col)
# soft ground shadow + hosts + pets
B.fill_ellipse(c, 1090, 598, 420, 22, '#000000', 0.18)
hosts_and_pets(c, 1090, 585, 250)
# title block (left-center, clear of the profile-picture corner on desktop)
B.fill_rrect(c, 250, 140, 500, 290, 28, '#000000', 0.42)
B.text(c, 'ANDINGTV', 500, 212, 108, FLAG_Y, family='Bangers', outline='#1b1b1b', ow=9)
B.text(c, 'KULTURA • KWENTO • MAGING MATALINO', 500, 292, 23, '#ffffff', outline='#1b1b1b', ow=5)
B.text(c, 'Tuklasin natin ang ganda ng', 500, 336, 22, '#fff3b0', outline='#1b1b1b', ow=4)
B.text(c, 'kulturang Pilipino: pagkain, lugar,', 500, 366, 22, '#fff3b0', outline='#1b1b1b', ow=4)
B.text(c, 'kasaysayan at tradisyon!', 500, 396, 22, '#fff3b0', outline='#1b1b1b', ow=4)
s.write_to_png(os.path.join(OUT, 'AndingTV_FB_cover.png'))

# ---------------- PROFILE 1080 x 1080 (circle-safe) ----------------
PW = 1080
s = cairo.ImageSurface(cairo.FORMAT_ARGB32, PW, PW); c = cairo.Context(s)
B.vgrad(c, 0, 0, PW, PW, [(0, FLAG_B), (0.5, '#3a86ff'), (1, '#ffd166')])
sun(c, 540, 470, 120, ray_a=0.3)
banderitas(c, -10, 1090, 40, 90, 12, 1.4)
B.rect(c, 0, 860, PW, 220, '#52b788')
hosts_and_pets(c, 540, 1115, 760, pets=False, sp=0.3)
B.fill_rrect(c, 300, 900, 480, 112, 26, '#000000', 0.5)
B.text(c, 'ANDINGTV', 540, 957, 96, FLAG_Y, family='Bangers', outline='#1b1b1b', ow=10)
draw_pet(c, 'DONG', 250, 890, 2.7, 1, 0.3, 'sit'); draw_pet(c, 'ACE', 840, 890, 2.5, -1, 0.3, 'sit')
s.write_to_png(os.path.join(OUT, 'AndingTV_FB_profile.png'))
print('ok')

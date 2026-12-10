# "SORRY, MS. JACKSON" - original 3-part drama skit, PART 1 "THE DOOR"  (SKIT_DIR=msj1)
# Inspired by the true story: Andre 3000 and Erykah Badu had a son (1997) and split; Andre wrote an apology song to
# her mother, released on Stankonia (Oct 2000), #1 Hot 100 (Feb 2001), Grammy 2002 (Best Rap Performance by a Duo or
# Group); Badu said her mom embraced it. Dialogue is original and dramatized; no lyrics. The son is mentioned, never shown.
# Part 2 plan: the record is made + the industry reacts (Bone Thugs, Kanye, Lil Wayne, Wu, Em). Part 3: radio, #1, Grammy,
# Ms. Jackson hears it and (reportedly) embraces it -> THE END.
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_battle_common.py')).read())
use_iconic('ANDRE', 'BIGBOI')
O_ANDING = O_(shirt='#ffffff', jacket='#2d6a4f', pants='#1b263b', shoes='#c68b59', hat=('cap_text', '#d00000', 'NYC', '#ffffff', 'Anton'),
              tag='OG ANDING', chain='gold', fit='baggy', jersey='07', tex={'pants': 'denim', 'jacket': 'satin'})
O_ANDING['footwear'] = 'boots_leather'
CAST['ANDING'] = (ANDING, O_ANDING)
ERYKAH = Person('#5a3424', 'bun', '#0d0907', female=True, earrings='#ffcc00', build=0.95, heritage='black')
O_ERYKAH = O_(shirt='#9c6644', dress='#6b4226', pants='#6b4226', shoes='#3d2b1f', tag='ERYKAH BADU', chain='gold',
              hat=('headwrap', '#e9c46a'), sleeves='long')
MSJACKSON = Person('#6b3e26', 'gray_short', '#bdbdbd', female=True, glasses=True, build=1.08, age=1, heritage='black')
O_MSJ = O_(shirt='#f1faee', jacket='#7b2cbf', pants='#495057', shoes='#111111', tag='MISS JACKSON', collar=True, sleeves='long',
           tex={'jacket': 'wool'})
for _n, _c in (('ERYKAH', (ERYKAH, O_ERYKAH)), ('MSJACKSON', (MSJACKSON, O_MSJ))):
    CAST[_n] = _c
    if _n not in ORDER:
        ORDER.append(_n)
for _n in ('ANDRE', 'BIGBOI', 'ODB', 'METH', 'EM', 'ANDING'):
    if _n not in ORDER:
        ORDER.append(_n)
NICK.update(ANDRE='Dre', BIGBOI='Big', MSJACKSON='Ma\'am', ERYKAH='E')


def _moon(ctx, t, x=860, y=250):
    for r, a in ((150, 0.05), (110, 0.08), (85, 0.12)):
        fill_ellipse(ctx, x, y, r, r, '#fff3b0', a)
    fill_ellipse(ctx, x, y, 62, 62, '#fefae0')
    for dx, dy, rr in ((-18, -10, 11), (14, 16, 8), (20, -22, 6)):
        fill_ellipse(ctx, x + dx, y + dy, rr, rr, '#e9e3c9')


def _lamp(ctx, x, y0=760, y1=1320):
    rect(ctx, x - 7, y0, 14, y1 - y0, '#343a40'); fill_rrect(ctx, x - 30, y0 - 18, 60, 22, 8, '#495057')
    fill_ellipse(ctx, x, y0 + 6, 18, 9, '#ffe8a3'); radial_glow(ctx, x, y0 + 30, 200, '#ffe8a3', 0.22)
    poly(ctx, [(x - 20, y0 + 8), (x + 20, y0 + 8), (x + 120, y1), (x - 120, y1)], '#ffe8a3', 0.06)


def porch_rain(ctx, t):
    """Atlanta suburb, rainy night 1999: moon behind clouds, neighbour houses, Erykah's mom's brick house with a lit
    porch + open door, picket fence, mailbox, street lamps, parked car, neighbours walking past, wet street + puddles."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#0b132b'), (0.7, '#1c2541'), (1, '#3a506b')])
    rnd = random.Random(5)
    for k in range(45):
        fill_ellipse(ctx, rnd.uniform(0, W), rnd.uniform(40, 520), 1.7, 1.7, '#ffffff', 0.25 + 0.25 * math.sin(t * 2 + k))
    _moon(ctx, t)
    for k in range(5):                                                      # drifting rain clouds
        cx = ((k * 260 + t * 18) % (W + 400)) - 200
        fill_ellipse(ctx, cx, 300 + (k % 2) * 70, 190, 50, '#3a506b', 0.75)
    for hx, hc in ((-120, '#495057'), (1000, '#6c757d')):                   # neighbour houses
        rect(ctx, hx, 720, 300, 560, hc); poly(ctx, [(hx - 30, 730), (hx + 150, 590), (hx + 330, 730)], '#212529')
        fill_rrect(ctx, hx + 90, 840, 110, 130, 6, '#ffd166', 0.85)
    for k in range(6):                                                      # big dark trees
        fill_ellipse(ctx, 40 + k * 200, 700 + (k % 2) * 40, 150, 210, ('#0f2a1d', '#13321f')[k % 2], 0.95)
    rect(ctx, 180, 560, 720, 740, '#8c3b2b')                                # brick front
    for r in range(570, 1300, 30):
        line(ctx, 180, r, 900, r, 2, '#5e2a20', 0.55)
        for c in range(180 + (r // 30 % 2) * 30, 900, 60):
            line(ctx, c, r, c, r + 30, 1.5, '#5e2a20', 0.35)
    poly(ctx, [(140, 580), (540, 360), (940, 580)], '#2b2d42'); line(ctx, 140, 580, 940, 580, 10, '#1d1e30')
    rect(ctx, 730, 400, 60, 120, '#5e2a20')                                 # chimney + smoke
    for k in range(4):
        u = (t * 0.25 + k / 4) % 1
        fill_ellipse(ctx, 760 + u * 40, 380 - u * 160, 20 + u * 30, 14 + u * 20, '#adb5bd', 0.3 * (1 - u))
    for wx0 in (230, 720):                                                  # warm windows, curtains, a plant
        fill_rrect(ctx, wx0, 700, 130, 180, 6, '#ffd166'); radial_glow(ctx, wx0 + 65, 790, 150, '#ffd166', 0.2)
        line(ctx, wx0 + 65, 700, wx0 + 65, 880, 6, '#fefae0'); line(ctx, wx0, 790, wx0 + 130, 790, 6, '#fefae0')
        fill_rrect(ctx, wx0 - 10, 690, 40, 200, 8, '#9d0208', 0.9); fill_rrect(ctx, wx0 + 100, 690, 40, 200, 8, '#9d0208', 0.9)
        fill_rrect(ctx, wx0 - 15, 885, 160, 22, 4, '#6b4226')
    rect(ctx, 380, 860, 320, 18, '#fefae0')                                 # porch roof + posts
    rect(ctx, 395, 878, 14, 340, '#fefae0'); rect(ctx, 671, 878, 14, 340, '#fefae0')
    fill_rrect(ctx, 470, 900, 140, 320, 6, '#3d2b1f'); fill_rrect(ctx, 483, 912, 114, 308, 4, '#ffe8a3')   # open door
    radial_glow(ctx, 540, 1060, 280, '#ffe8a3', 0.25)
    fill_ellipse(ctx, 640, 930, 14, 14, '#fff3b0'); radial_glow(ctx, 640, 930, 130, '#fff3b0', 0.4)
    text(ctx, '1427', 540, 885, 22, '#3d2b1f')
    rect(ctx, 370, 1218, 340, 26, '#adb5bd'); rect(ctx, 340, 1244, 400, 30, '#8d99ae'); rect(ctx, 310, 1274, 460, 26, '#6c757d')
    for k in range(18):                                                     # picket fence
        fx = 20 + k * 60
        if 250 < fx < 830:
            continue
        poly(ctx, [(fx, 1250), (fx + 20, 1230), (fx + 40, 1250), (fx + 40, 1330), (fx, 1330)], '#e9ecef')
    rect(ctx, 0, 1270, 250, 12, '#e9ecef'); rect(ctx, 830, 1270, 250, 12, '#e9ecef')
    rect(ctx, 905, 1150, 12, 140, '#495057'); fill_rrect(ctx, 870, 1110, 82, 46, 12, '#1d3557')             # mailbox
    _lamp(ctx, 70); _lamp(ctx, 1010)
    rect(ctx, 0, 1300, W, H - 1300, '#22223b')                              # wet lawn + walkway + street
    rect(ctx, 0, 1300, W, 70, '#1b4332', 0.8)
    poly(ctx, [(400, 1300), (680, 1300), (820, 1920), (260, 1920)], '#6c757d')
    for k in range(9):
        fill_ellipse(ctx, 150 + (k * 137) % 780, 1440 + (k * 89) % 420, 75, 13, '#ffe8a3' if k % 3 == 0 else '#8d99ae', 0.32)
    for k in range(5):                                                      # mud footprints up the walkway
        fill_ellipse(ctx, 520 + (k % 2) * 40, 1820 - k * 110, 14, 22, '#3d2b1f', 0.5)


def studio_night(ctx, t):
    """Atlanta studio, 1999, late night: foam walls, vocal booth with mic + pop filter, big mixing console with
    blinking meters, monitors, rack gear, gold plaques, neon, lava lamp, couch, rainy window, coffee + paper on the floor."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#1a1033'), (1, '#2d1b4e')])
    for c in range(14):                                                     # acoustic foam
        for r in range(9):
            fill_rrect(ctx, 10 + c * 78, 120 + r * 78, 70, 70, 6, '#3c2a5e' if (c + r) % 2 else '#33244f')
    fill_rrect(ctx, 60, 300, 380, 460, 12, '#0b0c10'); fill_rrect(ctx, 72, 312, 356, 436, 8, '#3a86ff', 0.12)   # booth glass
    rect(ctx, 245, 470, 8, 260, '#adb5bd'); fill_ellipse(ctx, 249, 460, 22, 34, '#212529')                     # mic + pop filter
    fill_ellipse(ctx, 300, 470, 34, 34, '#000000', 0.55); ctx.set_line_width(4); col(ctx, '#adb5bd'); ctx.arc(300, 470, 34, 0, 2 * PI); ctx.stroke()
    neon_sign(ctx, 'ON AIR', 250, 260, 40, '#ff006e', t)
    fill_rrect(ctx, 620, 300, 300, 300, 10, '#111'); fill_rrect(ctx, 632, 312, 276, 276, 8, '#0b132b')        # rainy window
    for k in range(26):
        x0 = 640 + (k * 37) % 260; y0 = 320 + ((k * 61 + t * 520) % 250)
        line(ctx, x0, y0, x0 - 6, y0 + 22, 2, '#a8dadc', 0.6)
    fill_ellipse(ctx, 830, 380, 30, 30, '#fefae0', 0.8)
    line(ctx, 770, 300, 770, 600, 8, '#111'); line(ctx, 620, 450, 920, 450, 8, '#111')
    neon_sign(ctx, globals().get('STUDIO_NEON', 'ATLANTA • 1999'), 770, 680, 44, '#4cc9f0', t)
    for k, (px, py) in enumerate(((960, 300), (960, 470))):               # gold plaques
        fill_rrect(ctx, px, py, 100, 140, 8, '#3d2b1f'); fill_ellipse(ctx, px + 50, py + 60, 38, 38, '#ffd60a')
        fill_ellipse(ctx, px + 50, py + 60, 10, 10, '#3d2b1f')
    for k in range(3):                                                      # rack gear with blinking LEDs
        fill_rrect(ctx, 470, 330 + k * 70, 120, 56, 6, '#212529')
        for j in range(5):
            on = (int(t * 4) + j + k) % 3 == 0
            fill_ellipse(ctx, 490 + j * 20, 358 + k * 70, 5, 5, '#06d6a0' if on else '#264653')
    rect(ctx, 0, 1000, W, 300, '#24183d')                                   # back wall bottom
    fill_rrect(ctx, 820, 900, 240, 140, 30, '#6a040f'); fill_rrect(ctx, 800, 860, 280, 70, 30, '#9d0208')      # couch
    rect(ctx, 60, 860, 20, 160, '#495057'); fill_rrect(ctx, 46, 780, 48, 90, 22, '#ff9e00')                    # lava lamp
    for k in range(3):
        fill_ellipse(ctx, 70, 800 + ((t * 20 + k * 30) % 60), 9, 12, '#ffd60a', 0.9)
    radial_glow(ctx, 70, 820, 120, '#ff9e00', 0.25)
    fill_rrect(ctx, 150, 1040, 780, 150, 18, '#2b2d42'); rect(ctx, 150, 1040, 780, 14, '#8d99ae')               # mixing console
    for c in range(24):
        for r in range(3):
            fill_ellipse(ctx, 185 + c * 31, 1075 + r * 26, 6, 6, ('#ffd60a', '#e63946', '#4cc9f0')[r])
    for c in range(24):                                                     # bouncing meters
        hgt = 20 + 18 * abs(math.sin(t * 6 + c * 0.7))
        rect(ctx, 180 + c * 31, 1180 - hgt, 10, hgt, '#06d6a0' if hgt < 32 else '#ffd60a')
    for mx in (210, 870):                                                   # monitors
        fill_rrect(ctx, mx - 45, 930, 90, 120, 10, '#111'); fill_ellipse(ctx, mx, 1010, 28, 28, '#343a40'); fill_ellipse(ctx, mx, 960, 12, 12, '#343a40')
    rect(ctx, 0, 1300, W, H - 1300, '#2b1d14')                              # wood floor
    for r in range(1300, H, 46):
        line(ctx, 0, r, W, r, 2, '#1a120c', 0.6)
    fill_ellipse(ctx, 220, 1520, 46, 12, '#6f4518', 0.55); fill_ellipse(ctx, 840, 1760, 60, 14, '#6f4518', 0.45)   # coffee spills
    for k in range(5):                                                      # crumpled lyric drafts on the floor
        fill_ellipse(ctx, 150 + k * 190, 1820 - (k % 2) * 60, 20, 16, '#fefae0')


BG.update(porch_rain=porch_rain, studio_night=studio_night)
SET_WEATHER.update(porch_rain='rain', studio_night=None)
SET_SFX.update(porch_rain=None, studio_night='vinyl')
LAY['porch3'] = [(300, 1665, 430), (610, 1600, 405), (850, 1585, 390)]
LABELS = {0: ('SORRY, MS. JACKSON', 'PART 1 • DRAMA SKIT')}
SLANG = {6: ('BABY', "= Dirty's word for everybody", 'BROOKLYN'), 7: ('THREE STACKS', '= André 3000', 'ATLANTA'),
         9: ('WORD IS BOND', '= I promise', 'STATEN IS.')}
VISION = {}
VSPAN = {}
OPEN_LOOP = {3: ('THAT NIGHT...', 860), 10: ('MEANWHILE...', 860), 11: ('WILL SHE HEAR IT?!', 1040)}
LAY['porch2'] = [(380, 1610, 420), (720, 1600, 405)]
GROUPS = [
    dict(lines=[0, 1, 2, 3], cast=['ANDRE', 'MSJACKSON', 'ERYKAH'], lay='porch3', bg='porch_rain', weather='rain', wardrobe='none',
         hand=(), no_gesture=True, ex='serious', title='ATLANTA, 1999'),
    dict(lines=[4, 5, 6, 7], cast=['METH', 'ANDRE', 'BIGBOI', 'ODB'], lay='rink4', bg='studio_night', wardrobe='none',
         hand=(), no_gesture=True, ex='serious', title='THAT NIGHT'),
    dict(lines=[8, 9, 10], cast=['EM', 'ANDRE', 'BIGBOI', 'ODB', 'ANDING'], lay='five_b', bg='studio_night', wardrobe='none',
         hand=(), no_gesture=True, ex='serious', title='THE IDEA'),
    dict(lines=[11], cast=['MSJACKSON', 'ERYKAH'], lay='porch2', bg='porch_rain', weather='storm', wardrobe='none',
         hand=(), no_gesture=True, ex='serious', title='MEANWHILE...'),
]
ACT_OVR = {}
LISTEN, ADDR = auto_social(GROUPS, {0: 'serious', 1: 'worried', 2: 'sad', 3: 'sad', 5: 'serious', 6: 'shock',
                                    7: 'happy', 9: 'happy', 10: 'shock', 11: 'worried'})
LISTEN[1]['ANDRE'] = 'sad'; LISTEN[3]['ANDRE'] = 'sad'
ADDR.update({9: 'viewer'})
HOOK = dict(bg='porch_rain', people=[('ANDRE', 330, 1660, 440, 'r', 'sad'), ('MSJACKSON', 760, 1610, 420, 'l', 'angry')],
            vision=None, vx=600, promise=('ONE DOOR. ONE MAMA.', 'HOW DO YOU SAY SORRY?'), rewind='ATLANTA, 1999...',
            title='SORRY, MS. JACKSON')
OUTRO = dict(cta='SORRY', cta_sub='for PART 2', banner='TO BE CONTINUED...', title='PART 2 NEXT')

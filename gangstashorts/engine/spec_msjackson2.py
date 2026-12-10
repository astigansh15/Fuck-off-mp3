# "SORRY, MS. JACKSON" - original 3-part drama skit, PART 2 "THE RECORD"  (SKIT_DIR=msj2)
# The song gets finished (3 a.m., Atlanta 2000), the release party (Stankonia, Oct 31 2000) where other artists react,
# then the next morning Miss Jackson hears it on the radio -> cliffhanger. Dialogue original + dramatized, no lyrics.
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_msjackson1.py')).read())
use_iconic('KRAYZIE', 'LAYZIE', 'KANYE', 'WAYNE', 'RAE')
for _n in ('KRAYZIE', 'LAYZIE', 'KANYE', 'WAYNE', 'RAE'):
    if _n not in ORDER:
        ORDER.append(_n)
STUDIO_NEON = 'ATLANTA • 2000'


def release_party(ctx, t):
    """Album release party, Halloween night 2000: club lights, neon, orange/black balloons, DJ booth, bar, guests."""
    club_set(ctx, t)
    neon_sign(ctx, 'RELEASE PARTY', 540, 430, 78, '#ff9e00', t)
    neon_sign(ctx, 'OCT 31 • 2000', 540, 525, 54, '#4cc9f0', t)
    for k in range(9):                                                      # orange + black balloons bobbing
        bx = 70 + k * 118; by = 250 + (k % 3) * 40 + 10 * math.sin(t * 1.6 + k)
        line(ctx, bx, by + 40, bx + 6, by + 150, 2, '#adb5bd', 0.7)
        fill_ellipse(ctx, bx, by, 34, 42, ('#ff7b00', '#111111', '#ffb703')[k % 3])
        fill_ellipse(ctx, bx - 10, by - 14, 7, 10, '#ffffff', 0.35)
    for k in range(4):                                                      # jack-o'-lanterns on the bar
        jx = 120 + k * 70
        fill_ellipse(ctx, jx, 1005, 28, 24, '#f77f00'); rect(ctx, jx - 3, 978, 6, 10, '#2d6a4f')
        poly(ctx, [(jx - 14, 1000), (jx - 6, 990), (jx + 2, 1000)], '#ffd60a', 0.9 + 0.1 * math.sin(t * 7 + k))
    fill_rrect(ctx, 60, 1030, 340, 160, 12, '#3d2b1f'); rect(ctx, 60, 1030, 340, 14, '#b08968')     # bar
    for k in range(6):
        fill_rrect(ctx, 90 + k * 50, 1060, 22, 50, 5, ('#2a9d8f', '#e9c46a', '#e76f51')[k % 3], 0.85)
    fill_rrect(ctx, 650, 1050, 380, 140, 14, '#212529'); rect(ctx, 650, 1050, 380, 14, '#ff7b00')  # DJ booth
    for tx in (730, 930):
        fill_ellipse(ctx, tx, 1075, 62, 16, '#111'); fill_ellipse(ctx, tx, 1075, 18, 6, '#ff7b00')
    for k in range(3):                                                      # guests walking behind (no dancing)
        P, O, d, ph, spd = _EXTRAS[k]
        span = W + 300
        x = ((ph * span + d * t * 120) % span) - 150
        draw_person(ctx, P, O, x, 1190, 210, 'r' if d > 0 else 'l', t, 'walk', 'happy', phase=ph * 3)
    for k in range(7):                                                      # sweeping light beams
        a = math.sin(t * 0.9 + k) * 0.5
        poly(ctx, [(540, 120), (540 + 900 * math.sin(a - 0.05), 1300), (540 + 900 * math.sin(a + 0.05), 1300)],
             ('#ff7b00', '#4cc9f0', '#f72585')[k % 3], 0.06)
    rnd = random.Random(9)
    for k in range(60):                                                     # confetti on the floor
        fill_ellipse(ctx, rnd.uniform(0, W), rnd.uniform(1320, H), 5, 3, ('#ff7b00', '#ffd60a', '#4cc9f0', '#f72585')[k % 4], 0.7)


def radio_room(ctx, t):
    """Miss Jackson's living room, the next morning: sun through curtains, striped wallpaper, family frames, wall clock,
    sideboard with a big radio playing (sound waves + notes), couch, coffee table with mug, plant, rug, wood floor."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#f6e7cb'), (1, '#e9d8a6')])
    for c in range(0, W, 54):                                               # striped wallpaper
        rect(ctx, c, 0, 22, 1300, '#e3c88f', 0.45)
    rect(ctx, 0, 1150, W, 150, '#8c5a3c'); rect(ctx, 0, 1150, W, 12, '#5e3b28')                     # wainscot
    fill_rrect(ctx, 600, 230, 380, 420, 10, '#6f4518'); fill_rrect(ctx, 616, 246, 348, 388, 6, '#bde0fe')   # window
    vgrad(ctx, 616, 246, 348, 388, [(0, '#a2d2ff'), (1, '#fefae0')])
    fill_ellipse(ctx, 880, 330, 46, 46, '#ffd60a'); radial_glow(ctx, 880, 330, 160, '#ffd60a', 0.35)
    fill_ellipse(ctx, 700, 560, 90, 40, '#52b788'); fill_ellipse(ctx, 820, 580, 110, 46, '#40916c')    # trees outside
    line(ctx, 790, 246, 790, 634, 8, '#6f4518'); line(ctx, 616, 440, 964, 440, 8, '#6f4518')
    sway = 8 * math.sin(t * 0.8)
    poly(ctx, [(570, 210), (650 + sway, 210), (610 + sway, 690), (570, 690)], '#c1121f')                # curtains
    poly(ctx, [(1010, 210), (930 - sway, 210), (970 - sway, 690), (1010, 690)], '#c1121f')
    rect(ctx, 556, 198, 470, 14, '#3d2b1f')
    poly(ctx, [(616, 634), (964, 634), (1060, 1300), (520, 1300)], '#fff3b0', 0.18)                   # sunbeam
    for k, (fx, fy, fw, fh) in enumerate(((90, 260, 130, 160), (250, 300, 110, 130), (120, 470, 170, 120), (330, 480, 100, 120))):
        fill_rrect(ctx, fx, fy, fw, fh, 6, '#b08968'); fill_rrect(ctx, fx + 10, fy + 10, fw - 20, fh - 20, 4,
                                                                   ('#ffd6a5', '#caffbf', '#9bf6ff', '#ffc6ff')[k])
        fill_ellipse(ctx, fx + fw / 2, fy + fh / 2 - 8, 18, 22, '#6b3e26', 0.55)                     # silhouettes
    fill_ellipse(ctx, 470, 300, 60, 60, '#3d2b1f'); fill_ellipse(ctx, 470, 300, 52, 52, '#fefae0')     # wall clock 8:00
    line(ctx, 470, 300, 470, 262, 5, '#111'); line(ctx, 470, 300, 445, 315, 6, '#111')
    fill_rrect(ctx, 50, 930, 420, 230, 12, '#6f4518'); rect(ctx, 50, 930, 420, 16, '#9c6644')         # sideboard
    for k in range(3):
        fill_rrect(ctx, 70 + k * 135, 970, 120, 170, 6, '#5e3b28'); fill_ellipse(ctx, 130 + k * 135, 1055, 7, 7, '#e9c46a')
    fill_rrect(ctx, 90, 770, 340, 160, 22, '#343a40'); fill_rrect(ctx, 104, 784, 312, 132, 16, '#495057')  # big radio
    pulse = 1 + 0.12 * abs(math.sin(t * 7))
    for sx in (165, 355):
        fill_ellipse(ctx, sx, 850, 52 * pulse, 52 * pulse, '#212529'); fill_ellipse(ctx, sx, 850, 18, 18, '#6c757d')
    fill_rrect(ctx, 220, 800, 80, 34, 6, '#ffd166'); line(ctx, 236 + 48 * (0.5 + 0.5 * math.sin(t * 0.3)), 802, 236 + 48 * (0.5 + 0.5 * math.sin(t * 0.3)), 832, 3, '#e63946')
    line(ctx, 400, 772, 470, 640, 4, '#adb5bd')                                                       # antenna
    for k in range(3):                                                      # sound waves
        r = 60 + ((t * 90 + k * 50) % 150)
        ctx.set_line_width(5); col(ctx, '#e63946'); ctx.arc(260, 850, r + 130, -0.9, -0.3); ctx.stroke()
    for k in range(4):                                                      # floating notes
        ny = 740 - ((t * 60 + k * 70) % 260); nx = 470 + k * 40 + 14 * math.sin(t * 2 + k)
        fill_ellipse(ctx, nx, ny, 12, 9, '#7b2cbf', 0.85); rect(ctx, nx + 9, ny - 36, 4, 36, '#7b2cbf', 0.85)
    fill_rrect(ctx, 640, 960, 400, 200, 40, '#588157'); fill_rrect(ctx, 610, 900, 460, 100, 40, '#3a5a40')   # couch
    fill_rrect(ctx, 650, 935, 90, 70, 20, '#e9c46a'); fill_rrect(ctx, 930, 935, 90, 70, 20, '#e76f51')     # pillows
    rect(ctx, 980, 880, 14, 270, '#6c757d'); poly(ctx, [(940, 820), (1034, 820), (1012, 880), (962, 880)], '#ffe8a3')  # lamp
    fill_rrect(ctx, 0, 1000, 40, 160, 8, '#9c6644'); fill_ellipse(ctx, 20, 960, 60, 70, '#2d6a4f')    # plant
    rect(ctx, 0, 1300, W, H - 1300, '#7f5539')                              # wood floor
    for r in range(1300, H, 44):
        line(ctx, 0, r, W, r, 2, '#5e3b28', 0.6)
    fill_ellipse(ctx, 540, 1700, 470, 170, '#9d0208', 0.85); fill_ellipse(ctx, 540, 1700, 400, 130, '#e9c46a', 0.5)  # rug
    fill_rrect(ctx, 760, 1380, 260, 26, 8, '#6f4518'); rect(ctx, 780, 1406, 12, 70, '#5e3b28'); rect(ctx, 990, 1406, 12, 70, '#5e3b28')
    fill_rrect(ctx, 800, 1340, 40, 42, 6, '#fefae0'); fill_ellipse(ctx, 820, 1340, 18, 5, '#6f4518')  # coffee mug
    for k in range(3):
        fill_ellipse(ctx, 812 + k * 8, 1320 - ((t * 30 + k * 12) % 40), 4, 7, '#ffffff', 0.4)        # steam
    fill_rrect(ctx, 880, 1350, 110, 30, 4, '#f1faee'); text(ctx, 'NEWS', 935, 1372, 18, '#212529')   # newspaper


BG.update(release_party=release_party, radio_room=radio_room)
SET_WEATHER.update(release_party=None, radio_room=None)
SET_SFX.update(release_party='crowd', radio_room=None)
LABELS = {0: ('SORRY, MS. JACKSON', 'PART 2 • DRAMA SKIT'), 4: ('STANKONIA', 'released Oct 31, 2000')}
SLANG = {4: ('JOINT', '= song', 'CHICAGO'), 5: ('WEEZY', '= Lil Wayne', 'NEW ORLEANS'), 7: ('SHAOLIN', '= Staten Island', 'STATEN IS.'),
         10: ('WORD IS BOND', '= I promise', 'STATEN IS.')}
VISION = {}
VSPAN = {}
OPEN_LOOP = {3: ('OCT 31, 2000...', 860), 10: ('NEXT MORNING...', 860), 12: ('WHAT WILL SHE DO?!', 1040)}
GROUPS = [
    dict(lines=[0, 1, 2, 3], cast=['LAYZIE', 'BIGBOI', 'ANDRE', 'KRAYZIE'], lay='rink4', bg='studio_night', wardrobe='none',
         hand=(), no_gesture=True, ex='serious', title='3 A.M.'),
    dict(lines=[4, 5, 6, 7], cast=['KANYE', 'WAYNE', 'ANDRE', 'ODB', 'RAE'], lay='five_b', bg='release_party', wardrobe='none',
         hand=(), no_gesture=True, ex='happy', title='RELEASE PARTY'),
    dict(lines=[8, 9, 10], cast=['EM', 'ANDRE', 'BIGBOI', 'ANDING'], lay='rink4', bg='release_party', wardrobe='none',
         hand=(), no_gesture=True, ex='serious', title='THE HARD PART'),
    dict(lines=[11, 12], cast=['ERYKAH', 'MSJACKSON'], lay='porch2', bg='radio_room', wardrobe='none',
         hand=(), no_gesture=True, ex='serious', title='NEXT MORNING'),
]
ACT_OVR = {}
LISTEN, ADDR = auto_social(GROUPS, {0: 'happy', 1: 'worried', 2: 'serious', 3: 'serious', 4: 'cheer', 5: 'smirk', 6: 'cheer',
                                    7: 'happy', 8: 'serious', 9: 'serious', 10: 'happy', 11: 'shock', 12: 'shock'})
ADDR.update({10: 'viewer'})
HOOK = dict(bg='radio_room', people=[('ERYKAH', 360, 1640, 420, 'r', 'shock'), ('MSJACKSON', 740, 1620, 430, 'l', 'angry')],
            vision=None, vx=600, promise=('ONE SONG. ONE MAMA.', 'DID SHE HEAR IT?'), rewind='ATLANTA, 2000...',
            title='SORRY, MS. JACKSON')
OUTRO = dict(cta='SORRY', cta_sub='for PART 3', banner='TO BE CONTINUED...', title='PART 3 NEXT')

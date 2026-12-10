# "SORRY, MS. JACKSON" - original 3-part drama skit, PART 3 "THE ANSWER"  (SKIT_DIR=msj3)
# Feb 2001: the song hits #1 on the Hot 100. André goes back to the porch; Miss Jackson (as Badu has reportedly said
# her mom did) embraces the song. Feb 2002: the award for Best Rap Performance by a Duo or Group -> THE END.
# Dialogue is original + dramatized, no lyrics. Generic trophy, no real award logos.
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_msjackson1.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'grammy_helpers.py')).read())
use_iconic('KANYE')
if 'KANYE' not in ORDER:
    ORDER.append('KANYE')
STUDIO_NEON = 'ATLANTA • 2001'


def chart_studio(ctx, t):
    """The same studio in the daytime, Feb 2001: a big chart board on the wall with the song climbing to #1."""
    studio_night(ctx, t)
    fill_rrect(ctx, 590, 250, 420, 360, 14, '#0b0c10'); fill_rrect(ctx, 602, 262, 396, 336, 10, '#1d3557')
    text(ctx, 'THIS WEEK', 800, 300, 34, '#ffd60a')
    for k in range(5):
        y = 350 + k * 52
        up = k == 0
        fill_rrect(ctx, 620, y - 22, 360, 44, 8, '#ffd60a' if up else '#264653', 0.95 if up else 0.7)
        text(ctx, f'#{k + 1}', 660, y + 8, 30, '#111' if up else '#fefae0')
        rect(ctx, 700, y - 6, 220 - k * 30, 12, '#111' if up else '#8d99ae', 0.8)
    for k in range(10):                                                     # sparkles round #1
        a = t * 2 + k * 0.63
        fill_ellipse(ctx, 800 + 210 * math.cos(a), 350 + 40 * math.sin(a), 5, 5, '#ffd60a', 0.6 + 0.4 * math.sin(t * 5 + k))


def porch_day(ctx, t):
    """Miss Jackson's house a year later, sunny afternoon: blue sky, flowers, porch swing, door open, birds."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#4cc9f0'), (0.7, '#a2d2ff'), (1, '#e0fbfc')])
    fill_ellipse(ctx, 880, 220, 70, 70, '#ffd60a'); radial_glow(ctx, 880, 220, 260, '#fff3b0', 0.45)
    for k in range(4):                                                      # drifting clouds
        cx = ((k * 300 + t * 14) % (W + 400)) - 200
        fill_ellipse(ctx, cx, 260 + (k % 2) * 80, 150, 44, '#ffffff', 0.9)
    for k in range(3):                                                      # birds
        bx = ((t * 70 + k * 220) % (W + 200)) - 100; by = 420 + k * 30 + 10 * math.sin(t * 3 + k)
        line(ctx, bx - 14, by - 6 * abs(math.sin(t * 8 + k)), bx, by, 3, '#212529'); line(ctx, bx, by, bx + 14, by - 6 * abs(math.sin(t * 8 + k)), 3, '#212529')
    for hx, hc in ((-120, '#ced4da'), (1000, '#e9ecef')):                   # neighbour houses
        rect(ctx, hx, 720, 300, 560, hc); poly(ctx, [(hx - 30, 730), (hx + 150, 590), (hx + 330, 730)], '#6c757d')
        fill_rrect(ctx, hx + 90, 840, 110, 130, 6, '#bde0fe')
    for k in range(6):
        fill_ellipse(ctx, 40 + k * 200, 700 + (k % 2) * 40, 150, 210, ('#2d6a4f', '#40916c')[k % 2], 0.95)
    rect(ctx, 180, 560, 720, 740, '#b5523b')                                # brick front (sunlit)
    for r in range(570, 1300, 30):
        line(ctx, 180, r, 900, r, 2, '#8c3b2b', 0.5)
        for c in range(180 + (r // 30 % 2) * 30, 900, 60):
            line(ctx, c, r, c, r + 30, 1.5, '#8c3b2b', 0.3)
    poly(ctx, [(140, 580), (540, 360), (940, 580)], '#495057'); line(ctx, 140, 580, 940, 580, 10, '#343a40')
    rect(ctx, 730, 400, 60, 120, '#8c3b2b')
    for wx0 in (230, 720):                                                  # windows + flower boxes
        fill_rrect(ctx, wx0, 700, 130, 180, 6, '#bde0fe')
        line(ctx, wx0 + 65, 700, wx0 + 65, 880, 6, '#fefae0'); line(ctx, wx0, 790, wx0 + 130, 790, 6, '#fefae0')
        fill_rrect(ctx, wx0 - 10, 690, 40, 200, 8, '#7b2cbf', 0.9); fill_rrect(ctx, wx0 + 100, 690, 40, 200, 8, '#7b2cbf', 0.9)
        fill_rrect(ctx, wx0 - 15, 885, 160, 26, 4, '#6b4226')
        for f in range(6):
            fill_ellipse(ctx, wx0 + f * 26, 882, 11, 11, ('#ff006e', '#ffbe0b', '#fb5607')[f % 3])
    rect(ctx, 380, 860, 320, 18, '#fefae0')
    rect(ctx, 395, 878, 14, 340, '#fefae0'); rect(ctx, 671, 878, 14, 340, '#fefae0')
    fill_rrect(ctx, 470, 900, 140, 320, 6, '#3d2b1f'); fill_rrect(ctx, 483, 912, 114, 308, 4, '#fefae0')
    text(ctx, '1427', 540, 885, 22, '#3d2b1f')
    sw = 6 * math.sin(t * 1.5)                                              # porch swing
    line(ctx, 420 + sw, 878, 420 + sw, 1000, 3, '#6c757d'); line(ctx, 460 + sw, 878, 460 + sw, 1000, 3, '#6c757d')
    fill_rrect(ctx, 410 + sw, 995, 60, 20, 4, '#9c6644')
    rect(ctx, 370, 1218, 340, 26, '#dee2e6'); rect(ctx, 340, 1244, 400, 30, '#ced4da'); rect(ctx, 310, 1274, 460, 26, '#adb5bd')
    for k in range(18):                                                     # picket fence
        fx = 20 + k * 60
        if 250 < fx < 830:
            continue
        poly(ctx, [(fx, 1250), (fx + 20, 1230), (fx + 40, 1250), (fx + 40, 1330), (fx, 1330)], '#ffffff')
    rect(ctx, 0, 1270, 250, 12, '#ffffff'); rect(ctx, 830, 1270, 250, 12, '#ffffff')
    rect(ctx, 905, 1150, 12, 140, '#495057'); fill_rrect(ctx, 870, 1110, 82, 46, 12, '#1d3557')
    rect(ctx, 0, 1300, W, H - 1300, '#52b788')                              # green lawn + walkway
    poly(ctx, [(400, 1300), (680, 1300), (820, 1920), (260, 1920)], '#ced4da')
    rnd = random.Random(4)
    for k in range(40):                                                     # lawn flowers
        x = rnd.uniform(0, W)
        if 240 < x < 840:
            continue
        fill_ellipse(ctx, x, rnd.uniform(1330, H), 7, 7, ('#ffbe0b', '#ff006e', '#ffffff')[k % 3])


def award_stage(ctx, t):
    """2002 music awards stage: red curtains, LED wall, gold rim, generic trophy on a pedestal, spotlights, confetti."""
    vgrad(ctx, 0, 0, W, 1300, [(0, '#370617'), (1, '#03071e')])
    for k in range(12):
        x = k * 92
        vgrad(ctx, x, 200, 92, 1100, [(0, '#9d0208'), (0.5, '#d00000'), (1, '#6a040f')])
        line(ctx, x, 200, x, 1300, 3, '#370617', 0.6)
    fill_rrect(ctx, 150, 300, 780, 420, 16, '#03045e')                      # LED wall
    for r in range(6):
        for c in range(11):
            on = (int(t * 6) + r + c) % 5 == 0
            rect(ctx, 170 + c * 68, 320 + r * 64, 62, 58, ('#ffd60a', '#4cc9f0', '#f72585')[(r + c) % 3] if on else '#0d1b2a', 0.85)
    rect(ctx, 0, 180, W, 70, '#d4a017'); text(ctx, 'MUSIC AWARDS  2002', 540, 216, 40, '#370617')
    for k in range(4):
        a = 0.12 + 0.06 * math.sin(t * 2 + k)
        x = 180 + k * 240 + 60 * math.sin(t * 0.8 + k)
        poly(ctx, [(x - 20, 250), (x + 20, 250), (x + 160, 1300), (x - 160, 1300)], '#fff3b0', a)
    rect(ctx, 0, 1180, W, 18, '#d4a017')                                    # stage rim
    rect(ctx, 880, 1000, 120, 180, '#6a040f'); rect(ctx, 870, 990, 140, 14, '#d4a017')
    trophy(ctx, 940, 985, 120, t)
    fill_rrect(ctx, 90, 960, 60, 220, 8, '#212529'); fill_ellipse(ctx, 120, 950, 16, 22, '#adb5bd')      # mic stand
    for k in range(36):                                                     # falling confetti
        q = (t * 0.35 + k / 36) % 1.0
        rect(ctx, (k * 137) % W, 200 + q * 1100, 12, 6, ('#ffd60a', '#f72585', '#4cc9f0', '#ffffff')[k % 4])
    rect(ctx, 0, 1300, W, H - 1300, '#3d0c11')
    for r in range(1300, H, 50):
        line(ctx, 0, r, W, r, 2, '#6a040f', 0.6)
    for k in range(12):                                                     # crowd glow at the front
        fill_ellipse(ctx, 45 + k * 92, H - 40, 46, 56, '#000000', 0.55)


LAY['porch3w'] = [(250, 1665, 430), (575, 1600, 405), (875, 1585, 390)]
BG.update(chart_studio=chart_studio, porch_day=porch_day, award_stage=award_stage)
SET_WEATHER.update(chart_studio=None, porch_day='clear', award_stage=None)
SET_SFX.update(chart_studio='vinyl', porch_day=None, award_stage='crowd')
LABELS = {0: ('SORRY, MS. JACKSON', 'PART 3 • DRAMA SKIT'), 1: ('#1 ON THE HOT 100', 'February 2001'),
          4: ('TRUE STORY', 'Badu has said her mom embraced the song'), 7: ('BEST RAP PERFORMANCE', 'by a Duo or Group • 2002')}
SLANG = {6: ('THREE STACKS', '= André 3000', 'ATLANTA'), 8: ('BABY', "= Dirty's word for everybody", 'BROOKLYN'),
         11: ('WORD IS BOND', '= I promise', 'STATEN IS.')}
VISION = {}
VSPAN = {}
OPEN_LOOP = {1: ('THAT AFTERNOON...', 860), 5: ('ONE YEAR LATER...', 860)}
GROUPS = [
    dict(lines=[0, 1], cast=['BIGBOI', 'ANDRE'], lay='porch2', bg='chart_studio', wardrobe='none',
         hand=(), no_gesture=True, ex='happy', title='FEB 2001'),
    dict(lines=[2, 3, 4, 5], cast=['ANDRE', 'MSJACKSON', 'ERYKAH'], lay='porch3w', bg='porch_day', weather='clear', wardrobe='none',
         hand=(), no_gesture=True, ex='serious', title='THE PORCH'),
    dict(lines=[6, 7, 8, 9], cast=['METH', 'EM', 'ANDRE', 'ODB', 'KANYE'], lay='five_b', bg='award_stage', wardrobe='none',
         hand=(), no_gesture=True, ex='happy', title='FEB 2002'),
    dict(lines=[10, 11], cast=['BIGBOI', 'ANDRE', 'ANDING'], lay='porch3', bg='award_stage', wardrobe='none',
         hand=(), no_gesture=True, ex='happy', title='THE SPEECH'),
]
ACT_OVR = {}
LISTEN, ADDR = auto_social(GROUPS, {0: 'cheer', 1: 'serious', 2: 'worried', 3: 'serious', 4: 'happy', 5: 'cheer', 6: 'cheer',
                                    7: 'happy', 8: 'cheer', 9: 'happy', 10: 'happy', 11: 'happy'})
LISTEN[2]['ANDRE'] = 'worried'
ADDR.update({11: 'viewer'})
HOOK = dict(bg='porch_day', people=[('ANDRE', 330, 1660, 440, 'r', 'worried'), ('MSJACKSON', 760, 1610, 420, 'l', 'serious')],
            vision=None, vx=600, promise=('SHE HEARD THE SONG.', 'WILL SHE FORGIVE HIM?'), rewind='ATLANTA, 2001...',
            title='SORRY, MS. JACKSON')
OUTRO = dict(cta='FORGIVEN', cta_sub='if you loved the series', banner='THE END', title='THE END')

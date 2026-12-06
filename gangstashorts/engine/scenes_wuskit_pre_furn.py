"""Wu-Tang skit (HUMAN mode): 'The Kung Fu Tape'. Original skit in the raw style of the 1993 Wu-Tang skits.
Rae vs Meth over a borrowed tape -> U-God & Ghost bang on the door -> bad news -> they rush out into Park Hill.
4 members, 4 lines each, alternating. Line timing from ../wu-skit/lines.json."""
import cows  # first: lip sync / speaker hooks
import json, os
from batch2_common import *
from scenes_nwa import label, stamp
from scenes_wu import vhs, tv, mini_fight, RAE, METH, UGOD, GHOST, O_RAE, O_METH, O_UGOD, O_GHOST
from scenes_wuhuman import slang_card, smooth
import streetscape as SS
import copy
import engine as E

PREFIX = 'gangstashorts_wu_skit'
LOOP_BORDER = 'flush'
STYLE_25D = True
TITLE_Y = 300
BADGE_POS = (840, 430)
THEME.update(gold='#ffcc00', red='#d62828', black='#0b0b0b')
RED = '#d62828'
GOLD = '#ffcc00'
LY = 470
ORDER = ['RAE', 'METH', 'UGOD', 'GHOST']
CAST = {'RAE': (RAE, O_RAE), 'METH': (METH, O_METH), 'UGOD': (UGOD, O_UGOD), 'GHOST': (GHOST, O_GHOST)}
LINES = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'wu-skit', 'lines.json')))

# line -> label (top, sub or None for a stamp)
LABELS = {0: ('PARK HILL, SHAOLIN', "1993 · METH'S CRIB"), 3: ('THE BORROWED TAPE', 'KUNG FU CLASSIC · GONE'),
          7: ('KNOCK KNOCK', None), 9: ('BAD NEWS', "LIL' DEE · FICTIONAL")}
SLANG = {1: ('GOD', '= what Wu brothers call each other'), 2: ('SON', '= my man, homie'),
         4: ('FORTIES', '= 40-ounce bottles'), 9: ('WORD IS BOND', "= I swear it's true"),
         10: ('WORD TO MOTHER', '= I swear on my mother'), 11: ('WORD LIFE', '= on my life')}

# ------------------------------------------------------------------ vision bubbles: the scene they are talking about
TRAE, TMETH, TGHOST = copy.copy(RAE), copy.copy(METH), copy.copy(GHOST)
from scenes_nwa import police_lights
DEE = Person('#5a3420', 'short', '#0d0907', build=0.95, heritage='black')
O_DEE = outfit(shirt='#f1faee', pants='#1f2a44', shoes='#f1faee', hat=('cap', '#d62828'))
P1 = Person('#8d5524', 'short', '#0d0907', build=1.0, heritage='black'); O_P1 = outfit(shirt='#ffbe0b', pants='#264653', shoes='#ffffff')
P2 = Person('#c68642', 'long', '#2b1a10', female=True, heritage='latino'); O_P2 = outfit(shirt='#e76f51', pants='#1d3557', shoes='#ffffff')
P3 = Person('#3d2314', 'short', '#0d0907', build=1.1, heritage='black'); O_P3 = outfit(shirt='#3a86ff', pants='#222222', shoes='#e63946')
P4 = Person('#6b3e26', 'long', '#0d0907', female=True, heritage='black'); O_P4 = outfit(shirt='#8338ec', pants='#222222', shoes='#ffffff')
COP = Person('#e0ac69', 'short', '#3b2a1a', build=1.1, heritage='white'); O_COP = police_uniform()
EMT = Person('#8d5524', 'short', '#0d0907', build=1.0, heritage='black'); O_EMT = outfit(shirt='#f8f9fa', pants='#1d3557', shoes='#111111', tag='EMT')
VBX0, VBY0, VBX1, VBY1 = 175, 560, 905, 975
BLOOD, BLOOD2 = '#8a0f0f', '#5c0909'


def _night(ctx, t, floor='#343a40'):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#0b132b'), (1, '#1c2541')])
    rnd = random.Random(9)
    for bx in (190, 400, 700):
        rect(ctx, bx, 590, 170, 330, '#22223b')
        for r in range(7):
            for c in range(4):
                if rnd.random() < 0.5:
                    rect(ctx, bx + 14 + c * 40, 606 + r * 42, 20, 18, '#ffd166', 0.55)
    rect(ctx, VBX0, 900, VBX1 - VBX0, 80, floor)


def _tape_line(ctx, y, t):   # yellow POLICE LINE tape
    ctx.save(); ctx.translate(VBX0, y); ctx.rotate(-0.04)
    rect(ctx, 0, -12, VBX1 - VBX0, 24, '#ffd60a')
    for k in range(6):
        text(ctx, 'POLICE LINE', 70 + k * 150, 0, 15, '#111')
    ctx.restore()


def _laid(ctx, P, O, x, y, h, t, ex='pain', spot='head'):
    """A person lying on the ground (head left) - used for the victim."""
    ctx.save(); ctx.translate(x, y); ctx.rotate(-PI / 2 + 0.05)
    draw_person(ctx, P, O, 0, 0, h, 'front', t, 'clutch', ex, phase=0.0)
    # blood spot soaking the shirt at the side of the chest (spreads slowly)
    grow = 1.0 + 0.15 * clamp((t % 6) / 6)
    if spot == 'chest':
        fill_ellipse(ctx, h * 0.04, -h * 0.47, h * 0.07 * grow, h * 0.06 * grow, BLOOD, 0.95)
    ctx.restore()
    # blood pooling on the pavement (under the head for a head shot) - no wound shown
    px = x - (h * 0.86 if spot == 'head' else h * 0.45)
    fill_ellipse(ctx, px, y + 10, h * 0.17 * grow, h * 0.035, BLOOD, 0.88)
    fill_ellipse(ctx, px - h * 0.03, y + 10, h * 0.07, h * 0.015, BLOOD2, 0.9)


def _vb_shelf(ctx, t):    # "I ain't got that joint no more": the empty slot on the shelf
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#6b4f3a'), (1, '#3e2c20')])
    fill_rrect(ctx, 230, 820, 620, 30, 4, '#3d2b1f')
    for k in range(7):
        x = 260 + k * 84
        if k == 3:
            p = 1 + 0.08 * math.sin(t * 6)
            ellipse(ctx, x + 32, 735, 62 * p, 92 * p); ctx.set_line_width(7); col(ctx, RED); ctx.stroke()
            text(ctx, '?', x + 32, 735, 80, RED)
            continue
        fill_rrect(ctx, x, 650, 64, 170, 4, ['#111', '#1d3557', '#111', '', '#6a040f', '#111', '#264653'][k])
        rect(ctx, x + 8, 680, 48, 60, '#f1faee', 0.85)
    text(ctx, 'EMPTY SLOT', 540, 905, 34, '#ffd166')


def _vb_flash(ctx, t):    # last week: Rae hands Meth the tape (sepia memory)
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#f4d6a0'), (1, '#c99a6b')])
    rect(ctx, VBX0, 860, VBX1 - VBX0, 120, '#8b5e3c', 0.6)
    fill_rrect(ctx, 700, 620, 160, 120, 8, '#3d2b1f'); fill_rrect(ctx, 712, 632, 136, 96, 6, '#ffb703')
    draw_person(ctx, TRAE, O_RAE, 420, 960, 300, 'r', t, 'point', 'happy', phase=0.2)
    draw_person(ctx, TMETH, O_METH, 640, 960, 300, 'l', t, 'stand', 'happy', phase=0.5)
    vhs(ctx, 530, 790 + 6 * math.sin(t * 3), 0.42, 'KUNG FU CLASSIC')
    text(ctx, '"HOLD THIS, GOD. BRING IT BACK."', 540, 950, 22, '#3d2b1f')


def _vb_party(ctx, t):    # last night: the whole cipher in the crib, someone slips the tape in his jacket
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#3c096c'), (1, '#10002b')])
    moving_beams(ctx, t, n=3, top=VBY0, bottom=VBY1, a=0.18)
    fill_rrect(ctx, 200, 860, 250, 70, 20, '#6d597a')
    for k in range(3):
        fill_rrect(ctx, 225 + k * 40, 815, 22, 52, 6, '#6b4226'); rect(ctx, 231 + k * 40, 803, 10, 14, '#6b4226')
    fill_rrect(ctx, 760, 880, 120, 60, 10, '#2b2d42')
    for x in (785, 855):
        fill_ellipse(ctx, x, 910, 18, 18, '#111')
    for k, (P, O) in enumerate(((P1, O_P1), (P2, O_P2), (P4, O_P4))):
        draw_person(ctx, P, O, 250 + k * 165, 975, 260, 'front', t, 'dance', 'cheer', phase=k * 0.7)
    draw_person(ctx, P3, O_P3, 760, 975, 270, 'r', t, 'walk', 'smirk', phase=0.3)
    p = clamp(((t * 0.8) % 3) / 2)
    vhs(ctx, 700 + 60 * p, 820 + 40 * p, 0.3, 'KUNG FU')
    ellipse(ctx, 730, 840, 70, 80); ctx.set_line_width(5); col(ctx, RED); ctx.stroke()


def _vb_cash(ctx, t):     # "three new ones": three tapes + cash
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#2d6a4f'), (1, '#081c15')])
    for k in range(4):
        vhs(ctx, 300 + k * 160, 770 + 8 * math.sin(t * 4 + k), 0.55, 'KUNG FU')
    rnd = random.Random(int(t * 3))
    for k in range(9):
        x = 200 + (k * 83 + t * 60) % 680; y = 600 + ((k * 137 + t * 220) % 360)
        ctx.save(); ctx.translate(x, y); ctx.rotate(0.4 * math.sin(t * 3 + k))
        fill_rrect(ctx, -34, -16, 68, 32, 3, '#95d5b2'); text(ctx, '$', 0, 0, 22, '#1b4332'); ctx.restore()
    fill_rrect(ctx, 380, 900, 320, 52, 10, '#081c15'); text(ctx, 'x4 NEW TAPES', 540, 926, 34, '#ffd166')


def _vb_stairs(ctx, t):   # Ghost running up the project stairwell
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#adb5bd'), (1, '#6c757d')])
    for k in range(8):
        rect(ctx, VBX0 + k * 95, 960 - k * 48, 300, 14, '#495057')
    text(ctx, 'SHAOLIN', 300, 640, 40, '#9d0208'); text(ctx, 'WU', 760, 690, 46, '#ffbe0b')
    x = 300 + 380 * ((t * 0.35) % 1)
    draw_person(ctx, TGHOST, O_GHOST, x, 960 - (x - VBX0) * 0.5 + 60, 260, 'r', t * 2.2, 'walk', 'worried', phase=0.2)


def _vb_shot(ctx, t):     # minutes ago, in front of the building by the benches
    _night(ctx, t)
    fill_rrect(ctx, 560, 845, 240, 16, 4, '#6d4c41'); rect(ctx, 575, 861, 10, 40, '#3d2b1f'); rect(ctx, 775, 861, 10, 40, '#3d2b1f')
    _laid(ctx, DEE, O_DEE, 700, 945, 250, t)
    for k, xx in enumerate((740, 770)):        # shell casings
        ctx.save(); ctx.translate(xx, 955 - k * 6); ctx.rotate(0.6 + k); fill_rrect(ctx, -7, -3, 14, 6, 2, '#d4a017'); ctx.restore()
    draw_person(ctx, P3, O_P3, 330, 975, 250, 'r', t, 'comfort', 'sad', phase=0.4)        # friend kneeling over him
    draw_person(ctx, P4, O_P4, 835, 975, 250, 'l', t, 'hands_up', 'shock', phase=0.9)      # neighbor screaming
    police_lights(ctx, t, a=0.18)


def _vb_building(ctx, t): # "right in front of the building": crowd + police tape + cop
    _night(ctx, t)
    fill_rrect(ctx, 470, 760, 160, 160, 4, '#495057'); text(ctx, 'BLDG 4', 550, 740, 26, '#ffd166')
    _laid(ctx, DEE, O_DEE, 640, 950, 210, t)
    for k, (P, O) in enumerate(((P1, O_P1), (P2, O_P2), (P4, O_P4))):
        draw_person(ctx, P, O, 230 + k * 95, 975, 240, 'r', t, 'stand', 'sad', phase=k)
    draw_person(ctx, COP, O_COP, 800, 975, 270, 'l', t, 'hands_up', 'serious', phase=0.2)
    _tape_line(ctx, 900, t)
    police_lights(ctx, t, a=0.2)


def _vb_benches(ctx, t):  # ambulance at the Park Hill benches, EMTs with a stretcher
    _night(ctx, t)
    fill_rrect(ctx, 620, 720, 270, 180, 10, '#f8f9fa'); rect(ctx, 620, 790, 270, 18, RED)
    text(ctx, 'AMBULANCE', 755, 760, 24, RED)
    on = int(t * 5) % 2
    fill_rrect(ctx, 650, 704, 60, 18, 5, RED if on else '#7a0000'); fill_rrect(ctx, 800, 704, 60, 18, 5, '#3a86ff' if not on else '#0a2a66')
    fill_rrect(ctx, 330, 900, 270, 26, 6, '#adb5bd')          # stretcher
    _laid(ctx, DEE, O_DEE, 580, 895, 210, t)
    draw_person(ctx, EMT, O_EMT, 250, 975, 260, 'r', t, 'push', 'serious', phase=0.1)
    draw_person(ctx, P3, O_P3, 640, 975, 250, 'l', t, 'clutch', 'sad', phase=0.6)
    _tape_line(ctx, 940, t)
    police_lights(ctx, t, a=0.15)


def _vb_sirens(ctx, t):   # "Shaolin is hot tonight": squad cars racing through Park Hill, helicopter light
    _night(ctx, t)
    ctx.save(); ctx.move_to(720, VBY0); ctx.line_to(560, 980); ctx.line_to(900, 980); ctx.close_path(); col(ctx, '#fff3c4', 0.18); ctx.fill(); ctx.restore()
    fill_ellipse(ctx, 720, 600, 40, 14, '#111')
    for k in range(2):
        x = VBX0 - 300 + ((t * 420 + k * 420) % (VBX1 - VBX0 + 600))
        draw_car(ctx, x, 960, 260, '#f8f9fa', 1, t, kind='police', speed=1.0, sirens=True)
    police_lights(ctx, t, a=0.22)


VISION = {1: (_vb_shelf, 'MY SHELF'), 3: (_vb_flash, 'LAST WEEK'), 4: (_vb_party, 'LAST NIGHT'), 6: (_vb_cash, 'FOUR MORE'),
          9: (_vb_shot, 'MINUTES AGO'), 10: (_vb_building, 'IN FRONT OF BLDG 4'), 11: (_vb_benches, 'PARK HILL BENCHES')}
VSPAN = {9: (9, 11), 10: (9, 11), 11: (9, 11)}


def vision_bubble(ctx, t, tg, ln, sx, draw, cap):
    ls = tg - ln['start']; dur = ln['end'] - ln['start']
    p = ease_out_back(clamp(ls / 0.35)) * (1 - smooth((ls - (dur - 0.35)) / 0.35))
    if p <= 0.01:
        return
    cx, cy = (VBX0 + VBX1) / 2, (VBY0 + VBY1) / 2
    ctx.save(); ctx.translate(cx, cy); ctx.scale(p, p); ctx.translate(-cx, -cy)
    # thought-bubble tail toward the speaker's head
    for k, r in enumerate((26, 17, 10)):
        fx = cx + (sx - cx) * (0.35 + 0.22 * k); fy = VBY1 + 30 + k * 34
        fill_ellipse(ctx, fx, fy, r, r, '#ffffff'); ellipse(ctx, fx, fy, r, r); ctx.set_line_width(5); col(ctx, '#111'); ctx.stroke()
    fill_rrect(ctx, VBX0 - 12, VBY0 - 12, VBX1 - VBX0 + 24, VBY1 - VBY0 + 24, 60, '#ffffff')
    ctx.save(); rrect(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, 50); ctx.clip()
    draw(ctx, t)
    ctx.restore()
    rrect(ctx, VBX0 - 12, VBY0 - 12, VBX1 - VBX0 + 24, VBY1 - VBY0 + 24, 60); ctx.set_line_width(7); col(ctx, '#111'); ctx.stroke()
    fill_rrect(ctx, VBX0 + 30, VBY0 + 18, 30 + 17 * len(cap), 46, 10, RED)
    text(ctx, cap, VBX0 + 45 + 8.5 * len(cap), VBY0 + 41, 26, '#ffffff')
    ctx.restore()


# ------------------------------------------------------------------ backdrops
def crib(ctx, t):
    """Small 1993 project apartment: paneled wall, window on the towers, TV with a kung fu flick, VHS shelf."""
    vgrad(ctx, 0, 0, W, H, [(0, '#6b4f3a'), (1, '#3e2c20')])
    for k in range(12):
        rect(ctx, k * 92, 250, 5, 900, '#000', 0.10)
    # window: night towers with lit windows
    fill_rrect(ctx, 640, 380, 300, 330, 8, '#e9e3d5')
    vgrad(ctx, 655, 395, 270, 300, [(0, '#0b132b'), (1, '#1c2541')])
    rnd = random.Random(4)
    for bx in (670, 780, 860):
        rect(ctx, bx, 470 + (bx % 3) * 20, 70, 230, '#22223b')
        for r in range(7):
            for c in range(3):
                if rnd.random() < 0.45:
                    rect(ctx, bx + 8 + c * 21, 482 + (bx % 3) * 20 + r * 30, 12, 14, '#ffd166', 0.8)
    line(ctx, 790, 395, 790, 695, 7, '#e9e3d5'); line(ctx, 655, 545, 925, 545, 7, '#e9e3d5')
    # poster (generic kung fu bill)
    fill_rrect(ctx, 175, 360, 190, 260, 4, '#9d0208')
    text(ctx, 'KUNG FU', 270, 410, 30, GOLD); text(ctx, 'DOUBLE', 270, 450, 22, '#fff'); text(ctx, 'FEATURE', 270, 478, 22, '#fff')
    fill_ellipse(ctx, 270, 545, 40, 40, '#111')
    # floor + rug
    rect(ctx, 0, 1150, W, H - 1150, '#5a4636')
    for k in range(10):
        line(ctx, k * 120, 1150, k * 120 - 200, H, 3, '#000', 0.12)
    fill_ellipse(ctx, 540, 1420, 470, 120, '#7b2d26', 0.55)
    # TV stand + TV playing a kung fu movie
    fill_rrect(ctx, 380, 980, 330, 190, 6, '#3d2b1f')
    tv(ctx, 545, 870, 260, 190, t, mini_fight)
    # VHS shelf with one empty slot (the missing tape)
    fill_rrect(ctx, 175, 700, 200, 24, 4, '#3d2b1f')
    for k in range(5):
        if k == 2:
            rrect(ctx, 192 + k * 36, 630, 30, 70, 3); ctx.set_line_width(3); col(ctx, RED); ctx.stroke()
            continue
        fill_rrect(ctx, 192 + k * 36, 630, 30, 70, 3, ['#111', '#1d3557', '#111', '#6a040f', '#111'][k])
    # boombox
    fill_rrect(ctx, 760, 1080, 200, 90, 12, '#2b2d42')
    for x in (800, 920):
        fill_ellipse(ctx, x, 1125, 30, 30, '#111'); fill_ellipse(ctx, x, 1125, 12, 12, '#555')
    particles(ctx, t, n=10, seed=7, c='#ffffff', a=0.15)


KNOCKS = [0.18, 0.36, 0.62, 0.80, 1.10, 2.36]   # 4 knocks, then a pound on each 'Ayo!'


def knock_p(ls):
    """1 = fist on the door at each thud; swings back in between."""
    if ls < 0 or ls > 2.7:
        return None
    d = min(abs(ls - k) for k in KNOCKS)
    return clamp(1 - d / 0.09) ** 0.6


def hallway(ctx, t):
    """Project hallway: painted cinder block, flickering fluorescent tube, apartment door 4C that shakes on knocks."""
    vgrad(ctx, 0, 0, W, H, [(0, '#8d99ae'), (1, '#5c677d')])
    for r in range(26):
        off = 60 if r % 2 else 0
        for c in range(-1, 9):
            rrect(ctx, c * 140 + off, 250 + r * 52, 136, 48, 3); ctx.set_line_width(2); col(ctx, '#4a5568', 0.35); ctx.stroke()
    flick = 0.25 if (int(t * 13) % 17 == 0) else 1.0
    fill_rrect(ctx, 340, 262, 400, 26, 8, '#f8f9fa', flick)
    rect(ctx, 0, 288, W, 500, '#fffbe6', 0.06 * flick)
    rect(ctx, 0, 1600, W, H - 1600, '#6c757d')
    for k in range(6):
        line(ctx, 0, 1600 + k * 60, W, 1600 + k * 60, 2, '#000', 0.08)
    # door (shakes on the knocks at the start of U-God's first line)
    tl = LINES[7]['start']
    tg = t  # scene time ~ story time inside this group
    sh = 0.0
    for k in KNOCKS:                      # a short rattle right after every thud
        d = tg - tl - k
        if 0 <= d < 0.16:
            sh += 7 * math.sin(d * 120) * (1 - d / 0.16)
    dx = 170 + sh
    fill_rrect(ctx, dx - 22, 860, 324, 745, 4, '#343a40')       # frame, bottom on the floor line
    fill_rrect(ctx, dx, 880, 280, 722, 4, '#9c2a2a')
    rrect(ctx, dx + 32, 925, 216, 280, 4); ctx.set_line_width(4); col(ctx, '#000', 0.25); ctx.stroke()
    rrect(ctx, dx + 32, 1240, 216, 320, 4); ctx.set_line_width(4); col(ctx, '#000', 0.25); ctx.stroke()
    fill_ellipse(ctx, dx + 140, 960, 10, 10, '#ced4da')
    fill_ellipse(ctx, dx + 245, 1240, 16, 16, GOLD)
    text(ctx, '4C', dx + 140, 1040, 46, GOLD)
    for k in KNOCKS:                      # impact puff where the fist lands
        d = tg - tl - k
        if 0 <= d < 0.2:
            fill_ellipse(ctx, dx + 262, 1215, 26 + 120 * d, 26 + 120 * d, '#ffffff', 0.45 * (1 - d / 0.2))


def doorway(ctx, t):
    """Inside the crib by the open front door, hallway light pouring in."""
    crib(ctx, t)
    rect(ctx, 0, 0, W, H, '#000', 0.25)
    fill_rrect(ctx, 760, 860, 320, 760, 4, '#343a40')
    vgrad(ctx, 780, 880, 280, 740, [(0, '#e9ecef'), (1, '#adb5bd')])
    ctx.move_to(780, 1620); ctx.line_to(1060, 1620); ctx.line_to(1180, H); ctx.line_to(640, H); ctx.close_path()
    col(ctx, '#fffbe6', 0.10); ctx.fill()


def park_hill(ctx, t):
    SS.projects(ctx, t, night=True, seed=5)
    # street lamp glow + red/blue light far down the block (no gore, just the sense of trouble)
    for x in (180, 900):
        rect(ctx, x - 5, 760, 10, 520, '#2b2d42')
        fill_ellipse(ctx, x, 760, 26, 16, '#fff3c4')
        fill_ellipse(ctx, x, 800, 150, 110, '#fff3c4', 0.10)
    a = 0.5 + 0.5 * math.sin(t * 9)
    fill_ellipse(ctx, 540, 1080, 260, 70, '#d62828', 0.12 * a)
    fill_ellipse(ctx, 640, 1080, 260, 70, '#3a86ff', 0.12 * (1 - a))


LISTEN = {0: {'METH': 'worried'}, 1: {'METH': 'worried'}, 2: {'RAE': 'angry'}, 3: {'METH': 'worried'}, 4: {'RAE': 'angry'},
          5: {'METH': 'angry'}, 6: {'RAE': 'angry'}, 7: {'GHOST': 'worried'},
          8: {'METH': 'worried', 'GHOST': 'worried', 'UGOD': 'worried'}, 9: {'RAE': 'shock', 'METH': 'shock', 'UGOD': 'sad'},
          10: {'RAE': 'shock', 'METH': 'sad', 'GHOST': 'sad'}, 11: {'RAE': 'sad', 'METH': 'sad', 'UGOD': 'sad'}}


# who each line is said TO
ADDR = {0: 'METH', 1: 'METH', 2: 'RAE', 3: 'METH', 4: 'RAE', 5: 'METH', 6: 'RAE', 7: 'door_l',
        8: 'GHOST', 9: 'RAE', 10: 'RAE', 11: 'RAE'}


BG = {'crib': crib, 'hall': hallway, 'door': doorway, 'park': park_hill}
LAY = {
    'duo': [(320, 1650, 440), (760, 1650, 440)],
    'hall': [(600, 1650, 440), (860, 1650, 440)],
    'quad': [(180, 1630, 390), (410, 1655, 400), (670, 1655, 400), (900, 1630, 390)],
}
GROUPS = [
    dict(lines=[0, 1, 2, 3, 4, 5, 6], cast=['METH', 'RAE'], lay='duo', bg='crib', hand=('point',), ex='serious', title='THE KUNG FU TAPE'),
    dict(lines=[7], cast=['UGOD', 'GHOST'], lay='hall', bg='hall', hand=(), ex='worried', knock='UGOD', title='APARTMENT 4C'),
    dict(lines=[8, 9, 10, 11], cast=['RAE', 'METH', 'GHOST', 'UGOD'], lay='quad', bg='door', hand=(), ex='worried', title='WORD IS BOND'),
]


FREEZE = {'novb': False}


def make_group(gi, G):
    lines = [LINES[k] for k in G['lines']]
    g0, g1 = lines[0]['start'], lines[-1]['end']
    pos = dict(zip(G['cast'], LAY[G['lay']]))

    def spk(tg):
        for k, ln in zip(G['lines'], lines):
            if ln['start'] <= tg < ln['end']:
                return k, ln
        return (G['lines'][-1], lines[-1]) if tg >= g1 else (G['lines'][0], lines[0])

    def weight(who, tg):
        w = 0.0
        for ln in lines:
            if ln['who'] == who:
                w = max(w, smooth((tg - ln['start'] + 0.25) / 0.5) * smooth((ln['end'] + 0.25 - tg) / 0.5))
        return w

    def body(ctx, t, tg):
        li, ln = spk(tg)
        BG[G['bg']](ctx, tg if G['bg'] == 'hall' else t)
        ls = tg - ln['start']
        hand = None
        if G['hand']:
            for k in range(len(lines) - 1):
                b = lines[k]['end']
                if b - 0.15 <= tg < b + 1.05 and lines[k]['who'] != lines[k + 1]['who']:
                    hand = (lines[k]['who'], lines[k + 1]['who'], G['hand'][k % len(G['hand'])],
                            math.sin(PI * clamp((tg - b + 0.15) / 1.2)))
        cur = ln['who']
        people = []
        for n in G['cast']:
            x, y, h = pos[n]
            wgt = weight(n, tg)
            y2 = y + 40 * wgt
            h2 = h * (1 + 0.22 * wgt)
            act, ex = 'stand', LISTEN.get(li, {}).get(n, G['ex'])
            sx = pos[cur][0]
            if n == cur:    # the speaker turns to the person he is talking to (3/4 view so the lip sync still reads)
                tgt = ADDR.get(li)
                tx = pos[tgt][0] if tgt in pos else ({'door_l': 0, 'door_r': W}.get(tgt, x))
                face = 'r' if tx > x + 5 else ('l' if tx < x - 5 else 'front')
            else:           # listeners turn to the speaker
                face = 'r' if sx > x + 5 else ('l' if sx < x - 5 else 'front')
            if G.get('knock') == n:      # banging on the door, fist hits on every thud
                kp = knock_p(tg - LINES[7]['start'])
                if kp is not None:
                    act, face = 'knock', 'l'
                    E.KNOCK['p'] = kp
            if hand and n in hand[:2]:
                a, bwho, kind, amp = hand
                other = bwho if n == a else a
                d = pos[other][0] - x
                face = 'r' if d > 0 else 'l'
                if kind == 'tap' and n == a:
                    x += math.copysign(max(0.0, abs(d) - 150), d) * amp * 0.85
                    act = 'tap'
                elif kind == 'point' and n == a:
                    act = 'point'
            if G.get('rush') and tg > lines[-1]['start'] + 0.6:     # last line: everybody heads out, walking right
                p = smooth((tg - lines[-1]['start'] - 0.6) / 2.4)
                x += 320 * p
                act, face = 'walk', 'r'
            people.append((y2, n, x, h2, act, face, ex))
        for y2, n, x, h2, act, face, ex in sorted(people):
            P, O = CAST[n]
            draw_person(ctx, P, O, x, y2, h2, face, t, act, ex, phase=ORDER.index(n) * 0.37)
        vb_on = li in VISION and li in SLANG
        if li in LABELS and ls < 4.5 and not vb_on:
            top, sub = LABELS[li]
            if sub is None:
                stamp(ctx, top, tg, ln['start'], y=LY, size=58, red=())
            else:
                label(ctx, top, sub, tg, ln['start'], y=LY)
        if li in VISION and not FREEZE.get('novb'):
            span = VSPAN.get(li)
            if span:     # one bubble stays up across several short lines, only its picture changes
                ln_b = dict(ln, start=LINES[span[0]]['start'], end=LINES[span[1]]['end'])
            else:
                ln_b = ln
            vision_bubble(ctx, t, tg, ln_b, pos[cur][0], *VISION[li])
        sl = SLANG.get(li)
        if sl and ls < 3.8 and not FREEZE.get('novb'):
            ctx.save(); ctx.translate(0, -190 if vb_on else 0)
            slang_card(ctx, tg, ln['start'] + 0.2, *sl)
            ctx.restore()

    def fn(ctx, t, tg):
        din = 1 - smooth((tg - g0) / 0.38) if gi > 0 else 0.0
        dout = smooth((tg - (g1 - 0.28)) / 0.28)
        dx = W * din - W * dout
        if abs(dx) > 1:
            rect(ctx, 0, 0, W, H, '#0b0b0b')
        ctx.save(); ctx.translate(dx, 0)
        body(ctx, t, tg)
        ctx.restore()
        if abs(dx) > 1:
            a = min(1.0, abs(dx) / (W * 0.3))
            rng = random.Random(int(tg * 30))
            for _ in range(26):
                y = rng.uniform(250, 1750); L = rng.uniform(200, 700)
                rect(ctx, rng.uniform(-200, W), y, L, rng.uniform(3, 10), rng.choice((GOLD, RED, '#ffffff')), 0.55 * a)
    return fn, g0, g1


def s_outro(ctx, t, tg):
    """Freeze-frame on the last moment, sepia, with a 'TO BE CONTINUED...' arrow and 'on gangstashorts'."""
    t0 = SLIDES[-1]['start']
    FREEZE['novb'] = True
    FREEZE['fn'](ctx, t0 - 0.35, t0 - 0.35)
    FREEZE['novb'] = False
    rect(ctx, 0, 0, W, H, '#5c3d1e', 0.42)
    rect(ctx, 0, 0, W, H, '#000000', 0.18)
    ls = tg - t0
    p = ease_out_back(clamp(ls / 0.45))
    ctx.save(); ctx.translate(540 + (1 - p) * 900, 790)
    # arrow banner pointing left
    ctx.new_path(); ctx.move_to(-400, 0); ctx.line_to(-320, -78); ctx.line_to(-320, -54); ctx.line_to(400, -54)
    ctx.line_to(400, 54); ctx.line_to(-320, 54); ctx.line_to(-320, 78); ctx.close_path()
    col(ctx, '#f1e3c6'); ctx.fill_preserve(); ctx.set_line_width(8); col(ctx, '#2b1a10'); ctx.stroke()
    text(ctx, 'TO BE CONTINUED...', 40, 0, 56, '#2b1a10')
    ctx.restore()
    q = clamp((ls - 0.6) / 0.4)
    if q > 0:
        text(ctx, 'on', 540, 920, 44, '#ffffff', outline='#000', a=q)
        text(ctx, 'gangstashorts', 540, 1010, 92, GOLD, outline='#000', ow=8, a=q)


SLIDES = []
for gi, G in enumerate(GROUPS):
    fn, g0, g1 = make_group(gi, G)
    SLIDES.append(dict(name=f"{gi + 1:02d}_skit_{gi + 1}", title=G['title'], start=g0, end=g1, fn=fn, trivia=False))
FREEZE.update(fn=SLIDES[-1]['fn'])
SLIDES.append(dict(name=f"{len(GROUPS) + 1:02d}_to_be_continued", title='WORD LIFE', start=SLIDES[-1]['end'], end=SLIDES[-1]['end'] + 4.0, fn=s_outro))

if os.environ.get('DBG'):
    print('L7START', LINES[7]['start'])

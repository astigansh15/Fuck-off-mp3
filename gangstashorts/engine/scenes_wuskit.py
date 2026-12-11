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
LINES = json.load(open(os.path.join(os.path.dirname(__file__), '..', os.environ.get('SKIT_DIR', 'wu-skit'), 'lines.json')))
HOOK_LN = LINES.pop(0) if LINES and LINES[0].get('hook') else None   # the cold-open line, story time 0..H

# ---- talking gestures (user rule 2026-12-06): while explaining, the speaker sometimes presents the bubble / board to the
# audience (open palm raised), touches the chin and looks up when thinking/asking, and throws both arms up in a V on
# "big" words. Auto from the line text (word position estimated by character offset); a spec may set
# GESTURE = {line: [(frac_from, frac_to, 'think'|'big'|'present'), ...]} (an empty list = no gestures on that line).
try:
    _SPEC_TXT = [l.get('text', '') for l in json.load(open(os.path.join(os.path.dirname(__file__), '..',
                 os.environ.get('SKIT_DIR', 'wu-skit'), 'spec.json'))).get('lines', [])]
except Exception:
    _SPEC_TXT = []
_G_THINK = ('balu mu', 'alam mo ba', "alam n'yo ba", 'alam nyo ba', 'hmm', 'ano kaya', 'paano kaya', 'bakit kaya',
            'nanu ya', 'isipin', 'did you know', 'guess what', 'wonder', 'think about')
_G_BIG = ('higante', 'malaki', 'libo-libo', 'grabe', 'capital', 'number one', 'pinakamalaki', 'sobrang', 'dakal',
          'maragul', 'giant', 'huge', 'massive', 'biggest', 'big ', 'million')


def _auto_gestures(i):
    txt = (_SPEC_TXT[i] if i < len(_SPEC_TXT) else '').lower()
    if not txt:
        return []
    n, out = max(1, len(txt)), []
    for kw in _G_THINK:
        k = txt.find(kw)
        if k >= 0:
            f = k / n
            out.append((max(0.0, f - 0.04), min(1.0, f + 0.38), 'think')); break
    for kw in _G_BIG:
        k = txt.find(kw)
        if k >= 0:
            f = k / n
            if not any(a <= f <= b for a, b, _ in out):
                out.append((max(0.0, f - 0.05), min(1.0, f + 0.26), 'big')); break
    if '?' in txt and not any(k == 'think' for _, _, k in out):
        f = txt.find('?') / n
        if not any(a <= f <= b for a, b, _ in out):
            out.append((max(0.0, f - 0.12), min(1.0, f + 0.1), 'shrug'))
    if any(w in txt for w in ('proud', 'pamana', 'sikat', 'legend', 'champion', 'the best', 'pinakamagaling')) and len(out) < 2:
        out.append((0.82, 1.0, 'hips'))
    if not out or (i % 2 == 0 and max(b for _, b, _ in out) < 0.55):    # occasionally present the bubble / board
        out.append((0.5, 0.8, 'present'))
    return out


PROPN = {}


def gesture_at(i, frac):
    g = globals().get('GESTURE', {})
    for a, b, kind in (g[i] if i in g else _auto_gestures(i)):
        if a <= frac < b:
            return kind
    return None
REWIND_AT = (HOOK_LN or {}).get('rewind_at', 2.92)   # seconds into the hook where the VHS rewind sound starts

# line -> label (top, sub or None for a stamp)
LABELS = {0: ('PARK HILL, SHAOLIN', "1993 · METH'S CRIB"), 3: ('THE BORROWED TAPE', 'KUNG FU CLASSIC · GONE'),
          7: ('KNOCK KNOCK', None), 9: ('BAD NEWS', "LIL' DEE · FICTIONAL"),
          12: ('OUTSIDE · BLDG 4', 'MINUTES LATER')}
SLANG = {1: ('GOD', '= what Wu brothers call each other'), 2: ('SON', '= my man, homie'),
         4: ('FORTIES', '= 40-ounce bottles'), 9: ('WORD IS BOND', "= I swear it's true"),
         10: ('WORD TO MOTHER', '= I swear on my mother'), 11: ('WORD LIFE', '= on my life'),
         13: ('CATS', '= dudes, guys')}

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
          9: (_vb_shot, 'MINUTES AGO'), 10: (_vb_building, 'IN FRONT OF BLDG 4'), 11: (_vb_benches, 'PARK HILL BENCHES'),
          13: (_vb_benches, 'PARK HILL BENCHES'), 14: (_vb_party, 'LAST NIGHT'), 15: (_vb_party, 'LAST NIGHT')}
VSPAN = {9: (9, 11), 10: (9, 11), 11: (9, 11), 14: (14, 15), 15: (14, 15)}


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
        rect(ctx, k * 92, 250, 6, 900, '#000', 0.32)
        rect(ctx, k * 92 + 6, 250, 3, 900, '#c9a27a', 0.18)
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
        line(ctx, k * 120, 1150, k * 120 - 200, H, 5, '#000', 0.34)
        line(ctx, k * 120 + 6, 1150, k * 120 - 194, H, 2, '#a07c5c', 0.25)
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
    furniture(ctx, t)
    particles(ctx, t, n=10, seed=7, c='#ffffff', a=0.15)


def furniture(ctx, t):
    """Lived-in 1993 apartment: ceiling lamp, curtains, clock, photos, calendar, side table + lamp + phone,
    plaid couch, coffee table with forties / pizza box / ashtray, armchair, plant."""
    # ceiling lamp
    line(ctx, 540, 240, 540, 300, 3, '#222')
    poly(ctx, [(495, 300), (585, 300), (610, 345), (470, 345)], '#e9c46a')
    fill_ellipse(ctx, 540, 360, 160, 50, '#fff3c4', 0.10)
    # curtains on the window
    for x0 in (612, 930):
        poly(ctx, [(x0, 370), (x0 + 40, 370), (x0 + 46 if x0 > 700 else x0 + 34, 760), (x0 - 6 if x0 < 700 else x0 + 6, 760)], '#a3472a')
        for k in range(3):
            line(ctx, x0 + 10 + k * 10, 380, x0 + 10 + k * 11, 750, 2, '#000', 0.15)
    # wall clock
    fill_ellipse(ctx, 520, 450, 44, 44, '#f1e3c6'); fill_ellipse(ctx, 520, 450, 44, 44, '#000', 0.0)
    ctx.arc(520, 450, 44, 0, 2 * PI); ctx.set_line_width(6); col(ctx, '#3d2b1f'); ctx.stroke()
    line(ctx, 520, 450, 520, 420, 4, '#222'); line(ctx, 520, 450, 542, 458, 3, '#222')
    # framed photos + 1993 calendar
    fill_rrect(ctx, 420, 545, 80, 100, 3, '#c9a227'); fill_rrect(ctx, 428, 553, 64, 84, 2, '#6c8ead')
    fill_ellipse(ctx, 460, 585, 12, 12, '#5a3825'); fill_rrect(ctx, 446, 598, 28, 36, 6, '#222')
    fill_rrect(ctx, 520, 545, 90, 115, 2, '#f8f9fa'); rect(ctx, 520, 545, 90, 26, '#d62828')
    text(ctx, '1993', 565, 566, 18, '#fff')
    for r in range(4):
        for c in range(5):
            rect(ctx, 528 + c * 16, 580 + r * 18, 10, 10, '#adb5bd')
    # side table with lamp + phone (left wall)
    fill_rrect(ctx, 160, 1040, 150, 22, 3, '#4a3426')
    rect(ctx, 172, 1062, 14, 100, '#3d2b1f'); rect(ctx, 284, 1062, 14, 100, '#3d2b1f')
    rect(ctx, 200, 950, 8, 90, '#c9a227')
    poly(ctx, [(170, 950), (238, 950), (222, 895), (186, 895)], '#f1e3c6')
    fill_ellipse(ctx, 204, 960, 80, 40, '#fff3c4', 0.12)
    fill_rrect(ctx, 248, 1012, 52, 28, 6, '#1d1d1d'); fill_rrect(ctx, 244, 1000, 60, 12, 6, '#2b2b2b')
    # plaid couch, mid floor on the left
    fill_rrect(ctx, 150, 1190, 360, 95, 22, '#8c5a2b')           # back
    for k in range(6):
        line(ctx, 175 + k * 58, 1196, 175 + k * 58, 1280, 3, '#5e3a17', 0.5)
    line(ctx, 160, 1235, 500, 1235, 3, '#c98a4b', 0.5)
    fill_rrect(ctx, 165, 1270, 330, 60, 14, '#a0683a')           # seat cushions
    line(ctx, 330, 1272, 330, 1328, 3, '#5e3a17', 0.6)
    fill_rrect(ctx, 130, 1235, 50, 105, 18, '#7a4c22'); fill_rrect(ctx, 480, 1235, 50, 105, 18, '#7a4c22')   # arms
    rect(ctx, 150, 1338, 14, 22, '#2b1a10'); rect(ctx, 496, 1338, 14, 22, '#2b1a10')
    fill_rrect(ctx, 190, 1240, 70, 45, 12, '#e9c46a')            # throw pillow
    # coffee table on the rug: two forties, a pizza box, ashtray, remote
    fill_rrect(ctx, 520, 1330, 230, 26, 5, '#4a3426')
    rect(ctx, 535, 1356, 12, 50, '#3d2b1f'); rect(ctx, 722, 1356, 12, 50, '#3d2b1f')
    for bx in (560, 600):
        fill_rrect(ctx, bx, 1262, 24, 68, 6, '#5c3a12'); rect(ctx, bx + 8, 1246, 8, 18, '#5c3a12')
        rect(ctx, bx + 2, 1290, 20, 24, '#c2a878')
    poly(ctx, [(630, 1322), (720, 1322), (735, 1332), (615, 1332)], '#f1e3c6'); text(ctx, 'PIZZA', 675, 1318, 14, '#d62828')
    fill_ellipse(ctx, 742, 1326, 14, 6, '#6c757d')
    fill_rrect(ctx, 650, 1300, 34, 10, 3, '#111')
    # armchair on the right
    fill_rrect(ctx, 790, 1200, 160, 110, 26, '#2d6a4f')
    fill_rrect(ctx, 800, 1270, 140, 55, 14, '#40916c')
    fill_rrect(ctx, 770, 1250, 38, 85, 14, '#1b4332'); fill_rrect(ctx, 932, 1250, 38, 85, 14, '#1b4332')
    rect(ctx, 790, 1333, 12, 20, '#2b1a10'); rect(ctx, 938, 1333, 12, 20, '#2b1a10')
    # plant in the corner by the TV
    fill_rrect(ctx, 712, 1110, 40, 50, 6, '#9c6644')
    for k, (dx, dy) in enumerate([(-28, -70), (0, -90), (26, -66), (-12, -50), (16, -44)]):
        ctx.move_to(732, 1112); ctx.curve_to(732 + dx * 0.4, 1112 + dy * 0.6, 732 + dx, 1112 + dy, 732 + dx * 1.2, 1112 + dy * 0.9)
        ctx.set_line_width(7); col(ctx, '#2d6a4f' if k % 2 else '#40916c'); ctx.stroke()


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
            rrect(ctx, c * 140 + off, 250 + r * 52, 136, 48, 3); ctx.set_line_width(4); col(ctx, '#2d3748', 0.6); ctx.stroke()
    flick = 0.25 if (int(t * 13) % 17 == 0) else 1.0
    fill_rrect(ctx, 340, 262, 400, 26, 8, '#f8f9fa', flick)
    rect(ctx, 0, 288, W, 500, '#fffbe6', 0.06 * flick)
    rect(ctx, 0, 1600, W, H - 1600, '#6c757d')
    for k in range(6):
        line(ctx, 0, 1600 + k * 60, W, 1600 + k * 60, 4, '#000', 0.25)
    for k in range(10):
        line(ctx, k * 120, 1600, k * 120 - 120, H, 4, '#000', 0.2)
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
          10: {'RAE': 'shock', 'METH': 'sad', 'GHOST': 'sad'}, 11: {'RAE': 'sad', 'METH': 'sad', 'UGOD': 'sad'},
          12: {'METH': 'sad', 'GHOST': 'worried', 'UGOD': 'angry'}, 13: {'RAE': 'angry', 'METH': 'shock', 'UGOD': 'angry'},
          14: {'RAE': 'sad', 'GHOST': 'sad', 'UGOD': 'sad'}, 15: {'METH': 'shock', 'GHOST': 'shock', 'UGOD': 'worried'},
          16: {'RAE': 'angry', 'METH': 'serious', 'GHOST': 'angry'}}


# who each line is said TO
ADDR = {0: 'METH', 1: 'METH', 2: 'RAE', 3: 'METH', 4: 'RAE', 5: 'METH', 6: 'RAE', 7: 'door_l',
        8: 'GHOST', 9: 'RAE', 10: 'RAE', 11: 'RAE', 12: 'GHOST', 13: 'RAE', 14: 'RAE', 15: 'METH', 16: 'RAE'}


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
    dict(lines=[12, 13, 14, 15, 16], cast=['RAE', 'METH', 'GHOST', 'UGOD'], lay='quad', bg='park', hand=(), ex='serious', rush=True, title="LIL' DEE"),
]


FREEZE = {'novb': False}

# ---------- natural staging: two-row depth, perspective size, no full overlaps ----------
HORIZON = 900          # eye-level line; size shrinks toward it
Y_FRONT, H_FRONT = 1670, 380
import engine as _ENG
_ENG.TAG_SCALE = 1.65    # readable name tags


def ppm(y):
    """Pixels per METRE at floor depth y (a 1.8 m person at Y_FRONT is H_FRONT px). Build every set with this so
    doors, windows, furniture and people keep real-world proportions."""
    return H_FRONT / 1.8 * (y - HORIZON) / (Y_FRONT - HORIZON)


def floor_x(x_m, y):
    """Screen x of a point x_m metres left/right of centre, on the floor at depth y (vanishing point at the centre)."""
    return 540 + x_m * ppm(y)


# ---------- wardrobe by weather / place (user rule 2026-12-06) ----------
# G['wardrobe'] = 'beach' | 'hot' | 'rain' | 'cold' | 'formal' | 'none'; else from the weather or the set name.
_WARD_CACHE = {}
# who may be recoloured: the user, his wife and friends (outfits only) + fictional characters. Real public figures and
# real artists keep their researched looks; uniforms never change. A spec adds new fictional names via PASTEL_CAST.
PASTEL_OK = {'ANDING', 'SHI', 'ELGIN', 'ESTRELLA', 'TONYO'}


def _ward_mode(G):
    m = G.get('wardrobe') or globals().get('WARDROBE', {}).get(G.get('bg'))
    if m:
        return None if m == 'none' else m
    # only weather a scene asks for changes clothes (ambient set weather keeps everyone's signature look)
    w, bg = G.get('weather') or '', str(G.get('bg', ''))
    if w in ('rain', 'storm'):
        return 'rain'
    if w == 'snow' or any(k in bg for k in ('snow', 'winter', 'ski')):
        return 'cold'
    if any(k in bg for k in ('beach', 'resort', 'pool', 'boracay', 'island')):
        return 'beach'
    return None


def wear(n, G):
    # weather/place wardrobe, then optional pastel palette: G['palette'] or spec PALETTE = 'pastel' | a pastels.COMBOS name
    P, O = CAST[n]
    m = _ward_mode(G)
    pal = G.get('palette') or globals().get('PALETTE', 'pastel')       # default ON (user 2026-12-06); 'none' turns it off
    if pal == 'none' or not (n in PASTEL_OK or n in globals().get('PASTEL_CAST', ()) or O.get('fictional')):
        pal = None
    if not m and not pal:
        return P, O
    k = (n, m, pal)
    if k not in _WARD_CACHE:
        O2 = E.dress_for(O, m, female=getattr(P, 'female', False), name=n) if m else O
        if pal:
            import pastels as _PS
            O2 = _PS.pastel_outfit(O2, n, None if pal == 'pastel' else pal)
        _WARD_CACHE[k] = O2
    return P, _WARD_CACHE[k]


# ---------- weather (every scene has some) ----------
def _flash_amt(tg, every=7.0, seed=3):
    """Lightning: 0..1 brightness, two quick strobes every ~`every` seconds."""
    k = int(tg // every); ph = tg - k * every
    off = random.Random(k * 31 + seed).uniform(1.0, every - 1.0)
    d = ph - off
    if 0 <= d < 0.09 or 0.16 <= d < 0.24:
        return 1.0
    return max(0.0, 1 - (d - 0.24) / 0.5) * 0.35 if 0.24 <= d < 0.74 else 0.0


def rain_fx(ctx, t, tg, x0=0, y0=0, x1=W, y1=H, n=140, a=0.5, slant=0.22):
    rnd = random.Random(11)
    ctx.save(); ctx.rectangle(x0, y0, x1 - x0, y1 - y0); ctx.clip()
    for k in range(n):
        sp = rnd.uniform(1500, 2300); L = rnd.uniform(26, 50)
        x = x0 + (rnd.uniform(0, x1 - x0 + 400) - tg * sp * slant) % (x1 - x0 + 400) - 200
        y = y0 + (rnd.uniform(0, y1 - y0) + tg * sp) % (y1 - y0 + 60) - 60
        line(ctx, x, y, x - L * slant, y + L, 2, '#cfe3ff', a)
    ctx.restore()


def puddle_fx(ctx, t, tg, y0, y1, n=14):
    rnd = random.Random(5)
    for k in range(n):
        y = rnd.uniform(y0, y1); x = rnd.uniform(150, 930)
        ph = (tg * 1.3 + rnd.random()) % 1
        r = (6 + 30 * ph) * ppm(y) / ppm(Y_FRONT)
        ctx.save(); ctx.translate(x, y); ctx.scale(1, 0.3)
        ctx.arc(0, 0, r, 0, 2 * PI); ctx.restore()
        ctx.set_line_width(2); col(ctx, '#e0f0ff', 0.5 * (1 - ph)); ctx.stroke()


def fog_fx(ctx, t, tg, y0=1050, y1=1500, a=0.22):
    for k in range(5):
        x = (tg * (18 + k * 7) + k * 260) % (W + 600) - 300
        fill_ellipse(ctx, x, y0 + (y1 - y0) * k / 5, 420, 70, '#dfe6ee', a)


def snow_fx(ctx, t, tg, n=110):
    rnd = random.Random(9)
    for k in range(n):
        sp = rnd.uniform(60, 140); r = rnd.uniform(2, 5)
        x = (rnd.uniform(0, W) + 30 * math.sin(tg * 1.3 + k)) % W
        y = (rnd.uniform(0, H) + tg * sp) % H
        fill_ellipse(ctx, x, y, r, r, '#ffffff', 0.85)


def storm_fx(ctx, t, tg):
    """Outdoor thunderstorm in front of everything: rain + lightning wash."""
    rain_fx(ctx, t, tg, a=0.45)
    f = _flash_amt(tg)
    if f > 0:
        rect(ctx, 0, 0, W, H, '#eef4ff', 0.28 * f)


def indoor_storm_fx(ctx, t, tg):
    """Storm outside an indoor scene: a faint lightning wash through the windows."""
    f = _flash_amt(tg)
    if f > 0:
        rect(ctx, 0, 0, W, H, '#dfe9ff', 0.12 * f)


WEATHER = {'storm': storm_fx, 'indoor_storm': indoor_storm_fx, 'snow': snow_fx,
           'fog': lambda ctx, t, tg: fog_fx(ctx, t, tg), 'rain': lambda ctx, t, tg: rain_fx(ctx, t, tg, a=0.35, n=90),
           'clear_night': lambda ctx, t, tg: None, 'sunny': lambda ctx, t, tg: None, 'clear': lambda ctx, t, tg: None}


def persp_h(y, base=H_FRONT, yref=Y_FRONT):
    """Natural size for feet at y: farther (higher on screen) = smaller."""
    return round(base * (y - HORIZON) / (yref - HORIZON))


def _spread(n, x0, x1):
    if n == 1:
        return [(x0 + x1) / 2]
    return [x0 + (x1 - x0) * i / (n - 1) for i in range(n)]


def stage(front, back=(), far=(), y_back=1565, y_far=1470):
    """cast + layout: front row near the camera, back row stands in the GAPS (faces never hidden),
    optional far row; every size comes from perspective. Entries are names or (name, x)."""
    def row(items, y, xs):
        out = []
        for it, xd in zip(items, xs):
            n, x = (it if isinstance(it, tuple) else (it, xd))
            out.append((n, (round(x), y, persp_h(y))))
        return out
    nf = len(front)
    m = {1: 540, 2: 330, 3: 290, 4: 255}.get(nf, 235)   # visible window ~160..920 (frame covers the sides)
    fx = _spread(nf, m, W - m) if nf > 1 else [540]
    if back:
        if len(back) == nf - 1:
            bx = [(fx[i] + fx[i + 1]) / 2 for i in range(nf - 1)]
        elif len(back) == nf + 1 and nf > 0:
            step = (fx[1] - fx[0]) if nf > 1 else 300
            bx = [fx[0] - step / 2] + [(fx[i] + fx[i + 1]) / 2 for i in range(nf - 1)] + [fx[-1] + step / 2]
            bx = [min(max(x, 210), W - 210) for x in bx]
        else:
            bm = {1: 540, 2: 380, 3: 330}.get(len(back), 290)
            bx = _spread(len(back), bm, W - bm) if len(back) > 1 else [540]
    else:
        bx = []
    rx = _spread(len(far), 380, W - 380) if len(far) > 1 else [540]
    rows = row(front, Y_FRONT, fx) + row(back, y_back, bx) + row(far, y_far, rx)
    return dict(cast=[n for n, _ in rows], lay=[p for _, p in rows])


def make_group(gi, G):
    lines = [LINES[k] for k in G['lines']]
    g0, g1 = lines[0]['start'], lines[-1]['end']
    pos = dict(zip(G['cast'], G['lay'] if isinstance(G['lay'], list) else LAY[G['lay']]))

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
        NOW['tg'] = tg
        WX['w'] = G.get('weather') or SET_WEATHER.get(G['bg']) or 'clear'
        BG[G['bg']](ctx, tg if G['bg'] == 'hall' else t)
        if G.get('props'):
            G['props'](ctx, t, tg)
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
        PROPN.clear()
        _vo = G.get('vo', ())          # voice-only speakers (narrator heard, never drawn)
        for n in G['cast']:
            if n in G.get('custom', ()) or n in _vo:
                continue
            x, y, h = pos[n]
            # the speaker keeps his natural size and spot (no growing / stepping forward while talking)
            y2, h2 = y, h
            act, ex = 'stand', LISTEN.get(li, {}).get(n, G['ex'])
            sx = pos[cur][0] if cur in pos else W / 2
            if n == cur:    # the speaker turns to the person he is talking to (3/4 view so the lip sync still reads)
                tgt = ADDR.get(li)
                tx = pos[tgt][0] if tgt in pos else ({'door_l': 0, 'door_r': W}.get(tgt, x))
                face = 'r' if tx > x + 5 else ('l' if tx < x - 5 else 'front')
            elif cur in _vo:    # narrator talking: the cast faces the viewer
                face = 'front'
            else:           # listeners turn to the speaker
                face = 'r' if sx > x + 5 else ('l' if sx < x - 5 else 'front')
            if G.get('knock') == n:      # banging on the door, fist hits on every thud
                kp = knock_p(tg - LINES[7]['start'])
                if kp is not None:
                    act, face = 'knock', 'l'
                    E.KNOCK['p'] = kp
            _frac = (tg - ln['start']) / max(0.1, ln['end'] - ln['start'])
            _ho = globals().get('HANDOFF', {}).get(li)      # (giver, prop, frac_given): listener hands the speaker a sample
            if _ho and _ho[0] in pos and cur in pos and n in (_ho[0], cur) and _ho[0] != cur:
                _gv, _pr, _fg = _ho
                _dd = pos[cur][0] - pos[_gv][0]
                if n == _gv and _frac < _fg + 0.12:
                    # step in (never closer than ~230px centre to centre, so nobody's face is covered), arm out with the sample
                    _in = smooth(clamp(_frac / max(0.05, _fg * 0.6))) * (1 - smooth(clamp((_frac - _fg) / 0.12)))
                    x += math.copysign(max(0.0, abs(_dd) - 230) * 0.55 * _in, _dd)
                    act, face = ('hold_out' if _frac < _fg else 'stand'), ('r' if _dd > 0 else 'l')
                    if _frac < _fg:
                        PROPN[n] = _pr
                elif n == cur and _frac >= _fg:
                    act, face = 'hold', ('r' if x < W / 2 else 'l')     # shows the sample to the audience
                    PROPN[n] = _pr
            if n == cur and not G.get('no_gesture') and act == 'stand':
                _gk = gesture_at(li, _frac)
                if _gk == 'think':
                    act = 'think'
                elif _gk == 'big':          # gestures never snap the head around (user 2026-12-06: facing changed too fast)
                    act = 'big_v'
                elif _gk == 'present':
                    act = 'present'
                elif _gk == 'shrug':
                    act = 'shrug'
                elif _gk == 'hips':
                    act = 'hips'
                elif _gk in ('point', 'idle_talk', 'clap', 'cheer_one', 'hands_up'):
                    act = _gk
                elif _gk in ('look', 'look_talk'):    # teacher looks at the subject (the cart in the middle) and points / explains
                    act = 'point' if _gk == 'look' else 'idle_talk'
                    face = 'l' if x > W / 2 else 'r'
            _ao = globals().get('ACT_OVR', {}).get(n)       # spec ACT_OVR = {name: (first_line, last_line, act)} e.g. dancing
            if _ao and _ao[0] <= li <= _ao[1]:
                act = _ao[2]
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
                x += 150 * p
                act, face = 'walk', 'r'
            _ch = globals().get('CHOREO')       # spec hook: CHOREO(name, line, frac, x, act, face) -> (x, act, face, prop|None)
            if _ch:
                _r = _ch(n, li, _frac, x, act, face, t)
                if _r:
                    x, act, face, _pp = _r
                    if _pp:
                        PROPN[n] = _pp
            people.append((y2, n, x, h2, act, face, ex))
        for y2, n, x, h2, act, face, ex in sorted(people):
            P, O = wear(n, G)
            if n in G.get('pose', {}):
                pose_draw(ctx, G['pose'][n], P, O, x, y2, h2, face, t, act, ex, ORDER.index(n) * 0.37)
            else:
                draw_person(ctx, P, O, x, y2, h2, face, t, act, ex, phase=ORDER.index(n) * 0.37, prop=PROPN.get(n))
        if PET_LAYER:     # ANDINGTV pets wander in / play with the characters
            PET_LAYER(ctx, t, tg, gi, g0, g1, pos, G)
        if G.get('front'):
            G['front'](ctx, t, tg, li, pos)
        if WX['w'] in WEATHER and (G.get('weather') or G['bg'] in ('street_night', 'highway', 'marina', 'rooftop')):
            WEATHER[WX['w']](ctx, t, tg)
        vb_on = li in VISION and li in SLANG
        if li in OPEN_LOOP and not FREEZE.get('novb'):
            open_loop(ctx, tg, ln['start'] + 0.3, *OPEN_LOOP[li])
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
            vision_bubble(ctx, t, tg, ln_b, pos[cur][0] if (cur in pos and cur not in _vo) else W / 2, *VISION[li])
        sl = SLANG.get(li)
        if sl and ls < 3.8 and not FREEZE.get('novb'):
            ctx.save(); ctx.translate(0, -190 if vb_on else 0)
            slang_card(ctx, tg, ln['start'] + 0.2, *sl)
            ctx.restore()

    def fn(ctx, t, tg):
        # scene change = plain fade through black (no swipes / streaks)
        din = 1 - smooth((tg - g0) / 0.4) if (gi > 0 or HOOK_LN) else 0.0
        dout = smooth((tg - (g1 - 0.32)) / 0.32)
        body(ctx, t, tg)
        a = max(din, dout)
        if a > 0.002:
            rect(ctx, 0, 0, W, H, '#000000', min(1.0, a))
    return fn, g0, g1


# ---------- viral formula: HOOK -> PROMISE -> value -> OPEN LOOP 1 -> value -> OPEN LOOP 2 -> value -> CTA ----------
OPEN_LOOP = {4: ('WHO TOOK THE TAPE?', 1040), 7: ('WHO\'S AT THE DOOR?', 640), 16: ('WHO WAS AT THE BENCHES?', 640)}


def open_loop(ctx, tg, appear, txt, y):
    """A question tag that pops in and stays open (keeps them watching)."""
    ls = tg - appear
    if ls < 0:
        return
    p = ease_out_back(clamp(ls / 0.35))
    wob = 0.03 * math.sin(tg * 6)
    ctx.save(); ctx.translate(540, y); ctx.rotate(-0.04 + wob); ctx.scale(p, p)
    fill_rrect(ctx, -330, -46, 660, 92, 18, '#111111')
    rrect(ctx, -330, -46, 660, 92, 18); ctx.set_line_width(5); col(ctx, GOLD); ctx.stroke()
    fill_rrect(ctx, -322, -38, 92, 76, 12, GOLD)
    text(ctx, '?', -276, 0, 62, '#111')
    text(ctx, txt, 50, 0, 44, '#ffffff')
    ctx.restore()


HOOK = dict(bg='door', people=[('UGOD', 860, 1640, 430, 'l', 'sad'), ('GHOST', 520, 1760, 640, 'front', None)],
            vision=(_vb_shot, 'MINUTES AGO'), vx=520, promise=('ONE MISSING KUNG FU TAPE...', 'AND THE WORST NIGHT IN PARK HILL'),
            rewind='10 MINUTES EARLIER...', title='THE BAD NEWS')
OUTRO = dict(cta='WORD LIFE', cta_sub='for PART 2', banner='TO BE CONTINUED...', title='WORD LIFE')


def s_hook(ctx, t, tg):
    """Cold open: flash-forward to the bad news, then the VHS rewinds to where it all started."""
    H0 = HOOK_LN['end']
    rw = tg >= REWIND_AT
    NOW['tg'] = tg
    WX['w'] = HOOK.get('weather') or SET_WEATHER.get(HOOK['bg']) or 'clear'
    BG[HOOK['bg']](ctx, t)
    if HOOK.get('props'):
        HOOK['props'](ctx, t, tg)
    ex_g = 'shock' if tg < 1.2 else 'worried'
    for k, (n, x, y, h, face, ex) in enumerate(HOOK['people']):
        P, O = wear(n, HOOK)
        draw_person(ctx, P, O, x, y, h, face, t, HOOK.get('act', {}).get(n, 'stand'), ex or ex_g, phase=0.1 + 0.2 * k)
    if HOOK.get('front'):
        HOOK['front'](ctx, t, tg)
    if HOOK.get('weather'):
        WEATHER[HOOK['weather']](ctx, t, tg)
    pulse = 0.5 + 0.5 * math.sin(tg * 8)
    rect(ctx, 0, 0, W, H, '#d62828', 0.10 * pulse)
    if not rw:
        if HOOK.get('vision'):
            vision_bubble(ctx, t, tg, dict(HOOK_LN, start=0.0, end=REWIND_AT), HOOK['vx'], *HOOK['vision'])
    # PROMISE headline under the title
    q = clamp((tg - 0.15) / 0.3)
    if q > 0 and not rw:
        fill_rrect(ctx, 120, 398, 840, 124, 16, '#111111', 0.88 * q)
        text(ctx, HOOK['promise'][0], 540, 434, 40, '#ffffff', a=q)
        text(ctx, HOOK['promise'][1], 540, 484, 36, GOLD, a=q)
    # REC-style flash-forward tag
    if not rw and int(tg * 2) % 2 == 0:
        fill_ellipse(ctx, 215, 1090, 14, 14, '#ff2d2d')
    if not rw:
        text(ctx, 'FLASH-FORWARD', 360, 1090, 30, '#ffffff', outline='#000', ow=5)
    if rw:      # VHS rewind back to the start of the story
        r = clamp((tg - REWIND_AT) / (H0 - REWIND_AT))
        rect(ctx, 0, 0, W, H, '#0b1f3a', 0.35)
        rng = random.Random(int(tg * 40))
        for _ in range(18):
            y = rng.uniform(200, 1800)
            rect(ctx, 0, y, W, rng.uniform(6, 26), '#ffffff', rng.uniform(0.08, 0.3))
        ctx.save(); ctx.translate(460, 900)
        for k in (0, 1):
            poly(ctx, [(-60 + k * 70 - 70, 0), (-60 + k * 70, -50), (-60 + k * 70, 50)], '#ffffff')
        ctx.restore()
        text(ctx, 'REWIND', 660, 900, 72, '#ffffff', outline='#000', ow=7)
        text(ctx, HOOK['rewind'], 540, 1000, 48, GOLD, outline='#000', ow=6, a=clamp(r * 3))
    fo = smooth((tg - (H0 - 0.32)) / 0.32)
    if fo > 0.002:
        rect(ctx, 0, 0, W, H, '#000000', fo)


def s_outro(ctx, t, tg):
    """Freeze-frame on the last moment, sepia, with a 'TO BE CONTINUED...' arrow and 'on gangstashorts'."""
    t0 = SLIDES[-1]['start']
    FREEZE['novb'] = True
    FREEZE['fn'](ctx, t0 - 0.35, t0 - 0.35)
    FREEZE['novb'] = False
    rect(ctx, 0, 0, W, H, '#5c3d1e', 0.42)
    rect(ctx, 0, 0, W, H, '#000000', 0.18)
    ls = tg - t0
    fi = 1 - smooth(ls / 0.4)
    if fi > 0.002:
        rect(ctx, 0, 0, W, H, '#000000', fi)
    p = ease_out_back(clamp(ls / 0.45))
    ctx.save(); ctx.translate(540 + (1 - p) * 900, 790)
    # arrow banner pointing left
    ctx.new_path(); ctx.move_to(-400, 0); ctx.line_to(-320, -78); ctx.line_to(-320, -54); ctx.line_to(400, -54)
    ctx.line_to(400, 54); ctx.line_to(-320, 54); ctx.line_to(-320, 78); ctx.close_path()
    col(ctx, '#f1e3c6'); ctx.fill_preserve(); ctx.set_line_width(8); col(ctx, '#2b1a10'); ctx.stroke()
    text(ctx, OUTRO['banner'], 40, 0, 56, '#2b1a10')
    ctx.restore()
    c = ease_out_back(clamp((ls - 1.0) / 0.4))
    if c > 0:      # CTA: comment keyword for part 2
        ctx.save(); ctx.translate(540, 570); ctx.scale(c, c)
        fill_rrect(ctx, -365, -46, 300, 92, 16, '#111111')
        text(ctx, OUTRO.get('comment', 'COMMENT'), -215, 0, 46 if len(OUTRO.get('comment', 'COMMENT')) < 8 else 38, '#ffffff')
        fill_rrect(ctx, -50, -46, 415, 92, 16, GOLD)
        text(ctx, OUTRO['cta'], 157, 0, 48 if len(OUTRO['cta']) < 11 else 40, '#111111')
        text(ctx, OUTRO['cta_sub'], 0, 92, 36, '#ffffff', outline='#000', ow=5)
        ctx.restore()
    q = clamp((ls - 0.6) / 0.4)
    if q > 0:
        text(ctx, OUTRO.get('on', 'on'), 540, 920, 44, '#ffffff', outline='#000', a=q)
        text(ctx, os.environ.get('BRAND', 'gangstashorts'), 540, 1010, 92, GOLD, outline='#000', ow=8, a=q)


exec(open(os.path.join(os.path.dirname(__file__), 'skit_kit.py')).read())

PET_LAYER = None
if os.environ.get('SKIT_SPEC'):
    exec(open(os.path.join(os.path.dirname(__file__), os.environ['SKIT_SPEC'])).read())

SLIDES = []
if HOOK_LN:
    SLIDES.append(dict(name='00_hook', title=HOOK['title'], start=0.0, end=HOOK_LN['end'], fn=s_hook, trivia=False))
for gi, G in enumerate(GROUPS):
    fn, g0, g1 = make_group(gi, G)
    SLIDES.append(dict(name=f"{gi + 1:02d}_skit_{gi + 1}", title=G['title'], start=g0, end=g1, fn=fn, trivia=False))
FREEZE.update(fn=SLIDES[-1]['fn'])
SLIDES.append(dict(name=f"{len(GROUPS) + 1:02d}_to_be_continued", title=OUTRO['title'], start=SLIDES[-1]['end'], end=SLIDES[-1]['end'] + 4.0, fn=s_outro))

if os.environ.get('DBG'):
    print('L7START', LINES[7]['start'])

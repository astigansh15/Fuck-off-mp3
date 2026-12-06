# Kung Fu Tape PART 2 - "The Benches"  (exec'd inside scenes_wuskit.py; SKIT_DIR=wu-skit2)
from scenes_wu import RZA, O_RZA
from scenes_nwa import bench as _bench

RZA_ = RZA
CAST['RZA'] = (RZA, O_RZA)
ORDER.append('RZA')
TAPE_XY = (650, 1560)


def benches(ctx, t):
    """Park Hill benches after the shooting: night, police tape, a dark stain on the pavement."""
    park_hill(ctx, t)
    rect(ctx, 0, 1300, W, H - 1300, '#3a3f45')
    for k in range(9):
        line(ctx, 0, 1300 + k * 70, W, 1300 + k * 70, 3, '#000', 0.25)
    for k in range(10):
        line(ctx, k * 130, 1300, k * 130 - 160, H, 3, '#000', 0.2)
    _bench(ctx, 330, 1250, 380)
    _bench(ctx, 790, 1250, 380)
    # stain where it happened (no gore: a dried dark patch)
    fill_ellipse(ctx, 520, 1395, 95, 22, BLOOD2, 0.85); fill_ellipse(ctx, 560, 1392, 50, 12, BLOOD, 0.8)
    # police tape across the benches
    ctx.save(); ctx.translate(0, 1215); ctx.rotate(-0.025)
    rect(ctx, 0, -14, W, 28, '#ffd60a')
    for k in range(7):
        text(ctx, 'POLICE LINE', 90 + k * 160, 0, 15, '#111')
    ctx.restore()
    police_lights(ctx, t, a=0.12)


def _vb_dee_walk(ctx, t):   # last night: Dee walking to building 4 with the tape in his hand
    _night(ctx, t)
    fill_rrect(ctx, 620, 700, 200, 230, 4, '#495057'); text(ctx, 'BLDG 4', 720, 684, 26, '#ffd166')
    fill_rrect(ctx, 680, 820, 80, 110, 3, '#9c2a2a')
    x = 260 + (t * 60) % 260
    draw_person(ctx, DEE, O_DEE, x, 960, 300, 'r', t, 'walk', 'happy', phase=0.2)
    vhs(ctx, x + 62, 850, 0.32, 'KUNG FU', c='#d62828')
    ctx.arc(x + 62, 850, 46, 0, 2 * PI); ctx.set_line_width(5); col(ctx, RED); ctx.stroke()


def _vb_surgery(ctx, t):    # Richmond hospital: Dee in surgery, bandaged, monitor beeping
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#caf0f8'), (1, '#90e0ef')])
    fill_ellipse(ctx, 540, 600, 160, 30, '#ffffff', 0.9)
    fill_rrect(ctx, 300, 860, 480, 40, 10, '#e9ecef')
    _laid(ctx, DEE, O_DEE, 640, 860, 240, t, ex='pain')
    fill_rrect(ctx, 210, 870, 70, 26, 10, '#ffffff')        # head bandage area
    fill_rrect(ctx, 760, 640, 130, 100, 8, '#111')
    ctx.move_to(770, 690)
    for i in range(28):
        ctx.line_to(770 + i * 4, 690 + (-30 if (i + int(t * 10)) % 12 == 4 else 0))
    ctx.set_line_width(3); col(ctx, '#06d6a0'); ctx.stroke()
    draw_person(ctx, EMT, O_EMT, 360, 975, 260, 'r', t, 'stand', 'serious', phase=0.3)


def _vb_bridge(ctx, t):     # "them cats from across the bridge": shadowy crew under the bridge lights
    _night(ctx, t)
    ctx.move_to(VBX0, 760); ctx.curve_to(400, 640, 680, 640, VBX1, 760)
    ctx.set_line_width(10); col(ctx, '#adb5bd'); ctx.stroke()
    rect(ctx, VBX0, 760, VBX1 - VBX0, 16, '#6c757d')
    for k in range(8):
        line(ctx, VBX0 + 40 + k * 90, 760, VBX0 + 40 + k * 90, 700 + abs(4 - k) * 12, 3, '#adb5bd')
    for k, x in enumerate((420, 520, 620)):
        draw_person(ctx, P3 if k != 1 else P1, O_P3 if k != 1 else O_P1, x, 975, 230, 'front', t, 'stand', 'angry', phase=k)
    rect(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, '#000', 0.35)
    text(ctx, '?', 520, 800, 90, '#ffffff', a=0.85)


def _vb_cell(ctx, t):       # "not in a cell": Rae behind bars
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#495057'), (1, '#212529')])
    draw_person(ctx, RAE, O_RAE, 540, 975, 330, 'front', t, 'slump', 'sad', phase=0.1)
    for k in range(9):
        rect(ctx, VBX0 + 40 + k * 82, VBY0, 14, VBY1 - VBY0, '#adb5bd')
    rect(ctx, VBX0, 640, VBX1 - VBX0, 14, '#adb5bd')
    text(ctx, 'RIKERS ISLAND', 540, 950, 26, '#ffd166')


def tape_props(ctx, t, tg):
    """The kung fu tape lying under the bench; it glows once U-God spots it."""
    l4 = LINES[4]['start']
    x, y = TAPE_XY
    if tg < LINES[5]['start'] + 0.6:
        ctx.save(); ctx.translate(x, y); ctx.rotate(0.5)
        vhs(ctx, 0, 0, 0.3, 'KUNG FU')
        ctx.restore()
        if tg > l4:
            a = 0.5 + 0.5 * math.sin(tg * 9)
            ctx.arc(x, y, 60, 0, 2 * PI); ctx.set_line_width(6); col(ctx, GOLD, 0.5 + 0.5 * a); ctx.stroke()


def rae_holds_tape(ctx, t, tg, li, pos):
    if tg >= LINES[5]['start'] + 0.6 and 'RAE' in pos and li <= 6:
        x, y, h = pos['RAE']
        vhs(ctx, x + 70, y - h * 0.62, 0.34, 'KUNG FU')


def hook_tape(ctx, t, tg):
    vhs(ctx, 655, 1260, 0.5, 'KUNG FU')


BG['benches'] = benches
LAY['five'] = [(150, 1640, 370), (340, 1655, 380), (540, 1675, 400), (740, 1655, 380), (930, 1640, 370)]
VISION = {2: (_vb_benches, '20 MINUTES AGO'), 5: (_vb_dee_walk, 'LAST NIGHT'), 8: (_vb_surgery, 'RICHMOND HOSPITAL'),
          10: (_vb_bridge, 'ACROSS THE BRIDGE'), 11: (_vb_cell, 'NOT IN A CELL')}
VSPAN = {}
SLANG = {2: ('FIVE-O', '= the police'), 7: ('PEACE, GODS', '= the Wu / Five Percent greeting'),
         10: ('CATS', '= dudes'), 13: ('THE ABBOT', "= RZA's nickname")}
LABELS = {0: ('PARK HILL BENCHES', 'MINUTES LATER'), 4: ('UNDER THE BENCH', None)}
OPEN_LOOP = {3: ('IS DEE ALIVE?', 640), 10: ('WILL RAE GO AFTER THEM?', 1040)}
LISTEN = {0: {'RAE': 'sad', 'METH': 'sad', 'UGOD': 'sad'}, 1: {'RAE': 'worried', 'GHOST': 'sad', 'UGOD': 'serious'},
          2: {'RAE': 'shock', 'METH': 'worried', 'GHOST': 'sad'}, 3: {'METH': 'worried', 'GHOST': 'worried', 'UGOD': 'worried'},
          4: {'RAE': 'shock', 'METH': 'shock', 'GHOST': 'shock'}, 5: {'METH': 'sad', 'GHOST': 'sad', 'UGOD': 'sad'},
          6: {'RAE': 'sad', 'METH': 'sad', 'UGOD': 'sad'},
          7: {'RAE': 'shock', 'METH': 'worried', 'GHOST': 'worried', 'UGOD': 'worried'},
          8: {'RAE': 'worried', 'METH': 'shock', 'GHOST': 'happy', 'UGOD': 'shock'},
          9: {'RAE': 'smirk', 'METH': 'happy', 'GHOST': 'happy', 'RZA': 'smirk'},
          10: {'METH': 'worried', 'GHOST': 'angry', 'UGOD': 'angry', 'RZA': 'serious'},
          11: {'RAE': 'angry', 'METH': 'serious', 'GHOST': 'worried', 'UGOD': 'serious'},
          12: {'METH': 'happy', 'GHOST': 'happy', 'UGOD': 'smirk', 'RZA': 'smirk'},
          13: {'RAE': 'serious', 'GHOST': 'serious', 'UGOD': 'serious', 'RZA': 'happy'}}
ADDR = {0: 'RAE', 1: 'UGOD', 2: 'RAE', 3: 'UGOD', 4: 'RAE', 5: 'GHOST', 6: 'RAE', 7: 'RAE', 8: 'RAE', 9: 'RZA',
        10: 'RZA', 11: 'RAE', 12: 'RZA', 13: 'RAE'}
GROUPS = [
    dict(lines=[0, 1, 2, 3, 4, 5, 6], cast=['GHOST', 'RAE', 'METH', 'UGOD'], lay='quad', bg='benches', hand=(), ex='sad',
         props=tape_props, front=rae_holds_tape, title='THE BENCHES'),
    dict(lines=[7, 8, 9, 10, 11, 12, 13], cast=['GHOST', 'RAE', 'RZA', 'METH', 'UGOD'], lay='five', bg='benches', hand=(),
         ex='serious', rush=True, title='THE ABBOT'),
]
HOOK = dict(bg='benches', people=[('METH', 230, 1640, 420, 'r', 'sad'), ('RAE', 540, 1760, 640, 'front', None)],
            vision=(_vb_dee_walk, 'LAST NIGHT'), vx=540, front=hook_tape,
            promise=('THE TAPE IS BACK...', "BUT WHERE IS LIL' DEE?"), rewind='5 MINUTES EARLIER...', title='THE TAPE')
OUTRO = dict(cta='WORD LIFE', cta_sub='for PART 3', banner='TO BE CONTINUED...', title='PART 3 NEXT')

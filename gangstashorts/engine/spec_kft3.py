# Kung Fu Tape PART 3 - "Richmond Hospital"  (exec'd inside scenes_wuskit.py; SKIT_DIR=wu-skit3)
NURSE = Person('#8d5524', 'bun', '#0d0907', female=True, heritage='black', build=1.05)
O_NURSE = outfit(shirt='#90e0ef', pants='#90e0ef', shoes='#ffffff', tag='NURSE', sleeves='short')
CAST['NURSE'] = (NURSE, O_NURSE)
O_DEE_H = outfit(shirt='#e0fbfc', pants='#1f2a44', shoes='#f1faee')   # hospital gown, no cap
CAST['DEE'] = (DEE, O_DEE_H)
ORDER += ['NURSE', 'DEE']
DEE_XY = (285, 1580, 540)


def _tiles(ctx, y0, c='#000', a=0.18):
    for k in range(9):
        line(ctx, 0, y0 + k * 70, W, y0 + k * 70, 3, c, a)
    for k in range(10):
        line(ctx, k * 130, y0, k * 130 - 160, H, 3, c, a)


def waiting(ctx, t):
    """Hospital waiting room at 3 AM: pale green walls, plastic chairs, clock, vending machine, sign."""
    vgrad(ctx, 0, 0, W, H, [(0, '#d8f3dc'), (1, '#b7e4c7')])
    for k in range(14):
        rect(ctx, 0, 300 + k * 60, W, 3, '#2d6a4f', 0.18)
    rect(ctx, 0, 1080, W, 40, '#95d5b2')
    rect(ctx, 0, 1300, W, H - 1300, '#e9ecef'); _tiles(ctx, 1300)
    fill_rrect(ctx, 300, 330, 480, 80, 8, '#1d3557'); text(ctx, 'RICHMOND HOSPITAL', 540, 370, 36, '#ffffff')
    fill_ellipse(ctx, 780, 600, 56, 56, '#ffffff'); ctx.arc(780, 600, 56, 0, 2 * PI); ctx.set_line_width(6); col(ctx, '#222'); ctx.stroke()
    line(ctx, 780, 600, 780, 560, 5, '#222'); line(ctx, 780, 600, 814, 600, 4, '#222')     # 3:00
    text(ctx, '3:00 AM', 780, 680, 24, '#1d3557')
    for k in range(5):                                                                    # plastic chairs
        x = 230 + k * 120
        fill_rrect(ctx, x, 1150, 96, 90, 14, '#f4a261'); fill_rrect(ctx, x, 1235, 96, 22, 6, '#e76f51')
        rect(ctx, x + 10, 1257, 8, 50, '#555'); rect(ctx, x + 78, 1257, 8, 50, '#555')
    fill_rrect(ctx, 800, 820, 130, 300, 8, '#d62828')                                     # vending machine
    fill_rrect(ctx, 835, 840, 90, 180, 6, '#212529')
    for r in range(4):
        for c in range(3):
            fill_rrect(ctx, 842 + c * 28, 850 + r * 42, 20, 32, 3, ['#ffbe0b', '#3a86ff', '#06d6a0'][(r + c) % 3])
    fill_rrect(ctx, 175, 760, 120, 300, 6, '#adb5bd'); fill_ellipse(ctx, 275, 900, 8, 8, '#555')   # door
    text(ctx, 'ER', 235, 740, 28, RED)


def room(ctx, t):
    """Room 214: hospital bed, heart monitor on the wall, TV + VCR up in the corner."""
    vgrad(ctx, 0, 0, W, H, [(0, '#caf0f8'), (1, '#ade8f4')])
    for k in range(12):
        rect(ctx, k * 92, 250, 4, 1050, '#0077b6', 0.18)
    rect(ctx, 0, 1300, W, H - 1300, '#e9ecef'); _tiles(ctx, 1300)
    fill_rrect(ctx, 560, 420, 220, 300, 6, '#ffffff'); vgrad(ctx, 575, 435, 190, 270, [(0, '#0b132b'), (1, '#1c2541')])
    line(ctx, 670, 435, 670, 705, 6, '#ffffff'); line(ctx, 575, 570, 765, 570, 6, '#ffffff')
    fill_rrect(ctx, 200, 560, 150, 60, 6, '#ffffff'); text(ctx, 'NO SMOKING', 275, 590, 18, RED)


def _monitor(ctx, t, tg, flat):
    fill_rrect(ctx, 250, 820, 170, 120, 10, '#111')
    ctx.move_to(262, 880)
    for i in range(36):
        y = 880 if flat else 880 + (-38 if (i + int(t * 12)) % 14 == 5 else 0)
        ctx.line_to(262 + i * 4.2, y)
    ctx.set_line_width(4); col(ctx, RED if flat else '#06d6a0'); ctx.stroke()
    text(ctx, '- -' if flat else str(72 + int(t * 3) % 6), 380, 838, 18, RED if flat else '#06d6a0')
    # the cord: monitor -> down to the floor (Ghost ends up sitting on it)
    ctx.move_to(335, 940); ctx.curve_to(360, 1250, 560, 1400, 620, 1665); ctx.set_line_width(5); col(ctx, '#222'); ctx.stroke()


def _bed(ctx, t, tg, dee_ex='sad', talk_to=None, flat=False, tape_tv=False):
    fill_rrect(ctx, 150, 1150, 40, 360, 8, '#adb5bd')                       # headboard
    fill_rrect(ctx, 170, 1150, 200, 100, 30, '#ffffff')                       # pillow
    P, O = CAST['DEE']
    x, y, h = DEE_XY
    draw_person(ctx, P, O, x, y, h, talk_to or 'r', t, 'slump' if flat else 'stand', dee_ex, phase=0.5)
    # head bandage (clean white wrap, no wound shown)
    fill_rrect(ctx, x - 62, y - h * 0.95, 124, 34, 14, '#ffffff'); fill_rrect(ctx, x - 62, y - h * 0.95, 124, 34, 14, '#000', 0.0)
    fill_rrect(ctx, 150, 1390, 270, 170, 18, '#e9ecef')                      # blanket over the legs
    fill_rrect(ctx, 150, 1390, 270, 40, 14, '#90e0ef')
    rect(ctx, 170, 1560, 12, 100, '#6c757d'); rect(ctx, 400, 1560, 12, 100, '#6c757d')
    _monitor(ctx, t, tg, flat)
    # TV + VCR up in the corner
    tv(ctx, 820, 840, 190, 140, t, mini_fight if tape_tv else None)
    fill_rrect(ctx, 735, 935, 170, 34, 4, '#222'); text(ctx, 'VCR', 820, 952, 16, '#06d6a0')


def room_props(ctx, t, tg):
    li = max([k for k, L in enumerate(LINES) if L['start'] <= tg] or [5])
    spk = LINES[li]['who']
    ex = DEE_EX.get(li, 'happy') if spk != 'DEE' else 'smirk'
    _bed(ctx, t, tg, dee_ex=ex, flat=(li == 7), tape_tv=(tg > LINES[10]['start'] + 1.0))


def hook_props(ctx, t, tg):
    _bed(ctx, t, tg, dee_ex='sad', flat=True)


def rae_tape(ctx, t, tg, li, pos):
    if 5 <= li <= 10 and 'RAE' in pos:
        x, y, h = pos['RAE']
        vhs(ctx, x - 70, y - h * 0.6, 0.32, 'KUNG FU')


def _vb_dee_walk(ctx, t):   # last night: Dee walking to building 4 with the tape
    _night(ctx, t)
    fill_rrect(ctx, 620, 700, 200, 230, 4, '#495057'); text(ctx, 'BLDG 4', 720, 684, 26, '#ffd166')
    fill_rrect(ctx, 680, 820, 80, 110, 3, '#9c2a2a')
    x = 260 + (t * 60) % 260
    draw_person(ctx, DEE, O_DEE, x, 960, 300, 'r', t, 'walk', 'happy', phase=0.2)
    vhs(ctx, x + 62, 850, 0.32, 'KUNG FU', c='#d62828')


BG['waiting'] = waiting
BG['room'] = room
LAY['five_w'] = [(170, 1640, 370), (350, 1655, 380), (540, 1670, 390), (730, 1655, 380), (930, 1640, 380)]
LAY['room'] = [DEE_XY, (480, 1650, 390), (620, 1665, 395), (765, 1650, 390), (905, 1640, 385)]
DEE_EX = {5: 'sad', 6: 'sad', 7: 'smirk', 8: 'smirk', 9: 'happy', 11: 'happy', 12: 'smirk', 13: 'happy', 14: 'cheer', 15: 'cheer'}
VISION = {5: (_vb_dee_walk, 'LAST NIGHT'), 14: (_vb_cash, 'FOUR MORE')}
VSPAN = {}
SLANG = {1: ('WORD IS BOND', "= I swear it's true"), 9: ('WORD TO MOTHER', '= I swear on my mother'),
         12: ('HOLD UP', '= wait a second'), 15: ('WORD LIFE', '= on my life')}
LABELS = {0: ('THREE HOURS LATER', 'STILL NO NEWS')}
OPEN_LOOP = {4: ('WHAT WILL DEE SAY?', 640), 7: ('IS DEE OKAY?!', 640)}
LISTEN = {0: {'RAE': 'worried', 'GHOST': 'sad', 'UGOD': 'worried', 'NURSE': 'serious'},
          1: {'METH': 'sad', 'GHOST': 'worried', 'UGOD': 'serious', 'NURSE': 'serious'},
          2: {'RAE': 'shock', 'METH': 'happy', 'GHOST': 'happy', 'UGOD': 'happy'},
          3: {'RAE': 'smirk', 'METH': 'smirk', 'UGOD': 'smirk', 'NURSE': 'serious'},
          4: {'RAE': 'happy', 'METH': 'happy', 'GHOST': 'cheer', 'UGOD': 'happy'},
          5: {'RAE': 'sad', 'GHOST': 'sad', 'METH': 'sad', 'UGOD': 'sad'},
          6: {'GHOST': 'sad', 'METH': 'sad', 'UGOD': 'sad'},
          7: {'RAE': 'shock', 'METH': 'shock', 'UGOD': 'shock'},
          8: {'RAE': 'happy', 'GHOST': 'worried', 'METH': 'cheer', 'UGOD': 'cheer'},
          9: {'RAE': 'cheer', 'GHOST': 'smirk', 'METH': 'cheer'},
          10: {'RAE': 'happy', 'GHOST': 'happy', 'METH': 'happy', 'UGOD': 'happy'},
          11: {'RAE': 'cheer', 'METH': 'cheer', 'UGOD': 'cheer'},
          12: {'RAE': 'worried', 'GHOST': 'smirk', 'UGOD': 'smirk'},
          13: {'METH': 'smirk', 'GHOST': 'smirk', 'UGOD': 'smirk'},
          14: {'RAE': 'shock', 'GHOST': 'cheer', 'UGOD': 'cheer'},
          15: {'METH': 'cheer', 'GHOST': 'cheer', 'UGOD': 'cheer'}}
ADDR = {0: 'RAE', 1: 'METH', 2: 'RAE', 3: 'NURSE', 4: 'GHOST', 5: 'RAE', 6: 'DEE', 7: 'RAE', 8: 'GHOST', 9: 'GHOST',
        10: 'RAE', 11: 'DEE', 12: 'RAE', 13: 'METH', 14: 'RAE', 15: 'METH'}
GROUPS = [
    dict(lines=[0, 1, 2, 3, 4], cast=['METH', 'RAE', 'GHOST', 'UGOD', 'NURSE'], lay='five_w', bg='waiting', hand=(), ex='worried',
         title='THE WAITING ROOM'),
    dict(lines=list(range(5, 16)), cast=['DEE', 'RAE', 'GHOST', 'METH', 'UGOD'], lay='room', bg='room', hand=(), ex='happy',
         custom=('DEE',), props=room_props, front=rae_tape, title='ROOM 214'),
]
HOOK = dict(bg='room', props=hook_props, people=[('GHOST', 680, 1760, 600, 'l', None)], vision=None, vx=680,
            promise=('ONE TAPE. ONE NIGHT.', 'THIS IS HOW IT ENDS'), rewind='1 HOUR EARLIER...', title='FLATLINE?')
OUTRO = dict(cta='WORD LIFE', cta_sub='if you watched all 3', banner='THE END', title='THE END')

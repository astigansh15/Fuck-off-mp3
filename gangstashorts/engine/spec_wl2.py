# ANG WHITE LADY NG BALETE DRIVE - PART 2 "Ang Price Tag"  (ANDINGTV)
PET_SEED = 2
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_wl_common.py')).read())
LABELS = {0: ('ANG PRICE TAG', 'WHITE LADY NG BALETE DRIVE')}
SLANG = {1: ('NAIMBAG A BIGAT', '= magandang umaga', 'ILOKANO'), 2: ('WALAY MULTO', '= walang multo', 'CEBUANO'),
         6: ('CHAROT', '= joke lang!', 'GAY LINGO'), 10: ('SAKYANAN', '= sasakyan', 'CEBUANO')}


def _vb_tag(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#fff3b0'), (1, '#ffd166')])
    cloth_tag(ctx, 420, (VBY0 + VBY1) / 2, 1.6, t)


def _vb_car(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#0b132b'), (1, '#1c2541')])
    red_car(ctx, 600, VBY1 - 40, 1.25, t, fog=True)


VISION = {5: (_vb_tag, 'ANG EBIDENSYA'), 9: (_vb_car, 'ANG NAKITA NI MANG TONYO')}
VSPAN = {}
OPEN_LOOP = {9: ('KANINONG PULANG KOTSE?!', 640), 12: ('MAHUHULI BA NILA?!', 860)}


def _p_none(ctx, t, tg):
    pass


def _p_marks(ctx, t, tg):
    if tg > LINES[4]['start'] + 1.0:
        wheel_marks(ctx, 540, 1215, 520, 0.95)
        fill_ellipse(ctx, 540, 1215, 300, 50, '#ffd60a', 0.12 + 0.08 * math.sin(tg * 5))


def _p_marks_always(ctx, t, tg):
    wheel_marks(ctx, 540, 1215, 520, 0.95)


GROUPS = [
    dict(lines=[0, 1, 2], **stage(['BBM', 'COCO', 'SARA'], ['KIM', 'MIKEE']), bg='sala', hand=(), ex='serious', props=_p_none,
         title='ANG IMBESTIGASYON'),
    dict(lines=[3, 4], **stage(['JEO', 'COCO', 'MIKEE'], ['VICE', 'KIM']), bg='sala', sfx=[(4, 1.0, 'drumroll')], hand=('point',), ex='serious',
         props=_p_marks, title='LUMULUTANG O GUMUGULONG?'),
    dict(lines=[5, 6], **stage(['MIKEE', 'VICE', 'COCO'], ['KIM', 'JEO']), bg='sala', sfx=[(5, 0.0, 'gasp')], hand=(), ex='shock',
         props=_p_marks_always, title='ANG PRICE TAG'),
    dict(lines=[7, 8, 9], **stage(['TONYO', 'COCO', 'SARA'], ['ANDING', 'SHI']), bg='sala', hand=(), ex='worried', props=_p_marks_always,
         title='ANG SAKSI'),
    dict(lines=[10, 11, 12], **stage(['SARA', 'KIM', 'COCO'], ['VICE', 'ANDING', 'SHI', 'MIKEE']), bg='sala',
         sfx=[(11, 0.0, 'impact'), (11, 0.2, 'gasp')], hand=('point',), ex='shock', props=_p_marks_always, title='ANG SUSPEK'),
]
LISTEN, ADDR = auto_social(GROUPS, {0: 'serious', 1: 'serious', 2: 'serious', 5: 'shock', 6: 'happy', 7: 'worried', 9: 'worried',
                                    10: 'serious', 11: 'shock', 12: 'serious'})
HOOK = dict(bg='sala', people=[('SARA', 250, 1670, H_FRONT, 'r', 'serious'), ('KIM', 540, 1670, H_FRONT, 'front', 'shock'),
                               ('COCO', 830, 1670, H_FRONT, 'l', 'serious'), ('VICE', 400, 1565, persp_h(1565), 'r', 'shock'),
                               ('ANDING', 680, 1565, persp_h(1565), 'l', 'shock')],
            props=_p_marks_always, vision=None, vx=540,
            promise=('SINO ANG TOTOONG MULTO?', 'HULAAN MO SA COMMENT!'), rewind='KANINANG UMAGA...', title='SIYA ANG MULTO?!')
OUTRO = dict(cta='HULIHIN', cta_sub='para sa PART 3', banner='ITUTULOY...', title='PART 3 NEXT', comment='COMMENT', on='sa')

# ANG WHITE LADY NG BALETE DRIVE - PART 3 "Huli Ka, White Lady!"  (ANDINGTV)
PET_SEED = 3
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_wl_common.py')).read())
LABELS = {0: ('HULI KA, WHITE LADY!', 'WHITE LADY NG BALETE DRIVE')}
SLANG = {1: ('CHAROT', '= joke lang!', 'GAY LINGO'), 2: ('AGULIMEK', '= tumahimik', 'ILOKANO'), 6: ('CHAKA', '= pangit', 'GAY LINGO'),
         9: ('DAKPA', '= hulihin', 'CEBUANO'), 10: ('SALAMAT KAAYO', '= maraming salamat', 'CEBUANO'),
         11: ('MOKUPOT', '= kakapit', 'CEBUANO'), 12: ('GA', '= ha / ba', 'BATANGAS')}


def _vb_recap(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#fff3b0'), (1, '#ffd166')])
    cy = (VBY0 + VBY1) / 2
    cloth_tag(ctx, 200, cy - 30, 0.75, t)
    wheel_marks(ctx, 560, cy + 20, 200, 1.0)
    red_car(ctx, 880, cy + 70, 0.55, t, fog=True)
    for x, s in ((260, '1. PRICE TAG'), (560, '2. GULONG'), (860, '3. FOG MACHINE')):
        text(ctx, s, x, VBY1 - 30, 26, '#111111')


VISION = {8: (_vb_recap, 'ANG 3 EBIDENSYA')}
VSPAN = {}
OPEN_LOOP = {4: ('SINO ANG WHITE LADY?!', 640)}


def _p_dark(ctx, t, tg):
    fog_band(ctx, t, 1150, 1700, 0.14, 10)


def _p_ghost_glow(ctx, t, tg):
    for r, a in ((190, 0.08), (130, 0.12)):
        fill_ellipse(ctx, 300, 1450, r, r * 1.7, '#dff6ff', a)
    for j in range(5):    # fog machine puffs drifting in from the right
        ph = (t * 0.35 + j / 5) % 1
        fill_ellipse(ctx, 1080 - 500 * ph, 1600 - 40 * ph, 90 + 120 * ph, 30 + 30 * ph, '#f1f3f5', 0.35 * (1 - ph))
    fog_band(ctx, t, 1150, 1700, 0.16, 10)


def _p_caught(ctx, t, tg):
    police_lights(ctx, t, a=0.12)
    fog_band(ctx, t, 1250, 1700, 0.1, 8)


def _wig_dolly(ctx, t, tg, li, pos):
    # the dropped wig and the wheeled dolly - the hoax exposed
    rect(ctx, 650, 1740, 130, 12, '#495057')
    for dx in (668, 762):
        fill_ellipse(ctx, dx, 1760, 13, 13, '#212529')
    fill_ellipse(ctx, 380, 1745, 70, 22, '#050505')
    for k in range(7):
        line(ctx, 330 + k * 16, 1745, 320 + k * 18, 1785, 6, '#050505')


def _p_end(ctx, t, tg):
    police_lights(ctx, t, a=0.08)


GROUPS = [
    dict(lines=[0, 1, 2], **stage(['BBM', 'COCO', 'VICE'], ['SARA', 'JEO']), bg='balete', weather='fog', hand=(), ex='serious',
         props=_p_dark, title='ANG BITAG'),
    dict(lines=[3, 4], **stage([('WHITELADY', 300), ('VICE', 640), ('JEO', 880)], [('COCO', 780), ('BBM', 960)]), bg='balete', weather='fog',
         sfx=[(3, 0.0, 'gasp')], hand=('point',), ex='shock', props=_p_ghost_glow, title='DUMATING SIYA!'),
    dict(lines=[5], **stage(['COCO', 'WHITELADY', 'JEO'], ['VICE', 'BBM']), bg='balete', sfx=[(5, 0.0, 'impact')], hand=('point',),
         ex='serious', props=_p_dark, title='HULI KA!'),
    dict(lines=[6, 7], **stage(['VICE', 'ESTRELLA', 'COCO'], ['SARA', 'BBM', 'JEO', 'KIM']), bg='balete',
         sfx=[(6, -0.6, 'drumroll'), (6, 0.1, 'gasp')], hand=('point',), ex='shock', props=_p_caught, front=_wig_dolly,
         title='SI MADAM ESTRELLA?!'),
    dict(lines=[8, 9, 10], **stage(['SARA', 'COCO', 'KIM'], ['ESTRELLA', 'BBM']), bg='balete', sfx=[(9, 0.5, 'siren')], hand=(),
         ex='happy', props=_p_caught, title='CASE CLOSED'),
    dict(lines=[11, 12], **stage(['SHI', 'ANDING'], ['KIM', 'COCO', 'VICE']), bg='balete', sfx=[(12, 2.5, 'cheer')], hand=(), ex='happy',
         props=_p_end, front=flash_end, title='WAKAS'),
]
LISTEN, ADDR = auto_social(GROUPS, {0: 'serious', 1: 'worried', 2: 'worried', 3: 'serious', 4: 'shock', 5: 'serious', 6: 'shock',
                                    7: 'sad', 8: 'smirk', 9: 'serious', 10: 'happy', 11: 'happy', 12: 'happy'})
for _i in (6, 7, 8, 9, 10):
    if 'ESTRELLA' in LISTEN.get(_i, {}):
        LISTEN[_i]['ESTRELLA'] = 'sad'
HOOK = dict(bg='balete', people=[('VICE', 290, 1670, H_FRONT, 'r', 'shock'), ('ESTRELLA', 540, 1670, H_FRONT, 'front', 'sad'),
                                 ('COCO', 790, 1670, H_FRONT, 'l', 'serious')],
            props=_p_caught, front=lambda ctx, t, tg: _wig_dolly(ctx, t, tg, 0, None), vision=None, vx=540,
            promise=('ANG MUKHA NG WHITE LADY', 'WALANG NAKAHULA NITO'), rewind='5 MINUTO BAGO NITO...', title='SIYA PALA?!')
OUTRO = dict(cta='CASE CLOSED', cta_sub='kung napanood mo lahat ng 3', banner='WAKAS', title='WAKAS', comment='COMMENT', on='sa')

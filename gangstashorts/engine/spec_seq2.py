# MURDER MYSTERY 2 - PART 2 "Imbestigasyon sa Malacanang"  (ANDINGTV)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_seq_common.py')).read())
LABELS = {0: ('IMBESTIGASYON SA MALACAÑANG', 'MURDER MYSTERY 2')}
SLANG = {2: ('TEGI', '= patay', 'GAY LINGO'), 0: ('UMAY KAYO DITOY', '= halika kayo dito', 'ILOKANO'), 3: ('PUD', '= rin', 'CEBUANO'), 4: ('MURAG KANDILA', '= parang kandila', 'CEBUANO'),
         6: ('BAHAY NI KUYA', '= ang PBB house', 'PINOY'), 9: ('NAGKIDLAP', '= kumikinang', 'CEBUANO'), 11: ('WEN', '= oo', 'ILOKANO')}


def _vb_van(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#0b132b'), (1, '#1c2541')])
    van(ctx, 650, 930, 1.3)
    draw_person(ctx, PLATINUM_P, PLATINUM_O, 400, 950, 330, 'r', t, 'stand', 'smirk')
    rect(ctx, 420, 760, 110, 80, '#9c6644'); text(ctx, '?', 475, 800, 44, '#ffd166')
    for k in range(6):
        s = 0.5 + 0.5 * math.sin(t * 6 + k)
        star(ctx, 370 + k * 12, 945, 6 * s + 2, 2, 4, 0.0, '#ffffff')


VISION = {8: (_vb_van, 'NAKITA NI ANDREW')}
VSPAN = {}
OPEN_LOOP = {10: ('KILALA MO BA SIYA?!', 640), 12: ('SINO ANG BANGKAY?!', 1040)}
STEPS = [(300 + k * 60, 1760 - k * 55) for k in range(10)]


def _p_heli(ctx, t, tg):
    glitter_steps(ctx, t, STEPS)


GROUPS = [
    dict(lines=[0, 1, 2, 3], **stage(['BBM', 'COCO', 'VICE'], ['KIM', 'MIKEE']), bg='palace', hand=(), ex='serious', title='SA MALACAÑANG'),
    dict(lines=[4, 5], **stage([('SARA', 250), ('PACMAN', 840)], [('COCO', 400), ('BBM', 680)]), bg='palace', hand=('point',), ex='worried',
         front=_body, title='ANG BANGKAY'),
    dict(lines=[6, 7, 8, 9, 10], **stage(['JEO', 'COCO', 'ANDING'], ['MIKEE', 'SHI']), bg='palace', hand=('point',),
         ex='serious', props=_p_heli, title='ANG SAKSI'),
    dict(lines=[11, 12], **stage(['BBM', 'COCO', 'SARA']), bg='palace', hand=(), ex='serious', sfx=[(12, 0.2, 'impact')],
         title='MAGKAKAMPI... NGAYONG GABI'),
]
LISTEN, ADDR = auto_social(GROUPS, {2: 'smirk', 3: 'worried', 4: 'worried', 5: 'shock', 6: 'smirk', 8: 'shock', 9: 'shock', 10: 'shock',
                                    11: 'smirk', 12: 'shock'})
HOOK = dict(bg='palace', people=[('BBM', 290, 1670, H_FRONT, 'r', 'shock'), ('COCO', 540, 1670, H_FRONT, 'front', 'serious'),
                                 ('SARA', 790, 1670, H_FRONT, 'l', 'shock')],
            props=lambda ctx, t, tg: glitter_steps(ctx, t, STEPS), vision=None, vx=540,
            promise=('HINDI SIYA ANG PATAY?!', 'SINO ANG NASA BUHANGIN?'), rewind='5 MINUTO BAGO NITO...', title='SINO ANG BANGKAY?!')
OUTRO = dict(cta='TAGAYTAY', cta_sub='para sa PART 3', banner='ITUTULOY...', title='PART 3 NEXT', comment='COMMENT', on='sa')

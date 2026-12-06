# MURDER MYSTERY 2 - PART 1 "Media Noche sa MOA"  (ANDINGTV)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_seq_common.py')).read())
LABELS = {0: ('MURDER MYSTERY 2', 'MEDIA NOCHE SA MOA')}
SLANG = {0: ('IKA NGA', '= sabi nga', 'BULACAN'), 3: ('NAIMBAG A RABII', '= magandang gabi', 'ILOKANO'), 4: ('JUD', '= talaga', 'CEBUANO'),
         6: ('NAKAKALOKA', '= nakakabaliw', 'GAY LINGO'), 7: ('ALA EH', '= naku, grabe!', 'BATANGAS'), 10: ('BUGNAW KAAYO', '= sobrang lamig', 'CEBUANO'),
         12: ('ASA MAN', '= nasaan', 'CEBUANO')}


def _vb_vault(ctx, t):
    vgrad(ctx, VBX0, VBY0, VBX1 - VBX0, VBY1 - VBY0, [(0, '#ffe8a3'), (1, '#ffd166')])
    vault(ctx, 540, 880, 2.0)
    for k in range(8):
        s = 0.5 + 0.5 * math.sin(t * 5 + k)
        star(ctx, 380 + k * 45, 640 + 30 * math.sin(k * 1.9), 8 * s + 3, 3, 4, 0.0, '#ffffff')


VISION = {2: (_vb_vault, 'ANG VAULT')}
VSPAN = {}
OPEN_LOOP = {9: ('SINO ANG GUMAWA?!', 640), 12: ('NASAAN ANG VAULT?!', 1040)}


def _p_party(ctx, t, tg):
    pass


def _p_fw(ctx, t, tg):
    fireworks(ctx, t, tg)


def _p_cops(ctx, t, tg):
    police_lights(ctx, t, a=0.14)


GROUPS = [
    dict(lines=[0, 1, 2], **stage(['COCO', 'PLATINUM', 'VICE'], ['KIM', 'MIKEE']), bg='moa', hand=(), ex='happy', title='MEDIA NOCHE SA MOA'),
    dict(lines=[3, 4, 5, 6, 7], **stage(['BBM', 'SARA', 'PACMAN'], ['VICE', 'PLATINUM', 'ANDING', 'SHI']), bg='moa', hand=(), ex='happy',
         title='ANG MGA BISITA'),
    dict(lines=[8], **stage(['MIKEE', 'COCO', 'KIM'], ['ANDING', 'SHI'], [('BBM', 330), ('SARA', 540), ('PACMAN', 750)], y_far=1470),
         bg='moa', sfx=[(8, 4.0, 'boom'), (8, 5.0, 'cheer')], hand=(), ex='happy', props=_p_fw, title='ALAS-DOSE!'),
    dict(lines=[9, 10, 11, 12], **stage([('SARA', 250), ('PACMAN', 840)], [('COCO', 400), ('KIM', 680)], [('BBM', 545)], y_far=1480),
         bg='moa', sfx=[(9, 0.0, 'gasp'), (10, -0.3, 'siren')], hand=('point',), ex='shock', props=_p_cops, front=_body, title='ANG BANGKAY'),
]
LISTEN, ADDR = auto_social(GROUPS, {0: 'smirk', 1: 'serious', 2: 'smirk', 6: 'happy', 7: 'happy', 8: 'happy', 9: 'shock', 10: 'shock',
                                    11: 'worried', 12: 'shock'})
HOOK = dict(bg='moa', people=[('BBM', 545, 1480, persp_h(1480), 'l', 'shock'), ('SARA', 250, 1670, H_FRONT, 'r', 'shock'), ('COCO', 400, 1565, persp_h(1565), 'r', 'serious'),
                              ('PACMAN', 840, 1670, H_FRONT, 'l', 'worried')],
            front=lambda ctx, t, tg: wax_down(ctx, t), props=_p_cops, vision=None, vx=540,
            promise=('MAY PATAY SA MOA', 'KAYA MO BANG LUTASIN?'), rewind='10 MINUTO BAGO NITO...', title='SINO ANG GUMAWA?!')
OUTRO = dict(cta='SUSPEK', cta_sub='para sa PART 2', banner='ITUTULOY...', title='PART 2 NEXT', comment='COMMENT', on='sa')

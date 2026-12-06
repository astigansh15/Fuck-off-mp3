# HIP-HOP MYTHS #2 - "Snoop Dogg's name is from the streets" (SKIT_DIR=myth2)
# First-person solo. Facts: Calvin Broadus Jr. (Long Beach, CA); his mother nicknamed him "Snoopy" as a kid because he
# loved Peanuts and she thought he looked like Snoopy; debuted as Snoop Doggy Dogg with Dr. Dre (1992-93);
# later Snoop Dogg; "Snoop Lion" for the reggae album Reincarnated (2012-13).
# No Peanuts artwork: the TV shows a generic, original cartoon puppy.
_HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_HERE, 'spec_nyc_common.py')).read())
exec(open(os.path.join(_HERE, 'spec_cream_common.py')).read())     # studio set
exec(open(os.path.join(_HERE, 'spec_myth_common.py')).read())


def lb_block(ctx, t):
    """Long Beach, California: sunny block."""
    SS.block_row(ctx, t, sky_kind='day', signs=('LONG BEACH', 'E 21ST ST'), seed=31,
                 stores=[('TACOS', '#ffd23f', '#9b2226'), ('LIQUOR', '#fefae0', '#1d3557'),
                         ('BARBER', '#fefae0', '#b5121b'), ('RECORDS', '#1d3557', '#ffd166')])


def lb_sunset(ctx, t):
    """Long Beach at sunset."""
    SS.block_row(ctx, t, sky_kind='sunset', signs=('LONG BEACH', 'PCH'), seed=33,
                 stores=[('DONUTS', '#ffafcc', '#6a040f'), ('LAUNDRY', '#caf0f8', '#023e8a'),
                         ('BURGERS', '#ffd23f', '#9b2226'), ('MUSIC', '#3a0ca3', '#ffd166')])




def snoop_home(ctx, t):
    living_room(ctx, t, extra=lambda c, tt: _tv(c, 700, 1180, 0.7, tt), label='LONG BEACH 1970s')


BG.update(lb_block=lb_block, lb_sunset=lb_sunset, snoop_home=lambda ctx, t: snoop_home(ctx, t))

LABELS = {0: ('HIP-HOP MYTHS #2', 'THE NAME "SNOOP"')}
SLANG = {0: ('NEPHEW', '= a friendly "kid" / "buddy"', 'WEST COAST'), 5: ('HOMIES', '= close friends', 'LONG BEACH'),
         6: ('PUT ME ON', '= gave me my big break', 'HIP-HOP')}


# ---------------- icons ----------------
def _puppy(ctx, x, y, s, t):
    """An original cartoon puppy (round white body, floppy black ears)."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    bob = 4 * math.sin(t * 4)
    fill_ellipse(ctx, 0, 40, 70, 50, '#ffffff')                       # body
    fill_ellipse(ctx, 0, -30 + bob, 55, 50, '#ffffff')                # head
    fill_ellipse(ctx, -50, -25 + bob, 18, 40, '#1b1b1b')              # ears
    fill_ellipse(ctx, 50, -25 + bob, 18, 40, '#1b1b1b')
    fill_ellipse(ctx, -18, -38 + bob, 6, 8, '#1b1b1b'); fill_ellipse(ctx, 18, -38 + bob, 6, 8, '#1b1b1b')
    fill_ellipse(ctx, 0, -14 + bob, 12, 9, '#1b1b1b')                 # nose
    line(ctx, -14, 0 + bob, 0, 6 + bob, 3, '#1b1b1b'); line(ctx, 14, 0 + bob, 0, 6 + bob, 3, '#1b1b1b')
    fill_rrect(ctx, -32, 14, 64, 12, 6, '#e63946')                    # collar
    ctx.restore()


def _tv(ctx, x, y, s, t):
    """Wood-panel 1970s TV showing the cartoon puppy."""
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    fill_rrect(ctx, -170, -130, 340, 260, 26, '#8b5a2b'); fill_rrect(ctx, -160, -120, 320, 240, 22, '#6f4518')
    fill_rrect(ctx, -140, -105, 220, 200, 30, '#90e0ef')
    ctx.save(); rrect(ctx, -140, -105, 220, 200, 30); ctx.clip()
    vgrad(ctx, -140, -105, 220, 200, [(0, '#caf0f8'), (1, '#48cae4')])
    rect(ctx, -140, 50, 220, 50, '#95d5b2')
    _puppy(ctx, -30, 10, 0.75, t)
    for k in range(6):
        line(ctx, -140, -100 + k * 36 + (t * 60) % 36, 80, -100 + k * 36 + (t * 60) % 36, 2, '#ffffff', 0.12)
    ctx.restore()
    for k in range(2):
        fill_ellipse(ctx, 120, -60 + k * 60, 18, 18, '#d4a373'); fill_ellipse(ctx, 120, -60 + k * 60, 8, 8, '#3d2b1f')
    line(ctx, -40, -130, -100, -220, 5, '#adb5bd'); line(ctx, 40, -130, 100, -220, 5, '#adb5bd')
    rect(ctx, -120, 130, 20, 40, '#3d2b1f'); rect(ctx, 100, 130, 20, 40, '#3d2b1f')
    ctx.restore()


def _street_sign(ctx, x, y, t):
    rect(ctx, x - 6, y - 40, 12, 230, '#6c757d')
    fill_rrect(ctx, x - 170, y - 110, 340, 80, 10, '#2d6a4f'); ctx.set_line_width(5); col(ctx, '#ffffff'); rrect(ctx, x - 163, y - 103, 326, 66, 8); ctx.stroke()
    text(ctx, 'THE STREETS', x, y - 70, 40, '#ffffff')


def _vb_names(ctx, t):
    names = ['SNOOPY', 'SNOOP DOGGY DOGG', 'SNOOP DOGG', 'SNOOP LION']
    cols = ['#ffd166', '#06d6a0', '#118ab2', '#ef476f']
    hi = int(t * 0.9) % 4
    for k, (n, c) in enumerate(zip(names, cols)):
        y = VBY0 + 150 + k * 78
        on = k == hi
        fill_rrect(ctx, 300, y - 30, 480, 60, 18, c if on else '#ffffff', 1.0 if on else 0.85)
        text(ctx, n, 540, y + 2, 32 if on else 28, '#1b1b1b')
        if k < 3:
            poly(ctx, [(528, y + 32), (552, y + 32), (540, y + 46)], '#ffffff', 0.9)
    text(ctx, '1970s', 230, VBY0 + 152, 24, '#ffffff'); text(ctx, '2012', 850, VBY0 + 386, 24, '#ffffff')


def _vb_mama(ctx, t):
    sparkles(ctx, t, c='#ffd6e0')
    for k in range(7):
        q = (t * 0.4 + k / 7) % 1.0
        x = VBX0 + 80 + k * 105; y = VBY1 - 40 - q * 330
        ctx.save(); ctx.translate(x, y); ctx.scale(0.6 + 0.4 * (1 - q), 0.6 + 0.4 * (1 - q))
        fill_ellipse(ctx, -10, 0, 14, 14, '#ff4d6d', 1 - q); fill_ellipse(ctx, 10, 0, 14, 14, '#ff4d6d', 1 - q)
        poly(ctx, [(-23, 5), (23, 5), (0, 30)], '#ff4d6d', 1 - q); ctx.restore()
    fill_rrect(ctx, 250, VBY0 + 150, 580, 170, 40, '#ffffff')
    poly(ctx, [(330, VBY0 + 318), (390, VBY0 + 318), (300, VBY0 + 380)], '#ffffff')
    text(ctx, 'MAMA SAID:', 540, VBY0 + 195, 30, '#9d0208')
    text(ctx, '"SNOOPY"', 540, VBY0 + 262, 70, '#ff4d6d', outline='#1b1b1b', ow=4)


VISION = {
    0: (vb_myth(_street_sign, '"FROM THE STREETS"'), 'THE MYTH'),
    2: (vb_card(_vb_mama, ['#ffccd5', '#ff8fab', '#c9184a'], caption='HIS MOM GAVE HIM THE NAME'), 'A LITTLE KID'),
    3: (vb_card(lambda ctx, t: (_tv(ctx, 540, VBY0 + 250, 1.0, t), sparkles(ctx, t)),
                ['#3a0ca3', '#7209b7', '#f72585'], title='SATURDAY CARTOONS', tc='#ffd166',
                caption='HE LOVED PEANUTS (& LOOKED THE PART)'), 'THE CARTOON'),
    6: (vb_card(_vb_names, ['#03071e', '#370617', '#6a040f'], title='ONE NAME, FOUR VERSIONS', tc='#ffd166'), 'THE NAMES'),
    9: (vb_busted(lambda ctx, x, y, t: _tv(ctx, x, y, 0.62, t), 'NAMED AFTER A CARTOON DOG'), 'THE TRUTH'),
}
VSPAN = {}
OPEN_LOOP = {2: ('BUT WHY "SNOOPY"?', 640), 7: ("IT GETS WEIRDER...", 640)}

GROUPS = [
    dict(lines=[0, 1], **stage(['SNOOP']), bg='lb_block', hand=('point',), ex='smirk', title='HIP-HOP MYTHS #2'),
    dict(lines=[2, 3], **stage(['SNOOP']), bg='snoop_home', hand=(), ex='happy', title='LONG BEACH, 1970s'),
    dict(lines=[4, 5], **stage(['SNOOP']), bg='lb_sunset', hand=(), ex='happy', title='THE NEIGHBORHOOD'),
    dict(lines=[6, 7], **stage(['SNOOP']), bg='studio', hand=('point',), ex='cheer', title='THE NAMES'),
    dict(lines=[8, 9], **stage(['SNOOP']), bg='rooftop', hand=('point',), ex='smirk', title='THE TRUTH'),
]
LISTEN, ADDR = auto_social(GROUPS, {0: 'smirk', 1: 'happy', 3: 'smirk', 6: 'cheer', 7: 'smirk', 9: 'smirk'})
HOOK = dict(bg='lb_sunset', people=[('SNOOP', 540, 1670, 430, 'l', 'smirk')],
            vision=None, vx=540, promise=('THE NAME "SNOOP"', "IT'S NOT FROM THE STREETS"), rewind='LET ME TELL YOU...',
            title='WHERE DID "SNOOP" COME FROM?')
OUTRO = dict(cta='MYTH #3', cta_sub='comment the next myth!', banner='MYTH #3 NEXT...', title='MYTH BUSTED')

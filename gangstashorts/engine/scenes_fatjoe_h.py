"""Fat Joe, horizontal 16:9 long-form (~6 min). Reuses every master scene from scenes_fatjoe (drawn in its own master
timeline) and adds 4 new segments. New scene fns get tg = local time from the start of their slot (0.6 s lead silence)."""
from scenes_fatjoe import *

FIFTY = Person('#6b3e26', 'bald', '#0d0907', facial='goatee', build=1.25, heritage='black')
O_FIFTY = O_(shirt='#111111', jacket='#6c757d', pants='#111', shoes='#fff', tag='50 CENT', chain='gold')


def s_n1_birthplace(ctx, t, tg):
    if tg < 15.6:
        bronx_street(ctx, t, sky='sunset', signs=('E 163 ST', 'TRINITY AVE'))
        speaker_stack(ctx, 200, 1180, t, h=300)
        speaker_stack(ctx, 880, 1180, t, h=300)
        if tg < 8.5:
            for k in range(3):
                draw_person(ctx, DIG[k], O_DIG[k], 330 + k * 210, 1600, 400, 'front', t, 'clap' if k != 1 else 'cheer_one', 'happy', phase=0.2 + k * 0.3)
            if tg < 3.6:
                label(ctx, "RAP ISN'T A FAR-OFF DREAM", 'IT\'S RIGHT OUTSIDE HIS DOOR', tg, 0.6, y=LY)
            else:
                label(ctx, 'BLOCK PARTIES · 1970s', 'HIP HOP IS BORN IN THE BRONX', tg, 3.66, y=LY)
        else:
            draw_person(ctx, JOE_KID, O_TEEN, 540, 1640, 430, 'front', t, 'walk', 'happy', phase=0.2)
            if tg < 11.4:
                label(ctx, 'THE PARKS + THE CORNERS', 'HE HEARS IT EVERYWHERE', tg, 8.56, y=LY)
            else:
                stamp(ctx, 'HIS CLASSROOM', tg, 11.48, y=620, size=96, red=(-1,))
    else:
        record_store(ctx, t)
        draw_person(ctx, JOE_KID, O_TEEN, 540, 1640, 460, 'front', t, 'idle_talk', 'happy', talk=tg > 20.2, phase=0.3)
        if tg < 20.2:
            label(ctx, 'STUDYING THE CREWS', 'DIGGING IN RECORD STORES · WRITING RHYMES', tg, 15.64, y=LY)
        else:
            label(ctx, 'ON HIS FIRST RECORD', '"FAT JOE DA GANGSTA"', tg, 20.26, y=LY)


def s_n2_albums(ctx, t, tg):
    vgrad(ctx, 0, 0, W, H, [(0, '#3d2b1f'), (1, '#0b0b0b')])
    P3.light_rays(ctx, t, x=540, y=260, n=8, c='#fff3b0', a=0.07)
    rect(ctx, 0, 1150, W, H - 1150, '#4a3426')
    for k, (ttl, c1, c2, ap, x) in enumerate(((
            "JEALOUS ONE'S ENVY", '#1d3557', '#111111', 2.98, 230), ('DON CARTAGENA', '#6a040f', '#111111', 7.67, 540),
            ('TERROR SQUAD', '#2d6a4f', '#111111', 13.4, 850))):
        if tg >= ap:
            p = ease_out_back(clamp((tg - ap) / 0.4))
            ctx.save(); ctx.translate(x, 860); ctx.scale(p, p)
            album_square(ctx, 0, 0, 0.85, ttl, c1, c2, t)
            ctx.restore()
    draw_person(ctx, JOE, O_JOE90, 330, 1640, 500, 'r', t, 'point' if tg > 3 else 'hips', 'happy', phase=0.2)
    draw_person(ctx, PUN, O_PUN, 760, 1640, 540, 'l', t, 'cheer_one' if tg > 17 else 'stand', 'happy', phase=0.6)
    if tg < 2.9:
        label(ctx, "NOT JUST RIDING PUN'S WAVE", 'JOE KEEPS DROPPING ALBUMS', tg, 0.6, y=LY)
    elif tg < 7.6:
        label(ctx, '1995', 'SECOND ALBUM: "JEALOUS ONE\'S ENVY"', tg, 2.98, y=LY)
    elif tg < 13.3:
        label(ctx, '1998 · "DON CARTAGENA"', 'HIS FIRST ALBUM ON A MAJOR LABEL', tg, 7.67, y=LY)
    elif tg < 18.4:
        label(ctx, '1999', '"TERROR SQUAD: THE ALBUM"', tg, 13.4, y=LY)
    else:
        stamp(ctx, 'NOTHING CAN STOP THEM', tg, 18.51, y=LY + 40, size=64, red=(-1,))


def s_n3_beef(ctx, t, tg):
    if tg < 19.8:
        club(ctx, t)
        draw_person(ctx, JOE, O_JOE00, 300, 1640, 520, 'r', t, 'mic' if tg > 7 else 'stand', 'angry' if tg > 2.4 else 'serious', talk=7 < tg < 10.7, phase=0.2)
        draw_person(ctx, FIFTY, O_FIFTY, 780, 1640, 520, 'l', t, 'mic' if 2.4 < tg < 7.1 else 'point', 'angry', talk=2.4 < tg < 7.1, phase=0.6)
        if tg > 10.7:
            waveform(ctx, t, y=1000)
        if tg < 2.4:
            stamp(ctx, 'THE BEEF', tg, 0.6, y=620, size=110, red=(-1,))
        elif tg < 7.0:
            label(ctx, '2005 · "PIGGY BANK"', '50 CENT CALLS JOE OUT', tg, 2.45, y=LY)
        elif tg < 10.6:
            label(ctx, 'JOE FIRES BACK', 'HIS OWN DISS RECORD: "MY FOFO"', tg, 7.1, y=LY)
        elif tg < 15.4:
            label(ctx, 'A WAR OF WORDS', 'FOR YEARS · ON RECORDS + IN INTERVIEWS', tg, 10.71, y=LY)
        else:
            for j, (r, ap) in enumerate((('THE STREETS', 15.6), ('THE DRUGS', 16.6), ('LOSING PUN', 17.6))):
                chip(ctx, 'SURVIVED: ' + r, 540, 440 + j * 72, tg, ap, bg=[GOLD, '#fff', RED][j], fg='#111' if j < 2 else '#fff', size=32)
    else:
        tax_desk(ctx, t)
        draw_person(ctx, JOE, O_JOE00, 540, 1640, 520, 'front', t, 'stand', 'shock' if tg > 22.3 else 'serious', phase=0.2)
        if tg < 22.3:
            label(ctx, 'THE REAL DANGER', "ISN'T ANOTHER RAPPER", tg, 19.91, y=LY)
        else:
            stamp(ctx, 'PAPERWORK.', tg, 22.36, y=620, size=110, red=(-1,))


def s_n4_plataplomo(ctx, t, tg):
    if tg < 8.5:
        vgrad(ctx, 0, 0, W, H, [(0, '#2b2d42'), (1, '#0b0b0b')])
        studio_gear(ctx, t, floor=1150)
        draw_person(ctx, JOE_NOW, O_JOE16, 300, 1640, 520, 'r', t, 'mic', 'happy', talk=True, phase=0.2)
        draw_person(ctx, REMY, O_REMY16, 780, 1640, 470, 'l', t, 'mic', 'happy', talk=True, phase=0.6)
        if tg >= 2.56:
            p = ease_out_back(clamp((tg - 2.56) / 0.4))
            ctx.save(); ctx.translate(540, 860); ctx.scale(p, p)
            album_square(ctx, 0, 0, 0.9, 'PLATA O PLOMO', '#ffcc00', '#6a040f', t)
            ctx.restore()
        if tg < 2.5:
            label(ctx, "HE DOESN'T STOP THERE", 'MORE MUSIC WITH REMY MA', tg, 0.6, y=LY)
        else:
            label(ctx, '2017 · A FULL ALBUM', '"PLATA O PLOMO" WITH REMY MA', tg, 2.56, y=LY)
    else:
        vgrad(ctx, 0, 0, W, H, [(0, '#e9c46a'), (1, '#9c6644')])
        particles(ctx, t, n=18, seed=43, c='#fff', a=0.35)
        rect(ctx, 0, 1150, W, H - 1150, '#6d4c41')
        draw_person(ctx, JOE, O_JOE00, 300, 1640, 500, 'r', t, 'stand', 'serious', phase=0.2)
        draw_person(ctx, JOE_NOW, O_JOE_NOW, 780, 1640, 520, 'l', t, 'hips', 'happy', phase=0.6)
        text(ctx, 'BEFORE', 300, 1700, 34, '#fff', outline='#000', ow=6)
        text(ctx, 'AFTER', 780, 1700, 34, GOLD, outline='#000', ow=6)
        if tg < 10.7:
            label(ctx, 'HE LOSES A LOT OF WEIGHT', 'A NEW CHAPTER', tg, 8.61, y=LY)
        else:
            label(ctx, 'TO BE AROUND FOR HIS FAMILY', 'AFTER LOSING FRIENDS LIKE PUN TOO YOUNG', tg, 10.73, y=LY)


M = {s['name']: s for s in SLIDES}
NEW = {1: ('05a_birthplace', 'THE BIRTHPLACE', s_n1_birthplace), 2: ('07a_albums', 'THE ALBUMS', s_n2_albums),
       3: ('12a_beef', 'THE BEEF', s_n3_beef), 4: ('15a_plata', 'PLATA O PLOMO', s_n4_plataplomo)}

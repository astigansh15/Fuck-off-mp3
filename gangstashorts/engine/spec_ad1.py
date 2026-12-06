exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_mm1.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_ad_common.py')).read())
LABELS = {0: ('SINO ANG PUMATAY KAY MR. PLATINUM?', 'MURDER MYSTERY SKIT')}
SLANG = {1: ('ALA EH', '= naku, grabe!', 'BATANGAS'), 2: ('JUD', '= talaga', 'CEBUANO'), 3: ('MGA TOL', '= mga kaibigan', 'KALYE'),
         4: ('GA', '= ba? (tanong)', 'BATANGAS'), 5: ('DATUNG', '= pera', 'KALYE'), 9: ('INI', '= ito', 'BULACAN')}
OPEN_LOOP = {8: ('SINO ANG GUMAWA?!', 640), 12: ('BAKIT ALAS-DOSE?!', 1040)}
HOOK.update(promise=('MAY PINATAY SA MANSYON', 'KAYA MO BANG LUTASIN?'), rewind='10 MINUTO BAGO NITO...', title='SINO ANG GUMAWA?!')
OUTRO = dict(cta='SUSPEK', cta_sub='para sa PART 2', banner='ITUTULOY...', title='PART 2 NEXT', comment='COMMENT', on='sa')

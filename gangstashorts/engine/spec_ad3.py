exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_mm3.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_ad_common.py')).read())
LABELS = {0: ('SUNDAN ANG GLITTER', 'MURDER MYSTERY SKIT')}
SLANG = {1: ('JUD', '= talaga', 'CEBUANO'), 3: ('GA', '= ba? (tanong)', 'BATANGAS'), 4: ('CHAROT', '= joke lang!', 'PINOY'),
         5: ('DINE', '= dito', 'BATANGAS'), 8: ('DATUNG', '= pera', 'KALYE'), 12: ('SANA ALL', '= sana lahat', 'PINOY')}
VISION = {k: (v[0], 'ANG MGA EBIDENSYA') for k, v in VISION.items()}
OPEN_LOOP = {4: ('BUHAY PA SIYA?!', 640)}
HOOK.update(promise=('ANG HULING TWIST', 'WALANG NAKAHULA NITO'), rewind='2 MINUTO BAGO NITO...', title='PLOT TWIST?!')
OUTRO = dict(cta='CASE CLOSED', cta_sub='kung napanood mo lahat ng 3', banner='WAKAS', title='WAKAS', comment='COMMENT', on='sa')

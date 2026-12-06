exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_mm2.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_ad_common.py')).read())
LABELS = {0: ('ANG IMBESTIGASYON', 'MURDER MYSTERY SKIT')}
SLANG = {1: ('UY', '= hoy!', 'CEBUANO'), 3: ('ALA EH', '= naku, grabe!', 'BATANGAS'), 4: ('IKA NGA', '= sabi nga', 'BULACAN'),
         5: ('IPA-BARANGAY', '= ireklamo sa barangay', 'PINOY'), 6: ('PARE', '= kaibigan', 'KALYE'), 9: ('DINE', '= dito', 'BATANGAS')}
VISION = {k: (v[0], 'ANG "MANTSA"') for k, v in VISION.items()}
OPEN_LOOP = {8: ('KANINONG GLITTER?', 640), 12: ('NASAAN ANG BANGKAY?!', 1040)}
HOOK.update(promise=('NAWALA ANG BANGKAY', 'SINO ANG KUMUHA?'), rewind='5 MINUTO BAGO NITO...', title='SAAN NAPUNTA?!')
OUTRO = dict(cta='GLITTER', cta_sub='para sa PART 3', banner='ITUTULOY...', title='PART 3 NEXT', comment='COMMENT', on='sa')

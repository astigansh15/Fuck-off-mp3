# NY STATE OF MIND - PART 3 "The Twist"  (SKIT_DIR=nyc3)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_nyc_common.py')).read())
LABELS = {0: ('QUEENSBRIDGE, QUEENS', 'FICTIONAL SKIT')}
SLANG = {0: ('BAD BOY', "= Puffy's label", 'HARLEM'), 2: ('SUMMIT', '= a big meeting to make peace', 'HARLEM'),
         9: ('IN ON IT', '= part of the plan', 'QUEENS'), 10: ('CUZ', '= homie', 'LONG BEACH'),
         14: ('ONE LOVE', '= peace, unity', 'WEST SIDE')}
VISION = {}
VSPAN = {}
OPEN_LOOP = {4: ('THEN WHO SENT IT?', 640)}
GROUPS = [
    dict(lines=[0, 1, 2, 3, 4], cast=['TUPAC', 'BIGGIE', 'PUFFY', 'PRODIGY', 'HAVOC'], lay='five', bg='qb', hand=(),
         ex='serious', title='BAD BOY ENTERS'),
    dict(lines=[5, 6, 7, 8, 9, 10], cast=['SNOOP', 'JAY', 'BEY', 'CARDI', 'HAVOC', 'PRODIGY'], lay='six', bg='qb',
         hand=(), ex='shock', title='THE TWIST'),
    dict(lines=[11, 12, 13, 14], cast=['ANDRE', 'MISSY', 'KRAYZIE', 'BIGGIE', 'TUPAC', 'BEY', 'SNOOP'], lay='seven',
         bg='rooftop', hand=(), ex='cheer', front=flash_end, title='THE ROOFTOP'),
]
LISTEN, ADDR = auto_social(GROUPS, {3: 'shock', 4: 'smirk', 8: 'happy', 9: 'happy', 10: 'cheer'})
HOOK = dict(bg='qb', people=[('JAY', 250, 1650, 430, 'r', 'shock'), ('BEY', 640, 1760, 600, 'l', None)],
            vision=None, vx=600, promise=('THE WHOLE BEEF...', 'WAS A SETUP?'), rewind='5 MINUTES EARLIER...',
            title='PLOT TWIST?!')
OUTRO = dict(cta='ONE LOVE', cta_sub='if you watched all 3', banner='THE END', title='THE END')

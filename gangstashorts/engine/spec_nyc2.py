# NY STATE OF MIND - PART 2 "Queensbridge Standoff"  (SKIT_DIR=nyc2)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_nyc_common.py')).read())
LABELS = {0: ('QUEENSBRIDGE, QUEENS', 'FICTIONAL SKIT')}
SLANG = {0: ('SON', '= my man', 'QUEENS'), 4: ('GETTING MONEY', '= doing well, winning', 'BROOKLYN'),
         6: ('SHAWTY', '= friend / homie (Atlanta)', 'ATLANTA'), 7: ('FO SHO', '= for sure', 'LONG BEACH'),
         8: ('SUPA DUPA FLY', '= extra fresh', 'VIRGINIA'), 11: ('OKURRR', '= okay, for real', 'THE BRONX')}
VISION = {}
VSPAN = {}
OPEN_LOOP = {4: ('WILL IT BLOW UP?', 640), 10: ('WHO SET THEM UP?', 640)}
GROUPS = [
    dict(lines=[0, 1, 2, 3, 4], cast=['TUPAC', 'BIGGIE', 'JAY', 'HAVOC', 'PRODIGY'], lay='five', bg='qb', hand=(),
         ex='angry', title='THE STANDOFF'),
    dict(lines=[5, 6, 7, 8], cast=['SNOOP', 'ANDRE', 'BIGBOI', 'MISSY', 'PRODIGY'], lay='five', bg='qb', hand=(),
         ex='happy', title='THE SOUTH ARRIVES'),
    dict(lines=[9, 10, 11, 12, 13], cast=['KRAYZIE', 'LAYZIE', 'HAVOC', 'CARDI', 'PRODIGY', 'BEY'], lay='six', bg='qb',
         hand=(), ex='worried', title='THE WHOLE COUNTRY'),
    dict(lines=[14], cast=['TUPAC', 'BIGGIE', 'PUFFY', 'BEY', 'JAY'], lay='five', bg='qb', hand=(), ex='shock',
         title='WHO IS THAT?!'),
]
LISTEN, ADDR = auto_social(GROUPS, {1: 'serious', 4: 'serious', 9: 'shock', 11: 'shock', 13: 'shock'})
HOOK = dict(bg='qb', people=[('BIGGIE', 230, 1650, 420, 'r', 'shock'), ('PUFFY', 640, 1760, 600, 'l', None)],
            vision=None, vx=600, promise=('EAST vs WEST vs SOUTH', 'WHO SENT THE TEXT?'), rewind='20 MINUTES EARLIER...',
            title='WHO IS THAT?!')
OUTRO = dict(cta='BAD BOY', cta_sub='for PART 3', banner='TO BE CONTINUED...', title='PART 3 NEXT')

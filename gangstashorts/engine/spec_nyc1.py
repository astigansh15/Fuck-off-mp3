# NY STATE OF MIND - PART 1 "Welcome to New York"  (SKIT_DIR=nyc1)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_nyc_common.py')).read())
LABELS = {0: ('SNOOP + PAC IN NEW YORK', 'FICTIONAL SKIT')}
SLANG = {0: ('FO SHIZZLE', '= for sure', 'LONG BEACH'), 2: ('BABY BABY', "= relax, it's all good", 'BROOKLYN'),
         3: ('WORD UP', '= for real', 'STATEN IS.'), 6: ('H-TOWN', '= Houston, Texas', 'HOUSTON'),
         7: ('NEPHEW', '= young homie', 'LONG BEACH'), 10: ('THE BRIDGE', '= Queensbridge Houses', 'QUEENS'),
         11: ('DUN', '= my man (Queens talk)', 'QUEENS')}
VISION = {}
VSPAN = {}
OPEN_LOOP = {8: ('WHY NOT QUEENS?', 640), 12: ('WHAT HAPPENS NEXT?!', 1040)}
GROUPS = [
    dict(lines=[0, 1, 2, 3, 4], cast=['SNOOP', 'TUPAC', 'BIGGIE', 'METH', 'FIFTY'], lay='five', bg='brooklyn', hand=(),
         ex='happy', title='BED-STUY, BROOKLYN'),
    dict(lines=[5, 6, 7, 8, 9], cast=['SNOOP', 'TUPAC', 'BIGGIE', 'JAY', 'BEY'], lay='five', bg='marcy', hand=(),
         ex='happy', title='MARCY PROJECTS'),
    dict(lines=[10, 11, 12], cast=['SNOOP', 'TUPAC', 'BIGGIE', 'HAVOC', 'PRODIGY'], lay='five', bg='qb', hand=(),
         ex='angry', title='QUEENSBRIDGE'),
]
LISTEN, ADDR = auto_social(GROUPS, {5: 'shock', 8: 'worried', 9: 'serious', 10: 'shock', 12: 'smirk'})
HOOK = dict(bg='qb', people=[('TUPAC', 250, 1650, 430, 'r', 'angry'), ('PRODIGY', 640, 1760, 600, 'l', None)],
            vision=None, vx=600, promise=('THE WEST COAST IN NEW YORK', 'WHO BACKS DOWN?'), rewind='1 HOUR EARLIER...',
            title='WRONG BOROUGH?!')
OUTRO = dict(cta='QUEENS', cta_sub='for PART 2', banner='TO BE CONTINUED...', title='PART 2 NEXT')

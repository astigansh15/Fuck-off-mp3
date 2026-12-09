# MOTOR CITY CYPHER - PART 1 "THE BOOK"  (SKIT_DIR=battle1)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_battle_common.py')).read())
LABELS = {0: ('MOTOR CITY CYPHER', 'FICTIONAL SKIT')}
SLANG = {1: ('BABY', "= Dirty's word for everybody", 'BROOKLYN'), 2: ('SON', '= my man', 'STATEN IS.'),
         4: ('FO SHIZZLE', '= for sure', 'LONG BEACH'), 6: ('WORD IS BOND', '= I promise', 'STATEN IS.')}
VISION = {}
VSPAN = {}
OPEN_LOOP = {3: ('WHO IS THE CHAMP?', 640), 9: ('CAN SLIM WIN WITHOUT IT?!', 1040)}
GROUPS = [
    dict(lines=[0, 1, 2, 3], cast=['EM', 'ODB', 'METH', 'RAE'], lay='ride4', bg='snow_road', weather='snow', hand=(),
         pose={'EM': ('ride', 'moto', '#e63946', False)}, ex='happy', title='DETROIT, WINTER NIGHT'),
    dict(lines=[4, 5, 6, 7, 8, 9], cast=['ANDING', 'EM', 'METH', 'SNOOP'], lay='rink4', bg='rink', hand=(),
         ex='serious', title='THE ROLLER RINK'),
]
ACT_OVR = {'SNOOP': (4, 4, 'dance')}
HANDOFF = {7: ('EM', 'book', 0.3)}
LISTEN, ADDR = auto_social(GROUPS, {3: 'shock', 5: 'angry', 6: 'shock', 7: 'shock', 8: 'angry', 9: 'serious'})
HOOK = dict(bg='rink', people=[('ANDING', 300, 1650, 440, 'r', 'smirk'), ('EM', 760, 1650, 440, 'l', 'angry')],
            vision=None, vx=600, promise=('A PIZZA BOY VS THE CHAMP', 'WHO RUNS THE CYPHER?'), rewind='1 HOUR EARLIER...',
            title='MOTOR CITY CYPHER')
OUTRO = dict(cta='BOOK', cta_sub='for PART 2', banner='TO BE CONTINUED...', title='PART 2 NEXT')

# MOTOR CITY CYPHER - PART 2 "THE NIGHT BEFORE"  (SKIT_DIR=battle2)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_battle_common.py')).read())
LABELS = {0: ('MOTOR CITY CYPHER', 'PART 2 • FICTIONAL SKIT')}
SLANG = {1: ('SON', '= my man', 'STATEN IS.'), 2: ('GOD', '= respect, my brother', 'STATEN IS.'),
         3: ('BABY', "= Dirty's word for everybody", 'BROOKLYN'), 6: ('CUZ', '= homie', 'LONG BEACH')}
VISION = {}
VSPAN = {}
OPEN_LOOP = {5: ('NEXT DAY... THE CYPHER', 860), 9: ('CAN HE BEAT HIS OWN RHYMES?!', 1040)}
GROUPS = [
    dict(lines=[0, 1, 2, 3, 4, 5], cast=['EM', 'METH', 'RAE', 'ODB'], lay='ride4', bg='snow_road', weather='snow', hand=(),
         ex='serious', title='THE NIGHT BEFORE'),
    dict(lines=[6, 7, 8, 9], cast=['ANDING', 'EM', 'METH', 'SNOOP'], lay='rink4', bg='battle_rink', hand=(),
         ex='serious', title='THE CYPHER'),
]
ACT_OVR = {'EM': (4, 4, 'mic')}
LISTEN, ADDR = auto_social(GROUPS, {0: 'worried', 3: 'happy', 4: 'shock', 5: 'happy', 7: 'angry', 8: 'shock', 9: 'serious'})
ADDR.update({6: 'viewer'})
HOOK = dict(bg='snow_road', people=[('EM', 330, 1650, 440, 'r', 'happy'), ('ODB', 760, 1650, 440, 'l', 'happy')],
            vision=None, vx=600, promise=('NO BOOK. NO RHYMES.', 'CAN SLIM STILL RAP?'), rewind='12 HOURS BEFORE THE CYPHER...',
            title='MOTOR CITY CYPHER 2')
OUTRO = dict(cta='BARS', cta_sub='for PART 3', banner='TO BE CONTINUED...', title='PART 3 NEXT')

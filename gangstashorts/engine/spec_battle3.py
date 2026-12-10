# MOTOR CITY CYPHER - PART 3 "THE BATTLE" (finale)  (SKIT_DIR=battle3)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_battle_common.py')).read())
LABELS = {0: ('MOTOR CITY CYPHER', 'PART 3 • FINAL • FICTIONAL SKIT')}
SLANG = {0: ('NEPHEW', "= Snoop's word for the homies", 'LONG BEACH'), 7: ('READING YOUR MAIL', '= exposing you', 'BROOKLYN')}
VISION = {}
VSPAN = {}
OPEN_LOOP = {3: ('THOSE ARE SLIM\'S RHYMES!', 860), 7: ('WHO WINS?!', 1040)}
GROUPS = [
    dict(lines=[0, 1, 2, 3], cast=['SNOOP', 'ANDING', 'EM', 'METH'], lay='rink4', bg='battle_rink', hand=(), ex='serious', title='ROUND ONE: OG ANDING'),
    dict(lines=[4, 5, 6, 7], cast=['SNOOP', 'EM', 'ANDING', 'ODB'], lay='rink4', bg='battle_rink', hand=(), ex='shock', title='ROUND TWO: SLIM'),
    dict(lines=[8, 9, 10], cast=['SNOOP', 'EM', 'ANDING', 'METH'], lay='rink4', bg='battle_rink', hand=(), ex='happy', title='THE NEW CHAMP'),
]
ACT_OVR = {'ANDING': (1, 2, 'mic'), 'EM': (5, 6, 'mic')}
LISTEN, ADDR = auto_social(GROUPS, {1: 'shock', 2: 'angry', 3: 'shock', 5: 'shock', 6: 'shock', 7: 'happy', 8: 'happy', 9: 'happy', 10: 'happy'})
ADDR.update({0: 'viewer', 1: 'EM', 2: 'EM', 5: 'ANDING', 6: 'ANDING', 8: 'viewer', 9: 'EM', 10: 'ANDING'})
HOOK = dict(bg='battle_rink', people=[('ANDING', 300, 1650, 440, 'r', 'smirk'), ('EM', 760, 1650, 440, 'l', 'shock')],
            vision=None, vx=600, promise=('HE STOLE THE BOOK...', 'AND RAPPED SLIM\'S RHYMES!'), rewind='THE CYPHER BEGINS...',
            title='MOTOR CITY CYPHER 3')
OUTRO = dict(cta='SLIM', cta_sub='if he won it!', banner='THE END', title='SERIES FINALE')

# crowd reactions (user 2026-12-10: "don't forget the crowd in the rap battle")
SFX = [
    (0, 0.2, 'cheer', -20),              # crowd hypes the champ
    (1, 5.6, 'cheer', -21), (2, 5.0, 'cheer', -19),     # after Anding's bars
    (3, 0.1, 'gasp', -18),               # "those are MY lines!"
    (5, 5.0, 'cheer', -18), (6, 5.6, 'cheer', -16),     # Slim flips it
    (7, 0.0, 'crowd', -20),
    (8, 3.4, 'cheer', -15),              # new champ
    (10, 1.0, 'cheer', -22),
]

# EAST MEETS WEST - PART 1 "Welcome to Compton"  (SKIT_DIR=wu-compton1)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_compton_common.py')).read())
LABELS = {0: ('NEW YORK IN COMPTON', 'FICTIONAL SKIT')}
SLANG = {0: ('SON / GOD', '= Staten Island for "my man"', 'STATEN IS.'), 1: ('BABY BABY', "= relax, it's all good", 'BROOKLYN'),
         4: ('YOU HEARD?', '= you understand me?', 'QUEENS'), 6: ('CUZ', '= homie, my friend', 'L.A.'),
         7: ('HOMIE', '= friend, one of us', 'COMPTON'), 8: ('BEEF', '= a fight, a problem', 'STATEN IS.')}
VISION = {1: (_vb_bluehouse, "PAC'S DIRECTIONS"), 13: (_vb_runner, 'DOWN THE BLOCK')}
OPEN_LOOP = {7: ('WILL THEY GET IN?', 640), 13: ('WHO IS THAT?!', 1040)}
LISTEN = {0: {'RAE': 'happy', 'GHOST': 'happy', 'BIGGIE': 'smirk', 'FIFTY': 'serious'},
          1: {'METH': 'happy', 'RAE': 'happy', 'GHOST': 'worried', 'FIFTY': 'smirk'},
          2: {'METH': 'smirk', 'RAE': 'serious', 'BIGGIE': 'smirk', 'FIFTY': 'smirk'},
          3: {'METH': 'happy', 'RAE': 'happy', 'GHOST': 'worried', 'FIFTY': 'smirk'},
          4: {'METH': 'smirk', 'RAE': 'serious', 'GHOST': 'happy', 'BIGGIE': 'smirk'},
          5: {'METH': 'cheer', 'GHOST': 'cheer', 'BIGGIE': 'happy', 'FIFTY': 'smirk'},
          6: {'GHOST': 'shock', 'BIGGIE': 'serious', 'FIFTY': 'angry', 'EAZY': 'angry', 'REN': 'angry'},
          7: {'GHOST': 'worried', 'BIGGIE': 'serious', 'FIFTY': 'angry', 'CUBE': 'angry', 'REN': 'angry'},
          8: {'BIGGIE': 'serious', 'FIFTY': 'serious', 'CUBE': 'angry', 'EAZY': 'smirk', 'REN': 'angry'},
          9: {'GHOST': 'serious', 'FIFTY': 'smirk', 'CUBE': 'angry', 'EAZY': 'angry', 'REN': 'angry'},
          10: {'GHOST': 'worried', 'BIGGIE': 'serious', 'CUBE': 'angry', 'EAZY': 'angry', 'REN': 'angry'},
          11: {'GHOST': 'worried', 'BIGGIE': 'angry', 'FIFTY': 'angry', 'EAZY': 'smirk', 'REN': 'angry'},
          12: {'METH': 'angry', 'RAE': 'angry', 'BIGGIE': 'angry', 'REN': 'smirk'},
          13: {'RAE': 'shock', 'BIGGIE': 'shock', 'EAZY': 'shock', 'REN': 'shock'}}
ADDR = {0: 'BIGGIE', 1: 'METH', 2: 'BIGGIE', 3: 'GHOST', 4: 'BIGGIE', 5: 'FIFTY', 6: 'GHOST', 7: 'GHOST', 8: 'CUBE',
        9: 'EAZY', 10: 'CUBE', 11: 'FIFTY', 12: 'REN', 13: 'RAE'}
GROUPS = [
    dict(lines=[0, 1, 2, 3, 4, 5], cast=['GHOST', 'METH', 'BIGGIE', 'RAE', 'FIFTY'], lay='five', bg='compton', hand=(),
         ex='happy', title='COMPTON, CA'),
    dict(lines=[6, 7, 8, 9, 10, 11], cast=['GHOST', 'BIGGIE', 'FIFTY', 'CUBE', 'EAZY', 'REN'], lay='six', bg='gate',
         hand=(), ex='serious', title='THE GATE'),
    dict(lines=[12, 13], cast=['METH', 'RAE', 'BIGGIE', 'EAZY', 'REN'], lay='five', bg='gate', hand=(), ex='angry',
         title='LOCKED OUT'),
]
HOOK = dict(bg='gate', people=[('FIFTY', 220, 1640, 430, 'r', 'angry'), ('CUBE', 600, 1760, 640, 'l', None)],
            vision=None, vx=600, promise=('NEW YORK vs COMPTON', 'WHO BACKS DOWN?'), rewind='10 MINUTES EARLIER...',
            title='THE STANDOFF')
OUTRO = dict(cta='EAST or WEST', cta_sub='for PART 2', banner='TO BE CONTINUED...', title='PART 2 NEXT')

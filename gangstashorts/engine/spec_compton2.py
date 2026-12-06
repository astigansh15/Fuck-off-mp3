# EAST MEETS WEST - PART 2 "Slim Shady"  (SKIT_DIR=wu-compton2)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_compton_common.py')).read())
LABELS = {0: ('MEANWHILE...', 'DETROIT IN COMPTON')}
SLANG = {0: ('DAWG', '= my man, buddy', 'DETROIT'), 4: ('SOUTHSIDE', "= 50's side of Queens", 'QUEENS'),
         6: ('GOT HEART', '= is brave', 'STATEN IS.'), 8: ('BIG POPPA', '= what Biggie calls himself', 'BROOKLYN'),
         11: ('NEPHEW', '= young homie', 'LONG BEACH'), 12: ('CATS', '= dudes, guys', 'L.A.')}
VISION = {2: (_vb_studio, 'DRE CALLED'), 9: (_vb_lowrider, 'OUT FRONT')}
OPEN_LOOP = {5: ('WILL SNOOP ANSWER?', 640), 13: ('PAC?!', 1040)}
LISTEN = {0: {'BIGGIE': 'shock', 'FIFTY': 'shock', 'EAZY': 'shock', 'CUBE': 'shock'},
          1: {'BIGGIE': 'smirk', 'FIFTY': 'smirk', 'EM': 'smirk', 'CUBE': 'serious'},
          2: {'BIGGIE': 'happy', 'FIFTY': 'smirk', 'EAZY': 'worried', 'CUBE': 'serious'},
          3: {'GHOST': 'worried', 'FIFTY': 'serious', 'EM': 'serious', 'EAZY': 'smirk'},
          4: {'GHOST': 'smirk', 'EM': 'smirk', 'CUBE': 'angry', 'EAZY': 'angry'},
          5: {'GHOST': 'shock', 'FIFTY': 'smirk', 'CUBE': 'serious', 'EAZY': 'shock'},
          6: {'FIFTY': 'happy', 'EM': 'smirk', 'CUBE': 'serious', 'EAZY': 'serious'},
          7: {'METH': 'worried', 'BIGGIE': 'serious', 'REN': 'serious'},
          8: {'METH': 'smirk', 'EAZY': 'serious', 'REN': 'serious'},
          9: {'BIGGIE': 'shock', 'EAZY': 'smirk', 'REN': 'smirk'},
          10: {'CUBE': 'serious', 'GHOST': 'worried'}, 11: {'EM': 'smirk', 'CUBE': 'serious', 'GHOST': 'worried'},
          12: {'EM': 'smirk', 'GHOST': 'worried'}, 13: {'EM': 'cheer', 'CUBE': 'shock', 'GHOST': 'shock'}}
ADDR = {0: 'CUBE', 1: 'EM', 2: 'EAZY', 3: 'EM', 4: 'CUBE', 5: 'FIFTY', 6: 'FIFTY', 7: 'REN', 8: 'EAZY', 9: 'BIGGIE',
        10: 'SNOOP', 11: 'EM', 12: 'SNOOP', 13: 'CUBE'}
GROUPS = [
    dict(lines=[0, 1, 2], cast=['FIFTY', 'BIGGIE', 'EM', 'EAZY', 'CUBE'], lay='five_b', bg='gate', hand=(), ex='serious',
         title='SLIM SHADY'),
    dict(lines=[3, 4, 5, 6], cast=['GHOST', 'FIFTY', 'EM', 'CUBE', 'EAZY'], lay='five', bg='gate', hand=(), ex='serious',
         title='CALL SNOOP'),
    dict(lines=[7, 8, 9], cast=['METH', 'BIGGIE', 'EAZY', 'REN'], lay='quad', bg='gate', hand=(), ex='serious',
         title='MEANWHILE'),
    dict(lines=[10, 11, 12, 13], cast=['EM', 'CUBE', 'GHOST', 'SNOOP'], lay='door', bg='gate', hand=(), ex='serious',
         custom=('SNOOP',), props=door_snoop, title='THE DOOR'),
]
HOOK = dict(bg='gate', people=[('EM', 260, 1650, 440, 'r', 'shock'), ('SNOOP', 620, 1760, 640, 'l', None)],
            vision=None, vx=620, promise=('SLIM SHADY STEPS IN...', 'CAN HE OPEN THE GATE?'), rewind='5 MINUTES EARLIER...',
            title='THE DOOR')
OUTRO = dict(cta='WESTSIDE', cta_sub='for PART 3', banner='TO BE CONTINUED...', title='PART 3 NEXT')

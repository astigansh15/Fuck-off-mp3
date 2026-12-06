# EAST MEETS WEST - PART 3 "The Cookout"  (SKIT_DIR=wu-compton3)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spec_compton_common.py')).read())
LABELS = {0: ('THE GATE IS OPEN', 'SNOOP & PAC')}
SLANG = {0: ("FO' SHIZZLE", '= for sure', 'LONG BEACH'), 1: ('THUG LIFE', "= Pac's motto", 'WEST COAST'),
         5: ('GOD', '= Wu brother, homie', 'STATEN IS.'), 8: ('NO BEEF', '= no fighting', 'L.A.'),
         13: ('WORD UP', '= for real', 'STATEN IS.')}
VISION = {4: (_vb_grill, 'SINCE NOON'), 7: (_vb_burgers, 'IN THE STUDIO')}
OPEN_LOOP = {6: ('WHO TOUCHES THE GRILL?', 640), 10: ('WILL THEY ALL FIT?', 640)}
LISTEN = {0: {'METH': 'cheer', 'BIGGIE': 'happy', 'TUPAC': 'happy', 'EM': 'happy', 'EAZY': 'shock'},
          1: {'METH': 'cheer', 'BIGGIE': 'cheer', 'SNOOP': 'happy', 'EM': 'cheer', 'EAZY': 'happy'},
          2: {'METH': 'happy', 'BIGGIE': 'happy', 'SNOOP': 'happy', 'TUPAC': 'happy', 'EM': 'happy'},
          3: {'TUPAC': 'happy', 'RAE': 'happy', 'SNOOP': 'happy', 'EM': 'smirk'},
          4: {'BIGGIE': 'cheer', 'RAE': 'happy', 'SNOOP': 'happy', 'EM': 'happy'},
          5: {'BIGGIE': 'smirk', 'TUPAC': 'smirk', 'SNOOP': 'smirk', 'EM': 'smirk'},
          6: {'BIGGIE': 'happy', 'TUPAC': 'happy', 'RAE': 'shock', 'EM': 'smirk'},
          7: {'BIGGIE': 'happy', 'TUPAC': 'cheer', 'RAE': 'happy', 'SNOOP': 'cheer'},
          8: {'GHOST': 'happy', 'FIFTY': 'smirk', 'EAZY': 'happy', 'REN': 'happy'},
          9: {'GHOST': 'happy', 'CUBE': 'happy', 'EAZY': 'smirk', 'REN': 'smirk'},
          10: {'FIFTY': 'smirk', 'CUBE': 'happy', 'EAZY': 'happy', 'REN': 'happy'},
          11: {'METH': 'cheer', 'RAE': 'cheer', 'GHOST': 'cheer', 'BIGGIE': 'cheer', 'SNOOP': 'cheer', 'EM': 'cheer'},
          12: {'METH': 'cheer', 'RAE': 'cheer', 'GHOST': 'cheer', 'TUPAC': 'cheer', 'SNOOP': 'cheer', 'EM': 'cheer'},
          13: {'RAE': 'happy', 'GHOST': 'happy', 'BIGGIE': 'happy', 'TUPAC': 'happy', 'SNOOP': 'happy', 'EM': 'happy'}}
ADDR = {0: 'EAZY', 1: 'METH', 2: 'TUPAC', 3: 'TUPAC', 4: 'BIGGIE', 5: 'SNOOP', 6: 'RAE', 7: 'RAE', 8: 'FIFTY', 9: 'CUBE',
        10: 'CUBE', 11: 'front', 12: 'front', 13: 'BIGGIE'}
GROUPS = [
    dict(lines=[0, 1, 2], cast=['METH', 'BIGGIE', 'SNOOP', 'TUPAC', 'EM', 'EAZY'], lay='six_b', bg='cookout', hand=(),
         ex='happy', title='THE GATE OPENS'),
    dict(lines=[3, 4, 5, 6, 7], cast=['BIGGIE', 'TUPAC', 'RAE', 'SNOOP', 'EM'], lay='five', bg='cookout', hand=(),
         ex='happy', props=dre_grill, title='THE GRILL'),
    dict(lines=[8, 9, 10], cast=['GHOST', 'FIFTY', 'CUBE', 'EAZY', 'REN'], lay='five', bg='cookout', hand=(), ex='happy',
         title='A GOOD DAY'),
    dict(lines=[11, 12, 13], cast=['METH', 'RAE', 'GHOST', 'BIGGIE', 'TUPAC', 'SNOOP', 'EM'], lay='seven', bg='cookout',
         hand=(), ex='cheer', front=photo_flash, title='THE PICTURE'),
]
HOOK = dict(bg='cookout', people=[('BIGGIE', 250, 1650, 440, 'r', 'cheer'), ('TUPAC', 640, 1760, 640, 'l', None)],
            vision=None, vx=640, promise=('EAST + WEST...', 'ONE CRAZY COOKOUT'), rewind='1 HOUR EARLIER...',
            title='THE PICTURE')
OUTRO = dict(cta='EAST or WEST', cta_sub='pick your side', banner='THE END', title='THE END')

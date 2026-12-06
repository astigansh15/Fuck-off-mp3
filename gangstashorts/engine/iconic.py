# ICONIC LOOKS LIBRARY (2026-12-04): every recurring artist in their real signature look, as a cartoon,
# with no brand or team logos. Use it in a skit spec AFTER the cast is set up:
#     exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'iconic.py')).read())
# It replaces the cast entry of any of these names it finds in CAST, so all skits share one look per artist.


def _O(**kw):
    ex = {k: kw.pop(k) for k in ('tex', 'heels', 'hood', 'hood_up', 'acc', 'fit', 'vest', 'graphic') if k in kw}
    o = outfit(**kw)
    o.update({'tex': {}, 'acc': (), 'fit': 'baggy'})
    o.update(ex)
    return o


ICONIC = {
    # ---- West coast
    # Eazy-E: jheri curl, black cap with the old-english word, dark shades, buttoned-up flannel, black jeans, white sneakers
    'EAZY': (Person('#6b3e26', 'jheri', '#0d0907', facial='mustache', build=0.85, heritage='black'),
             _O(shirt='#2b2b2b', pants='#111111', shoes='#ffffff', hat=('cap_text', '#0d0d0d', 'Compton', '#ffffff'),
                tag='EAZY-E', sleeves='long', collar=True, acc=('shades',), tex={'shirt': 'flannel', 'pants': 'denim'})),
    # Ice Cube (N.W.A era): jheri curl, plain black-and-silver cap, black jacket, the scowl
    'CUBE': (Person('#5a3424', 'jheri', '#0d0907', build=1.1, heritage='black', brow=1.3),
             _O(shirt='#111111', jacket='#1d1d1d', pants='#1f2a44', shoes='#111111', hat=('cap', '#111111'),
                tag='ICE CUBE', tex={'jacket': 'satin', 'pants': 'denim'})),
    # Dr. Dre (N.W.A era): black cap, black tee, shades
    'DRE': (Person('#4f2c1d', 'short', '#0d0907', facial='goatee', build=1.2, heritage='black'),
            _O(shirt='#111111', pants='#1d1d1d', shoes='#ffffff', hat=('cap', '#111111'), tag='DR. DRE', acc=('shades',),
               tex={'pants': 'denim'})),
    # MC Ren: black cap, black jacket, goatee
    'REN': (Person('#4f2c1d', 'fade', '#0d0907', facial='goatee', build=1.05, heritage='black'),
            _O(shirt='#2b2b2b', jacket='#111111', pants='#111111', shoes='#ffffff', hat=('cap', '#111111'), tag='MC REN')),
    # Snoop Dogg (Doggystyle era): long braids, blue plaid flannel buttoned to the top, khakis, tall and slim
    'SNOOP': (Person('#6b3e26', 'braids_long', '#0d0907', facial='goatee', build=0.82, heritage='black'),
              _O(shirt='#1d4e89', pants='#c2a878', shoes='#ffffff', tag='SNOOP DOGG', sleeves='long', collar=True,
                 tex={'shirt': 'flannel'})),
    # Tupac: bandana tied in front, bald, gold hoops, white tee, gold chain, denim
    'TUPAC': (Person('#8a5a3b', 'bald', facial='goatee', lashes=True, earrings='hoop_gold', brow=1.25, eye='#2e1a0f',
                     heritage='black'),
              _O(shirt='#f5f5f5', pants='#2f4a72', shoes='#111111', chain='gold', pendant='TUPAC',
                 hat=('bandana_front', '#1d4ed8'), tex={'pants': 'denim'})),
    # ---- East coast
    # Biggie: colourful knit sweater, black kangol, shades, gold chain, big build
    'BIGGIE': (Person('#3b2219', 'buzz', '#0d0907', facial='mustache', build=1.95, heritage='black'),
               _O(shirt='#1d3557', pants='#1d1d1d', shoes='#111111', chain='gold', pendant='BIGGIE', sleeves='long',
                  hat=('kangol', '#111111'), acc=('shades',), tex={'shirt': 'coogi'})),
    # 50 Cent: vest over a white tee, black du-rag, silver chain, muscular
    'FIFTY': (Person('#4f2c1d', 'buzz', '#0d0907', facial='goatee', build=1.4, heritage='black'),
              _O(shirt='#f1faee', pants='#2b2d42', shoes='#ffffff', tag='50 CENT', chain='silver',
                 hat=('bandana', '#111111'), vest='#2b2d42', tex={'shirt': 'vest', 'pants': 'denim'})),
    # Eminem (Slim Shady era): bleached buzz, plain white tee, baggy jeans, silver chain
    'EM': (Person('#f1c27d', 'buzz', '#f3e9b5', build=1.0, heritage='white', eye='#3a6ea5'),
           _O(shirt='#ffffff', pants='#3d5a80', shoes='#ffffff', tag='EMINEM', chain='silver', tex={'pants': 'denim'})),
    # ---- Wu-Tang
    # RZA: shades, black hoodie, gold chain
    'RZA': (Person('#6b3e26', 'short', '#0d0907', facial='goatee', build=1.1, heritage='black'),
            _O(shirt='#111111', pants='#1f1f1f', shoes='#d4a373', tag='RZA', chain='gold', sleeves='long',
               acc=('shades',), tex={'shirt': 'hoodie'})),
    # Method Man: cornrows, grey hoodie, gold chain
    'METH': (Person('#6b3e26', 'cornrows', '#0d0907', build=1.15, heritage='black'),
             _O(shirt='#8d99ae', pants='#1f1f1f', shoes='#d4a373', tag='METHOD MAN', chain='gold', sleeves='long',
                tex={'shirt': 'hoodie'})),
    # Raekwon: goose-down jacket, kangol-free, beard
    'RAE': (Person('#6b3e26', 'short', '#0d0907', facial='beard', build=1.1, heritage='black'),
            _O(shirt='#3a3a3a', jacket='#1d3557', pants='#1f1f1f', shoes='#d4a373', tag='RAEKWON', chain='gold',
               tex={'jacket': 'satin'})),
    # Ghostface: velour robe look, big gold chain, mustache
    'GHOST': (Person('#3d2314', 'short', '#0d0907', facial='mustache', build=1.2, heritage='black'),
              _O(shirt='#ffcc00', jacket='#6a040f', pants='#1f1f1f', shoes='#d4a373', tag='GHOSTFACE', chain='gold',
                 sleeves='long', tex={'jacket': 'satin'})),
    # Ol' Dirty Bastard: wild braids, gold chain
    'ODB': (Person('#4f2c1d', 'braids_long', '#0d0907', facial='goatee', build=1.05, heritage='black'),
            _O(shirt='#2b2b2b', pants='#1f1f1f', shoes='#d4a373', tag="OL' DIRTY", chain='gold')),
}
# ---- more East coast
# Jay-Z (late 90s): navy fitted cap, oversized throwback-style jersey, gold chain, lanky
ICONIC['JAY'] = (Person('#5a3424', 'short', '#0d0907', build=1.0, heritage='black'),
                 _O(shirt='#c1121f', pants='#1d3557', shoes='#ffffff', hat=('cap', '#14213d'), jersey='4', chain='gold',
                    tag='JAY-Z', tex={'pants': 'denim'}))
# Beyonce: long honey-blonde waves, gold hoops, gold top, denim, heels
ICONIC['BEY'] = (Person('#a86b45', 'waves_long', '#c8a165', female=True, earrings='hoop_gold', heritage='black', build=0.95, curvy=True),
                 _O(shirt='#e9c46a', pants='#3d5a80', shoes='#c9a227', tag='BEYONCE', heels=True, chain='gold', fit='slim',
                    tex={'shirt': 'satin', 'pants': 'denim'}))
# Mobb Deep (Queensbridge): hoodies, bubble-goose jacket, beanie, wheat work boots
ICONIC['PRODIGY'] = (Person('#5a3424', 'short', '#0d0907', build=0.88, heritage='black'),
                     _O(shirt='#111111', jacket='#14213d', pants='#1f1f1f', shoes='#c9913d', tag='PRODIGY', chain='silver',
                        tex={'jacket': 'satin'}))
ICONIC['HAVOC'] = (Person('#4f2c1d', 'short', '#0d0907', facial='goatee', build=1.15, heritage='black'),
                   _O(shirt='#6c757d', pants='#1f1f1f', shoes='#c9913d', tag='HAVOC', sleeves='long', hat=('beanie', '#111111'),
                      tex={'shirt': 'hoodie'}))
# OutKast: Andre 3000 (platinum wig, white gloves, loud plaid pants), Big Boi (cornrows, red jersey, gold chain)
ICONIC['ANDRE'] = (Person('#5a3424', 'long', '#f3e5ab', build=0.92, heritage='black'),
                   _O(shirt='#ffffff', jacket='#f1faee', pants='#2a9d8f', shoes='#ffffff', tag='ANDRE 3000',
                      acc=('shades',), tex={'pants': 'plaid', 'jacket': 'wool'}))
ICONIC['BIGBOI'] = (Person('#4f2c1d', 'cornrows', '#0d0907', facial='goatee', build=1.05, heritage='black'),
                    _O(shirt='#c1121f', pants='#111111', shoes='#ffffff', jersey='ATL', chain='gold', tag='BIG BOI'))
# Bone Thugs-n-Harmony (Cleveland): long braids, flannels buttoned up
ICONIC['KRAYZIE'] = (Person('#5a3424', 'braids_long', '#0d0907', facial='goatee', build=0.95, heritage='black'),
                     _O(shirt='#6a040f', pants='#1f1f1f', shoes='#ffffff', tag='KRAYZIE BONE', sleeves='long', collar=True,
                        tex={'shirt': 'flannel'}))
ICONIC['LAYZIE'] = (Person('#4f2c1d', 'braids_long', '#0d0907', build=0.95, heritage='black'),
                    _O(shirt='#1d3557', pants='#1f1f1f', shoes='#ffffff', tag='LAYZIE BONE', sleeves='long', collar=True,
                       tex={'shirt': 'flannel'}))
# Puff Daddy (Bad Boy era): shiny metallic suit, shades, gold chain
ICONIC['PUFFY'] = (Person('#4f2c1d', 'fade', '#0d0907', facial='goatee', build=1.0, heritage='black'),
                   _O(shirt='#111111', jacket='#c0c4cc', pants='#c0c4cc', shoes='#111111', tag='PUFF DADDY', chain='gold',
                      acc=('shades',), tex={'jacket': 'satin'}))
# Cardi B (Bronx): long hot-pink waves, big gold hoops, red satin top, black pants, heels, curvy
ICONIC['CARDI'] = (Person('#c68642', 'waves_long', '#ff4d8d', female=True, earrings='hoop_gold', heritage='latino',
                          build=0.95, curvy=True),
                   _O(shirt='#d00000', pants='#111111', shoes='#d00000', tag='CARDI B', heels=True, chain='gold', fit='slim',
                      tex={'shirt': 'satin'}))
# Missy Elliott: the shiny black puffed-up suit, finger waves, wraparound shades
ICONIC['MISSY'] = (Person('#5a3424', 'waves', '#0d0907', female=True, earrings='hoop_gold', heritage='black', build=1.5),
                   _O(shirt='#111111', pants='#111111', shoes='#ffffff', tag='MISSY ELLIOTT', sleeves='long',
                      acc=('shades',), tex={'shirt': 'satin', 'pants': 'satin'}))
# ---- Dirty South (2026-12-05)
# Lil Jon (Atlanta, crunk era): shoulder-length dreads, dark wraparound shades, oversized black tee, big gold chain
ICONIC['LILJON'] = (Person('#5a3424', 'braids_long', '#0d0907', facial='goatee', build=1.05, heritage='black'),
                    _O(shirt='#111111', pants='#1f2a44', shoes='#ffffff', tag='LIL JON', chain='gold', pendant='CRUNK',
                       acc=('shades',), tex={'pants': 'denim'}))
# Ludacris (Atlanta, early 2000s): cornrows, oversized blue-and-orange throwback-style jersey, gold chain
ICONIC['LUDA'] = (Person('#4f2c1d', 'cornrows', '#0d0907', facial='goatee', build=1.05, heritage='black'),
                  _O(shirt='#1d4e89', pants='#111111', shoes='#ffffff', jersey='1', chain='gold', tag='LUDACRIS'))
# T.I. (Atlanta, King of the South era): low fade, crisp white tee, navy fitted cap, big iced-out chain, slim
ICONIC['TI'] = (Person('#5a3424', 'fade', '#0d0907', facial='goatee', build=0.85, heritage='black'),
                _O(shirt='#ffffff', pants='#3d5a80', shoes='#ffffff', hat=('cap', '#14213d'), chain='silver', tag='T.I.',
                   tex={'pants': 'denim'}))
# Bun B (UGK, Port Arthur/Houston): bald, full beard, black tee, heavy gold chain
ICONIC['BUNB'] = (Person('#4f2c1d', 'bald', facial='beard', build=1.25, heritage='black'),
                  _O(shirt='#111111', pants='#1f1f1f', shoes='#ffffff', chain='gold', pendant='UGK', tag='BUN B'))
# Pimp C (UGK): long fur coat, shades, gold chain, mustache
ICONIC['PIMPC'] = (Person('#6b3e26', 'short', '#0d0907', facial='mustache', build=1.1, heritage='black'),
                   _O(shirt='#6a040f', jacket='#c9a46a', pants='#111111', shoes='#c9a227', chain='gold', tag='PIMP C',
                      acc=('shades',), tex={'jacket': 'wool'}))
# Master P (New Orleans, 90s): camouflage fatigues, gold chain, low buzz
ICONIC['MASTERP'] = (Person('#3b2219', 'buzz', '#0d0907', facial='goatee', build=1.05, heritage='black'),
                     _O(shirt='#5b6b3a', pants='#5b6b3a', shoes='#c9913d', chain='gold', tag='MASTER P', sleeves='long',
                        tex={'shirt': 'camo', 'pants': 'camo'}))
# Lil Wayne (New Orleans, Carter era): long dreads, white tee, red bandana, slim and short
ICONIC['WAYNE'] = (Person('#6b3e26', 'braids_long', '#0d0907', build=0.75, heritage='black'),
                   _O(shirt='#ffffff', pants='#3d5a80', shoes='#c1121f', chain='gold', tag='LIL WAYNE',
                      hat=('bandana', '#c1121f'), tex={'pants': 'denim'}))
# real stature + frame: height from the artist's real height (1 + (inches-70) * 0.014), build = body width/weight
HEIGHT_IN = {'EAZY': 63.5, 'CUBE': 68, 'DRE': 73, 'REN': 70, 'SNOOP': 76, 'TUPAC': 69, 'BIGGIE': 75, 'FIFTY': 72, 'EM': 68, 'RZA': 71, 'METH': 72, 'RAE': 69, 'GHOST': 70, 'ODB': 69, 'JAY': 74, 'BEY': 67, 'PRODIGY': 65, 'HAVOC': 70, 'ANDRE': 71, 'BIGBOI': 67, 'KRAYZIE': 68, 'LAYZIE': 67, 'PUFFY': 70, 'CARDI': 63, 'MISSY': 63, 'LILJON': 69, 'LUDA': 68, 'TI': 68, 'BUNB': 70, 'PIMPC': 68, 'MASTERP': 70, 'WAYNE': 65}
BUILD = {'CUBE': 1.18, 'DRE': 1.25, 'SNOOP': 0.78, 'JAY': 0.92, 'PRODIGY': 0.82, 'ANDRE': 0.86, 'BIGBOI': 1.12, 'FIFTY': 1.45, 'TUPAC': 0.95, 'BUNB': 1.3, 'WAYNE': 0.72, 'TI': 0.84}
for _nm, _in in HEIGHT_IN.items():
    if _nm in ICONIC:
        ICONIC[_nm][0].height = round(1 + (_in - 70) * 0.014, 3)
for _nm, _bw in BUILD.items():
    if _nm in ICONIC:
        ICONIC[_nm][0].build = _bw
ICONIC['DRE_V'] = ICONIC['DRE']
exec(open('/home/user/gangstashorts/engine/iconic_top100.py').read())


def use_iconic(*names):
    """Add artists from the library to the cast (in their iconic look)."""
    for n in names:
        CAST[n] = ICONIC[n]
        globals()[n] = ICONIC[n][0]
        globals()['O_' + n] = ICONIC[n][1]
        if n not in ORDER:
            ORDER.append(n)

for _nm, (_p, _o) in ICONIC.items():
    if _nm in CAST:
        CAST[_nm] = (_p, _o)
        globals()[_nm] = _p
        globals()['O_' + _nm] = _o

# nicknames: what other characters CALL them when talking to them (rule 2026-12-05)
NICK = {'EM': 'Slim', 'SNOOP': 'Snoop', 'TUPAC': 'Pac', 'BIGGIE': 'Big', 'METH': 'Meth', 'GHOST': 'Ghost', 'RAE': 'Rae',
        'RZA': 'Rza', 'ODB': 'Dirty', 'ICET': 'T', 'CUBE': 'Cube', 'DRE': 'Dre', 'EAZY': 'Eazy', 'FIFTY': 'Fif', 'JAY': 'Hov',
        'NAS': 'Esco', 'ROSS': 'Rozay', 'FLAV': 'Flav', 'BUSTA': 'Busta', 'MISSY': 'Missy', 'CARDI': 'Cardi', 'PUFFY': 'Puff',
        'KANYE': 'Ye', 'DRAKE': 'Drizzy', 'KENDRICK': 'K-Dot', 'WAYNE': 'Weezy', 'LUDA': 'Luda', 'TI': 'Tip', 'NATEDOGG': 'Nate',
        'XZIBIT': 'X', 'PROOF': 'Proof', 'BIZARRE': 'Bizarre', 'KUNIVA': 'Kuniva', 'SWIFTY': 'Swift', 'DENAUN': 'Porter',
        'KRAYZIE': 'Krayzie', 'LAYZIE': 'Layzie', 'BIZZY': 'Bizzy', 'WISHBONE': 'Wish', 'FLESH': 'Flesh', 'ANDRE': 'Three Stacks',
        'BIGBOI': 'Big Boi', 'BEY': 'B', 'PRODIGY': 'P', 'HAVOC': 'Hav', 'ROYCE': 'Royce', 'NORE': 'Nore', 'LILJON': 'Jon',
        'BUNB': 'Bun', 'PIMPC': 'Pimp', 'MASTERP': 'P', 'DMX': 'X', 'LLCOOLJ': 'L', 'QUAVO': 'Quavo', 'MEGAN': 'Meg',
        'NICKI': 'Nicki', 'LILKIM': 'Kim', 'GAME': 'Game', 'COMMON': 'Com', 'MOSDEF': 'Mos', 'PLATINUM': 'Platinum'}

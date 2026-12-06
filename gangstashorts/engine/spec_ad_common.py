# Anding TV (Tagalog) overrides, applied after the English spec_mmN.py
_TL_TITLES = {'THE MANSION PARTY': 'ANG MANSION PARTY', 'LIGHTS OUT': 'BROWNOUT!', 'THE DETECTIVE': 'ANG DETECTIVE',
              'THE INTERROGATION': 'ANG IMBESTIGASYON', 'SUSPECT #2': 'SUSPEK #2', 'THE BODY': 'ANG BANGKAY',
              'THE POOL HOUSE': 'ANG POOL HOUSE', 'PLOT TWIST': 'PLOT TWIST', 'CASE CLOSED': 'CASE CLOSED'}
for _G in GROUPS:
    if _G.get('title') in _TL_TITLES:
        _G['title'] = _TL_TITLES[_G['title']]


def _tl_vision(d):
    return {k: (v[0], d.get(v[1], v[1])) for k, v in d.items()} if False else d

# ANDINGTV Filipino cast (2026-12-05). Cartoon caricatures for fictional parody skits.
# Real public figures are drawn in their well-known public look, respectfully, never as the culprit.
# ANDING (the user, cameo in every video) and his wife are drawn from the user's own reference photos.
import engine as _E

Person = _E.Person


def _O(**kw):
    ex = {k: kw.pop(k) for k in ('tex', 'heels', 'hood', 'hood_up', 'acc', 'fit', 'vest', 'graphic') if k in kw}
    o = _E.outfit(**kw)
    o.update({'tex': {}, 'acc': (), 'fit': 'baggy'})
    o.update(ex)
    return o

_E.HERITAGE.setdefault('filipino', (1.12, 1.08, 0.86, 0.9))
FIL = 'filipino'

PINOY = {
    # ANDING (user) - Mindoro. Brown patterned cap, thin metal glasses, maroon tee, wireless earbud.
    'ANDING': (Person('#a8744f', 'short', '#151010', glasses=True, heritage=FIL, build=1.0),
               _O(shirt='#6d1a2a', pants='#2b2b2b', shoes='#f1f1f1', hat=('cap', '#6b4a2f'), tag='ANDING')),
    # Anding's wife - long dark hair with bangs, black long-sleeve top, gold necklace, red lips.
    'SHI': (Person('#e7b892', 'long_bangs', '#1f140e', female=True, lashes=True, earrings='stud_gold',
                     lips='#b23a48', heritage=FIL, build=0.92),
              _O(shirt='#141414', pants='#141414', shoes='#141414', sleeves='long', fit='slim',
                 tag='SHI')),
    # KUYA ELGIN (user's friend, drawn from the user's reference photo, 2026-12-06): from Mountain Province; speaks ONLY Ilocano.
    # Anding calls him "Kuya Elgin"; Elgin calls Anding "Andro". Maroon cap over messy dark hair, thin mustache,
    # slim build, light-blue tank top with a retro sunset-palm print, black crossbody bag strap.
    'ELGIN': (Person('#a5704c', 'waves', '#141010', facial='thin_mustache', heritage=FIL, build=0.9, height=1.04),
              _O(shirt='#8fd3e8', pants='#3b3f45', shoes='#2b2b2b', sleeves='tank', hat=('cap_text', '#7a1f2b', 'MT. PROVINCE', '#ffffff', 'Sans'),
                 graphic='palm', acc=('crossbody',), fit='slim', tag='KUYA ELGIN')),
    # VINCENT (user's friend, drawn from the user's reference photo, 2026-12-06): seafarer from Pampanga; speaks ONLY
    # Kapampangan, thick Kapampangan accent. Short military crew cut, slim build, white maritime dress uniform
    # (high collar, gold buttons, CAPTAIN epaulettes: black boards with 4 gold bars), white peaked officer cap with gold badge.
    'VINCENT': (Person('#a8724c', 'buzz', '#121010', heritage=FIL, build=0.88, height=1.03),
                _O(shirt='#f4f6fb', pants='#f4f6fb', shoes='#111111', sleeves='long', collar=True,
                   hat=('police', '#ffffff'), fit='slim', acc=('epaulette_captain', 'gold_buttons'), tag='VINCENT')),
    # MAMA (user's mother, drawn from the user's reference photo, 2026-12-10): from Davao, heavy Davao Visayan accent;
    # calls ANDING and SHI "Nak". Short dark wavy bob, warm smile, olive-green short-sleeve top, black wide-leg pants,
    # black sneakers with white soles. Respectful, loving cartoon only; tag 'MAMA LIZA' (user, 2026-12-10).
    'MAMA': (Person('#b98057', 'wavy_bob', '#1a1210', female=True, heritage=FIL, build=1.02, age=1, height=0.95),
             _O(shirt='#4f4a2c', pants='#141414', shoes='#141414', fit='baggy', tag='MAMA LIZA')),
    # President Bongbong Marcos - neat side-parted black hair, barong Tagalog, Ilocos abel-weave sash pin.
    'BBM': (Person('#d2a37c', 'sidepart', '#16110d', heritage=FIL, build=1.0),
            _O(shirt='#f4ecd8', pants='#1b1b1b', shoes='#111111', sleeves='long', collar=True,
               tex={'shirt': 'barong'}, tag='PBBM')),
    # VP Sara Duterte - short cropped hair, dark polo, Davao (durian prop in scenes).
    'SARA': (Person('#c8956b', 'pixie', '#121010', female=True, earrings='stud_gold', heritage=FIL, build=1.0),
             _O(shirt='#2f3e46', pants='#1b1b1b', shoes='#111111', collar=True, tag='VP SARA')),
    # Manny Pacquiao - short hair, thin mustache, red boxing gloves, blue-red satin ring jacket.
    'PACMAN': (Person('#9c6644', 'short', '#121010', facial='mustache', heritage=FIL, build=0.95),
               _O(shirt='#ffffff', jacket='#1d3557', pants='#c1121f', shoes='#ffffff', gloves='#d62828',
                  tex={'jacket': 'satin'}, tag='MANNY')),
    # --- Pinoy celebrities (top-20 roster, 2026-12-05). Cartoon caricatures, respectful, never the culprit. ---
    # Coco Martin as his iconic cop Cardo Dalisay: dark cap, navy jacket, stubble goatee.
    'COCO': (Person('#b07a55', 'short', '#141010', facial='goatee', heritage=FIL, build=1.05),
             _O(shirt='#e9ecef', jacket='#1b263b', pants='#2b2d42', shoes='#111111', hat=('cap', '#14213d'),
                tag='COCO (CARDO)')),
    # Vice Ganda: comedy queen - hot-pink satin blazer, bold lashes and lips, gold earrings.
    'VICE': (Person('#d9a77f', 'sidepart', '#3b2414', lashes=True, lips='#c9184a', earrings='stud_gold', heritage=FIL, build=0.95),
             _O(shirt='#ffbe0b', jacket='#ff006e', pants='#111111', shoes='#111111', tex={'jacket': 'satin'}, tag='VICE GANDA')),
    # Kim Chiu: Chinita Princess from Cebu - long straight hair, pink dress.
    'KIM': (Person('#f2cba5', 'long', '#120c0a', female=True, lashes=True, earrings='stud_gold', lips='#e5989b', heritage=FIL, build=0.9),
            _O(shirt='#ffafcc', dress='#ffafcc', pants='#ffafcc', shoes='#ffffff', fit='slim', tag='KIM CHIU')),
    # Mikee Quintos: PBB Collab 3.0 housemate - iconic short pixie hair, purple top, PBB lanyard.
    'MIKEE': (Person('#e8b48e', 'pixie', '#2a1a12', female=True, lashes=True, earrings='hoop_gold', lips='#d6336c', heritage=FIL, build=0.9),
              _O(shirt='#7b2cbf', pants='#1b1b1b', shoes='#ffffff', chain='silver', pendant='PBB', fit='slim', tag='MIKEE (PBB)')),
    # Jeo Ong: PBB Collab 3.0 housemate, 'Adventure Boy-Next-Door ng Palawan' - young, signature bandana tied on his head, white tee, PBB lanyard.
    'JEO': (Person('#c08a62', 'short', '#151010', heritage=FIL, build=0.92),
            _O(shirt='#f8f9fa', pants='#6b705c', shoes='#ffffff', chain='silver', pendant='PBB', hat=('bandana_front', '#111111'), tag='JEO (PBB)')),
    # --- FICTIONAL characters for 'Ang White Lady ng Balete Drive' (not real people) ---
    # Madam Estrella: flashy fictional real-estate agent - big curly hair, red blazer, pearls. The culprit.
    'ESTRELLA': (Person('#e0b08a', 'waves_long', '#3a1f14', female=True, lashes=True, earrings='hoop_gold', lips='#9d0208', heritage=FIL, build=0.95),
                 _O(shirt='#fff1e6', jacket='#c1121f', pants='#111111', shoes='#111111', chain='gold',
                    tex={'jacket': 'satin'}, fit='slim', tag='MADAM ESTRELLA')),
    # Estrella in her fake ghost costume: long black wig, pale make-up, white gown.
    'WHITELADY': (Person('#efe9e4', 'long', '#050505', female=True, lashes=True, lips='#8d99ae', heritage=FIL, build=0.95),
                  _O(shirt='#f8f9fa', dress='#f8f9fa', pants='#f8f9fa', shoes='#f8f9fa', sleeves='long', fit='slim', tag='???')),
    # Mang Tonyo: fictional old caretaker - white hair, mustache, faded polo. Red herring.
    'TONYO': (Person('#9c6644', 'gray_short', '#d9d9d9', facial='mustache', beard_color='#d9d9d9', age=1, heritage=FIL, build=0.9),
              _O(shirt='#8d6e52', pants='#3d3d3d', shoes='#4a3728', collar=True, tag='MANG TONYO')),
}
try:
    ICONIC.update(PINOY)  # when exec'd inside a spec
except NameError:
    pass

# Vincent's seaman dress uniform is a uniform: weather wardrobe and pastel palettes never change it (2026-12-06)
PINOY['VINCENT'][1]['uniform'] = True

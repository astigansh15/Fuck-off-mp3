# MASTER PROMPT — copy everything below into your next project

Paste this whole file as the first message of a new session (same channel), or swap the channel-specific names (gangstashorts, accounts, hubs, Wu-Tang examples) for a new channel. Keep the priority order, checklist and newest-rule-wins habit. Earlier generic template: rules_archive/NEXT_PROJECT_PROMPT_pre_super_2026-12-04.md

---

# gangstashorts — SUPER RULES (one source of truth)
Version: SUPER v1 · 4 Dec 2026. All rules from 26 Nov – 4 Dec 2026 merged. Where a later rule replaced an earlier one, only the newest is here. The old files are in `rules_archive/*_pre_super_2026-12-04.md`. Section 14 lists what was retired.

**How to use this file:**
- Read section 0 first.
- Run through the checklist in section 12 before any video goes out.
- When the user adds a rule:
  1. Put it in the matching section here (not at the bottom).
  2. Add a dated line to RULES_ADDENDUM.md.
  3. Mirror the change in NEXT_PROJECT_PROMPT.md.

---

- ICONIC LIBRARY = TOP 100 US rappers + groups (engine/iconic.py + engine/iconic_top100.py; groups split into members, e.g. RUN/DMC/JMJ, CHUCKD/FLAV, QUAVO/OFFSET/TAKEOFF). Every skit uses use_iconic(...) for any of them; real heights; camo texture added. Also ALL of Bone Thugs-n-Harmony (KRAYZIE LAYZIE BIZZY WISHBONE FLESH), ALL of D12 (EM PROOF BIZARRE KUNIVA SWIFTY DENAUN=Mr. Porter BUGZ), ROYCE, XZIBIT, NORE, NATEDOGG.

## 0. PRIORITY ORDER (when two rules clash, the higher one wins)
1. **Safety and truth.** Verified facts only. Say "allegedly" for disputed claims, and use court records for crime topics. No real likeness, logos or voice clones. Never sexualize anyone or glamorize drugs or violence.
2. **The user's newest instruction.** It beats anything written here.
3. **#1 goal: audience retention.** Every choice of voice, speed, length, cuts and visuals is judged by "does it keep people watching?"
4. Format and style rules (sections 2–8).
5. Posting and admin (sections 9–11).

### Viral story formula (every video and skit)
- **Skits are ALWAYS a 3-part series, each part 60-65 seconds** (hook + story + CTA + 3.6 s ending). Write all 3 parts' scripts up front; Parts 1 and 2 end on a cliffhanger open loop into the next part, Part 3 ends with 'THE END'. Badge shows 'PART n/3'.
- **REGULAR CAST (user, 2026-12-05): every skit always includes Wu-Tang Clan members AND Eminem as regular, speaking characters** (at least 2 Wu members, e.g. Method Man, Raekwon, Ghostface, RZA, ODB, plus Eminem, with Detroit slang), alongside the skit's other artists, in every genre.
- **ODB IS A REGULAR (user, 2026-12-05): Ol' Dirty Bastard ("Dirty") appears in every skit**, on top of the 2+ Wu members and Eminem. He gets lines in new skits; where the voices are already recorded he is at least on screen in every scene.
- **REAL SCALE + WEATHER (user, 2026-12-05):** sets are built at real object-to-human scale (`ppm(y)` pixels per metre: 1.8 m person, 2.1 m doors, 3 m windows, 4.8 m cars, 2.4 m shelves). Characters stay a size where the background is still readable (H_FRONT 380). **Every scene has weather** (rain, storm with lightning + thunder, snow, fog, clear night or sunny) that shows in the windows, the sky or the air.
- **ACTION VARIETY (user, 2026-12-05): skits use real actions and places, not only standing.** Use the matching variants for the story (`engine/skit_kit.py`, per group `G['pose']`):
  - **every action is drawn correctly (user, 2026-12-05):** riders sit on the seat leaning toward the bars with BOTH hands on the grips, feet on the pegs or pedals; drivers hold the steering wheel with both hands; seated people rest their hands on the desk or bench; props sit in the hand that holds them; the judge's free hand lies on the bench while the other swings the gavel (engine `REACH` two-bone IK, `grip()` in skit_kit.py)
  - rides: motorcycle, bicycle, skateboard, speedboat; cars: lowrider (hydraulic hop), sports, sedan, convertible, limo, SUV, classic, police car (lights + siren)
  - holding: a pistol (posed or aimed, never fired at anyone; gold option), cash fan or stack, champagne, trophy, briefcase, chain, album, cup, book, bat, basketball, keys, contract, mic, gavel
  - sitting: office desk, couch, throne, barber chair, stool, church pew, private-jet seat, interview table, news desk, studio console
  - court: judge at the raised bench with gavel, witness stand, jury box, counsel table, bailiff
  - sets: office, courtroom, interrogation room, jail cell (bars), studio, barbershop, club, hospital, city street at night, highway, marina, private jet, record store, church, rooftop helipad, plus the mansion, study and pool
  - outfits: judge robe, lawyer suit, prison jumpsuit, doctor coat, biker leather, news anchor, preacher robe, bailiff
- **ALBUM DESIGN (user, 2026-12-05):** albums are designed covers, not plain squares: portrait, graffiti, minimal, chrome, gold, neon, retro, street or split style, with a colour logo, title bar, EXPLICIT tag and a gloss shine. Formats: vinyl sleeve with a spinning record, cassette, CD case, magazine cover, billboard, poster, merch tee, platinum/gold plaque, album wall. All original art; no real covers or logos.
- **COLOUR LOGOS + TEXT (user, 2026-12-05):** titles, signs and logos use coloured lettering (`color_logo`: gold, chrome, fire, ice, neon, candy, blood, money, graffiti, platinum) with an outline, 3D extrude, shadow and a moving glint; neon signs flicker; graffiti tags drip.
- **SOUND EFFECTS (user, 2026-12-05): every skit has SFX**, placed automatically from the scene (`sfx_cues()`): rain bed and thunder on every lightning flash, set ambience (courtroom murmur, club crowd, street traffic, studio vinyl, hospital beep, police radio), engines for rides and cars, hydraulics, siren, gun slide rack, gavel, cash, cork pop, glass clink, chime. Hand-placed extras go in `G['sfx']` or `SFX`. All synthesized in `engine/sfx.py` (no samples).
- **TAGALOG VERSIONS / ANDING TV (user, 2026-12-05):** Tagalog skits for the page Anding Gutierrez (Anding TV) use the same hip hop cast speaking Tagalog street slang (lodi, datung, anda, dehins, tol, pare). Each part is under 2 min, with captions and on-screen text in Tagalog, and the border reads ANDINGTV. **Accent by the artist's US region:** SOUTH artists (Atlanta, Houston, Miami, New Orleans, Memphis, Virginia...) = CEBUANO/Bisaya accent (jud, uy, bai, ba). NORTH = BULACAN accent (ini, ika nga, aba). EAST (New York, NJ, Philly, Boston) = BATANGAS accent (ala eh, ga, ire, dine). WEST (LA, Compton, Oakland, Hollywood) = BULACAN accent. MID (Midwest: Detroit, Chicago, St. Louis) = plain standard Tagalog, no accent.
- KEYWORD "ANDINGTV": when the user says "andingtv", the video is ONLY for the Anding TV Facebook Reels page. Brand text = 'ANDINGTV' (render with BRAND='ANDINGTV'). Tagalog with the regional accent map. Do NOT post it to gangstashorts TikTok/YouTube/Facebook. Deliver a 1-click ZIP package (MP4s + vertical 1080x1920 cover JPGs + captions/hashtags TXT) for the user to post on FB Reels, unless the Anding page is connected and they ask to schedule.
- ANDINGTV ACCENTS (user, 2026-12-05): never mix accents. Each character speaks ONLY their own accent and uses only that accent's words and terms of address. Thick BATANGAS belongs to ANDING (ala eh, ga, ire, dine; calls people "Ka ___"). CEBUANO (jud, uy, ba, kaayo, lagi; address "Day" to a woman, "Bay/Dong" to a man): VP Sara (thick), Anding's wife SHI (thick), Manny Pacquiao, Rick Ross, Missy. ILOKANO (wen, saan, ket, adda, kasla, apo, naimbag a rabii; address "Lakay", "Manong/Manang"): PBBM (thick). ILONGGO/Hiligaynon (gid, abi, ambot, indi, diin; address "Toto" to a man, "Inday" to a woman): Cardi. BULACAN (ini, ika nga, aba): Ice-T, Platinum. Everyone else: plain Manila Tagalog, no accent.
- ANDINGTV REGULARS: PBBM (barong Tagalog, neat side part, Ilocos culture: empanada, bagnet, abel cloth) and VP Sara (short cropped hair, Davao culture: durian) are regular characters; Manny Pacquiao (gloves, satin ring jacket, GenSan, boxing/videoke). Each real person keeps their iconic public look and home-region culture, drawn respectfully; never the culprit, never defamatory, no real controversies stated as fact.
- ANDINGTV CAST + SETS (user, 2026-12-05): NO rappers in ANDINGTV skits. Cast = today's most famous FILIPINOS (showbiz, PBB, vloggers, sports) + PBBM, VP Sara, Manny, ANDING & SHI cameo. Pinoy celebs drawn respectfully in their iconic look; NEVER the culprit; nothing defamatory; no rumors (pregnancy, affairs, legal cases) as jokes; voices never imitate them. The culprit is always a fictional character (e.g. MR. PLATINUM). Settings = famous Philippine places (Boracay, Malacanang, MOA, Tagaytay/Taal, Intramuros, Baguio, BGC, Vigan, Chocolate Hills, Puerto Galera...), drawn with their landmark. Current top-20 roster lives in anding/PINOY_TOP20.md (refresh it with a web search each new project).
- GAY LINGO (user, 2026-12-05): gay characters speak Filipino gay lingo / swardspeak (e.g. charot, keri, nakakaloka, jusko day, bes, beki, bet, wit/wiz, tegi, chika, jowa, shala, ganern, chaka, Julie (alam)). Use it ONLY for characters who are publicly, openly gay (e.g. Vice Ganda) or fictional characters written as gay - never assign a sexual orientation to a real person who has not said it publicly. Celebrate it, never mock it; no slurs. Same rule as accents: only that character speaks it. SLANG card region = "GAY LINGO".
- ANDINGTV STORY VARIETY (user, 2026-12-05): every new mystery/skit must be a DIFFERENT story: new form, crime, twist, clue and culprit type, based on classic mystery story forms (never copying one specific book/film). Check and update anding/MYSTERY_PLOTS.md (used log + bank) before writing.
- ANDINGTV DELIVERY (user, 2026-12-05): do NOT zip. Send each file directly (MP4s, cover JPGs, CAPTIONS.txt) with SendUserFile, one card per file.
- MIKEE/JEO LOOK (user, 2026-12-05): Mikee Quintos is drawn with her iconic short PIXIE hair; Jeo Ong always wears his famous BLACK paisley-print BANDANA tied on his head.
- ANDINGTV PETS (user, 2026-12-05): the user's pets appear at random in every ANDINGTV video, with name tags, sometimes interacting with characters: 3 light-tricolor Shih Tzus with NO black spots (DONG, JURIES, POMPOM) and 3 cats (ACE black, GINGER orange tiger, ALFIE white). Code: engine/pets.py (exec in the spec common file; PET_SEED per part).
- ANDING CALLS SHI "BABE" (user, 2026-12-05): whenever ANDING talks to his wife SHI, he addresses her as "Babe" (she still calls him "ANDENG"). Use it naturally in his lines to her (e.g. "Di ba, Babe?", "Eh Babe, ...").
- ANDINGTV BILINGUAL DOCUMENTARY FORMAT (user, 2026-12-05): ANDING explains in Tagalog (thick Batangas), SHI translates line-by-line into Davao Cebuano/Bisaya, alternating; documentary tone with light humor; ~1:50-1:59 single video; the 6 pets appear randomly; set at a real PH landmark (e.g. Bankerohan Public Market, Davao City).
- NO POSTING (user, 2026-12-05): "in the next production dont post anything yet" / "stop posting for a while". This REPLACES the old "no need to ask permission to post". Do NOT post, schedule or publish anything to any channel (gangstashorts TikTok/YouTube/FB or ANDINGTV) until the user explicitly says to post again. Deliver finished files with SendUserFile only. Posts ALREADY scheduled in vidIQ before this rule stay as they are (user: "ignore the command of canceling posting") - do not cancel them.
- CUTER + BIGGER HOSTS (user, 2026-12-05): "make the character more cute and a little bigger". Render ANDINGTV with HEAD=2.8 BLUSH=0.38 env vars and set H_FRONT = 430 in the spec (bigger heads, rosy cheeks, ~13% taller).
- ANDINGTV POSTING DESTINATION (user, 2026-12-06): ANDINGTV videos are posted ONLY as Facebook Reels on the ANDINGTV FB page (vidIQ FACEBOOK_PAGES 1453561337847622). Never post ANDINGTV content to TikTok, YouTube, gangstashorts, or any other account/platform.
- KUYA ELGIN (user, 2026-12-06): new ANDINGTV character ELGIN (pinoy_cast 'ELGIN'), from MOUNTAIN PROVINCE (Cordillera). Speaks ONLY Ilocano (user, 2026-12-06: no Kankanaey or any other language); guide for Northern Luzon / Cordillera episodes. ANDING always addresses him as "Kuya Elgin"; ELGIN always addresses ANDING as "Andro" (not Anding). Real friend of the user, drawn from the user's reference photo: maroon baseball cap (lettered 'MT. PROVINCE'), messy dark hair, thin pencil mustache, slim build, light-blue tank top with retro sunset-palm print, black crossbody bag strap, tag 'KUYA ELGIN'. Respectful cartoon only; never the culprit; no surname on screen. Ilocano lines get Tagalog captions.
- ANDING + KUYA ELGIN DUO (user, 2026-12-06, TEMPORARY until the user says otherwise): new ANDINGTV videos feature ONLY ANDING and KUYA ELGIN as hosts. SHI is paused (do not include her) until the user brings her back. Format (order matters): KUYA ELGIN explains FIRST in Ilocano ONLY (Tagalog captions), THEN ANDING follows in Tagalog (thick Batangas accent) explaining/translating it for viewers; Anding says "Kuya Elgin", Elgin says "Andro". Pets still appear at random. Still ANDINGTV FB Reels only, and no posting until the user says so.
- WHAT EACH CHARACTER CALLS ANDING (user, 2026-12-06), per character, never mixed: SHI calls him "ANDENG"; KUYA ELGIN calls him "ANDRO". Narration/captions/tags keep "ANDING". And ANDING calls SHI "Babe", and calls ELGIN "Kuya Elgin". Check every line of every script against this before TTS.
- VIVID BUBBLE GRAPHICS (user, 2026-12-06): the thought-bubble / vision-board graphics must be vivid and detailed, not flat: rich multi-stop gradients, light (sun rays, glows, light shafts), depth layers (far ridges, mist, foreground pines), textures (rock cracks, wood grain, moss), small animated life (birds, smoke, dust, sparks, rising lights), and clear outlined titles that never overlap the red tag or icons.
- ALWAYS A THUMBNAIL (user, 2026-12-06): every ANDINGTV production ALWAYS ships with a ready thumbnail/cover (<Topic>_cover.jpg via engine/fb_thumb.py: bold title + DOKUMENTARYO tag + hosts, 1080x1920), saved in the topic's FB_Reels folder and sent to the user as its own file together with the video and CAPTION.txt, without being asked.
- **MYTH-VS-TRUTH HOOK IS BACK (user, 2026-12-06):** YouTube data showed all 5 top gangstashorts videos were myth-busting ("Dr. Dre Didn't Discover Eminem", "The N.W.A Myth"...). Default for new gangstashorts stories: the TITLE states the myth being busted and the first 3 seconds say it ("Everyone thinks Dre found Eminem. He didn't."), then the artist tells the real story in the normal first-person style (visuals, uncut voice, mascot ending unchanged). Target 35-54 US fans: 90s/2000s legends. Number them as a series ("Hip-Hop Myths #N") with a next-part teaser. Test 2 weeks vs regular stories, compare views and "viewed vs swiped away".
- **POSTING FREQUENCY (user, 2026-12-06):** never stack posts. Max per day: YouTube Shorts 1 (8-11 AM PH = 7-10 PM US Eastern), TikTok 1-2 (8-11 AM and 8-10 PM PH), FB gangstashorts 1, ANDINGTV FB Reels 1 (8 PM). Same time every day. Too many uploads got the YouTube channel upload-limited.
- **PLATFORMS SPLIT (user, 2026-12-06):** gangstashorts posts go ONLY to TikTok and YouTube. NO Facebook for gangstashorts anymore. Facebook is ONLY for ANDINGTV (FB Reels, page 1453561337847622).
- VINCENT (user, 2026-12-06): new ANDINGTV cast member, the user's friend, drawn from the user's reference photo (pinoy_cast.py key VINCENT). Seafarer (seaman) from Pampanga. Speaks ONLY Kapampangan with a thick Kapampangan accent and slang (Speko voice Achird, fil-PH, bouncy sing-song Kapampangan intonation; original voice, never a clone of the real Vincent). Look: short crew cut, slim, white maritime-cadet dress uniform, white peaked officer cap. Always respectful; never the butt of a cruel joke or the culprit. Get Vincent's OK before posting him. CONSENT: the user confirmed on 2026-12-06 that Vincent agreed to appear in ANDINGTV videos (posting each video still needs the user's go-ahead).
- ANDINGTV RETENTION (user's FB insights, 2026-12-06: ~2/3 of viewers swiped in the first 3 s, retention ~0 by 0:45, only 2 one-minute views): ANDINGTV reels open on the single most shocking fact in the first second (spoken + drawn), intros max ~7 s, structure as a countdown with the best fact saved for #1 and open-loop teasers, short punchy lines (atempo ~1.12), target ~60 s (never ~2 min), end with a direct comment question tied to the hook.
- GESTURES + BODY LANGUAGE (user, 2026-12-06; engine: scenes_wuskit gesture_at/_auto_gestures/HANDOFF, engine.py poses think/big_v/present): while explaining, characters gesture with the WHOLE body, chosen from the words: THINKING/asking ("balu mu", "alam mo ba", hmm) = hand on the chin, eyes looking up, other arm folded, FOOT TAPPING; BIG words (higante, malaki, libo-libo, grabe, capital, number one, giant, huge) = both arms thrown up in a wide V with a little hop; occasionally PRESENT = open palm raised toward the speech bubble / board, facing the audience, weight on one leg; questions = shrug; proud lines = hands on hips. Specs can override per line with GESTURE = {line: [(from, to, kind)]}. HAND-OFFS: sometimes the non-speaking character steps in and hands the explainer a sample of what he is talking about (food, fish, parol...) via HANDOFF = {line: (giver, prop, frac)}; the explainer then holds it up to the audience. Nobody ever blocks another character's face (giver stops >=230 px centre to centre).
- CUTE HANDS (user, 2026-12-06): in the big-head chibi style, hands are drawn ~1.4x bigger for cuteness (HAND env). Bare skin hands, no copied cartoon-mascot gloves or likeness.
- BODY TYPES (user, 2026-12-06): bodies follow each character's build/BMI: Person(muscle=, belly=, bust=, hips=) 0..1; unset values come from build (build > 1.15 = belly) and female/curvy (bust, hips). Muscle = wider shoulders, thicker arms, pec lines; belly = rounder waist with a belly curve; women can have fuller bust/hips. Always clothed, modest, never sexualised, never a joke about anyone's body.
- ACCESSORIES VISIBLE (user, 2026-12-06): accessories must read on a phone: big wristwatch (strap + chunky case + white face with hands; O watch=True or a '#hex' colour), thick linked necklace chain with outline + glint (bigger pendant), arm band on the upper arm (acc 'armband', colour O armband_c), and glasses ALWAYS have temple arms back to the ears: sunglasses (acc 'shades') and prescription glasses (Person glasses=True or a '#hex' frame colour, light lens tint).
- WARDROBE BY WEATHER (user, 2026-12-06): every kind of clothing is available and is picked to fit the weather/place. Keys on the outfit: shorts, skirt, dress, sundress, tank, hoodie, jacket, coat, puffer, raincoat (hood up), scarf, swim (beach only; women get a modest two-piece top + swim shorts or a sundress). Scenes auto-dress with G['wardrobe'] = beach | hot | rain | cold | formal | none; otherwise snow sets -> cold, beach/resort/pool sets -> beach, and a scene that explicitly asks for rain/storm weather -> raincoat + rubber boots. Uniforms (O['uniform']) never change. Swimwear for adults only, always modest, never sexualised.
- FOOTWEAR (user, 2026-12-06): O['footwear'] = sneakers | flipflops | sandals | boots_rubber | boots_leather | leather (dress shoes) | heels. Rubber boots take the raincoat colour (else green); leather is brown; O['foot_c'] overrides. Match the footwear to the outfit and weather (flip-flops at the beach, rubber boots in rain, leather boots in cold, leather shoes when formal).
- HEADGEAR (user, 2026-12-06): O['hat'] = (kind, colour[, accent]). Kinds: cap/baseball/snapback, cap_text, cap_back, cap_tilt, trucker, visor, beanie, beanie_pom, beret, bucket, fedora, kangol, flatcap, bowler, top_hat, cowboy, sunhat, salakot, safari, hardhat, helmet, chef_hat, gradcap, sailor, police, santa, party, headband, earmuffs, bandana, bandana_front, headwrap, hijab, turban. Pick what fits the character, job, weather and season (salakot for farm/fiesta scenes, hardhat on site, santa hat in December). Generic designs only: no team, brand or school logos. Hijab/turban/headwrap drawn respectfully, never as a joke.
- HAIRSTYLES (user, 2026-12-06): every hairstyle is available via P.hair. Classic: bald short fade gray_short buzz edgeup waves cornrows curly afro jheri sidepart pixie bun ponytail long long_bangs long_sidepart waves_long locs braids_long. Men/unisex: crew_cut caesar undercut pompadour quiff mohawk faux_hawk slick_back curtains spiky twists flat_top high_top curly_top comb_over bowl_cut receding man_bun top_knot mullet locs_up wolf_cut. Women/unisex: bob bob_bangs wavy_bob lob long_middle half_up hime shag curly_long pigtails two_braids side_braid high_ponytail space_buns afro_puffs bantu_knots messy_bun beehive finger_waves curtain_bangs_long. Pick the style that fits each character's age, culture, era and personality; real artists keep their researched signature hair. Natural/Black hairstyles drawn with care, never as a joke.
- FONTS (user, 2026-12-06): 129 readable English (Latin) fonts are installed (free OFL/Apache Google Fonts, safe for monetized videos), listed by category in engine/fonts_catalog.py: sans (captions, bubbles), condensed (titles that must fit), serif (history, formal), display (titles, hooks), handwritten (short notes and signs only), mono (data). Readability on a phone comes first: captions and bubbles always use a clear sans or condensed font; use PAIRS for a title + body pairing; never a decorative font for long text.
- PASTELS (user, 2026-12-06): every kind of pastel colour and combination is available in engine/pastels.py: 61 named pastels in 9 families (pink, red, orange, yellow, green, teal, blue, purple, neutral) and 28 combos (cotton candy, unicorn, rainbow pastel, sunset sherbet, macaron box, y2k, sakura, sea glass, boho neutral, monochromes, plus Pinoy ones: ube halaya, halo-halo, buko pandan, mango float). Use them for outfits, sets, bubbles and thumbnails. A scene goes pastel with G['palette'] = 'pastel' (each character gets a consistent combo) or a combo name; a spec can set PALETTE for the whole video. Uniforms and real artists' signature looks are never recoloured. Text on a pastel is always dark ink (pastels.ink_for), never white.
- NEW FEATURES ARE THE DEFAULT EVERYWHERE (user, 2026-12-06, "apply it to all"): in every NEW video on both channels, use all of today's additions by default: weather wardrobe, every kind of footwear, headgear, hairstyles, the readable font library and pastels. Pastel outfits are ON by default (PALETTE = 'pastel'; a spec sets PALETTE = 'none' to turn them off) for the user (ANDING), his wife (SHI), friends (ELGIN) and fictional characters (ESTRELLA, TONYO, any name in a spec's PASTEL_CAST or with O['fictional']=True). NEVER recoloured: real public figures and real artists (they keep their researched looks), uniforms (VINCENT's seaman uniform is marked uniform), costumes that are part of the plot (WHITELADY). Crowds draw from all hairstyles, wider headgear and footwear, and ~45% pastel outfits. Videos already made are not re-rendered unless the user asks.
- FACE SHAPES (user, 2026-12-06): every human face shape is available as Person(face_shape=...): oval (default), round, square, rectangle, oblong, long, heart, inverted_triangle, diamond, triangle (pear), baby. It changes the head outline (jaw, cheeks, chin). Give characters different face shapes so a cast is easy to tell apart; real public figures keep the shape closest to their researched look.
- LIPS (user, 2026-12-06): every kind of lips is available: Person(lip_style=...) natural, thin, full, heart, bow (deep cupid's bow), wide, small, pouty, round, top_heavy, bottom_heavy; lip_finish = gloss, matte, ombre, shimmer; lip colours in engine.LIP_COLORS (nude, peach, coral, pink, rose, red, cherry, berry, plum, mauve, brown, wine, orange, lilac) passed as lips=. Lip sync still works with every style. Keep it tasteful and non-sexualised.
- FACIAL HAIR (user, 2026-12-06): every kind of facial hair is available as Person(facial=...): the old goatee, beard, mustache, gray_beard, stubble, thin_mustache plus chevron, handlebar, walrus, horseshoe, fu_manchu, pencil, soul_patch, chin_strap, circle, van_dyke, anchor, balbo, short_boxed, full_beard, long_beard, braided_beard, mutton_chops, friendly_mutton, sideburns, lumberjack, designer_stubble, chin_puff, imperial, ducktail (engine.FACIAL_HAIR). Colour via beard_color. Real artists keep their researched facial hair.
- MANGA EYES (user, 2026-12-06): cute anime/manga eyes for the big-head chibi face: Person(eye_style=...) sparkle, big_round, doe, starry, heart, teary, cat (winged), sharp, determined, droopy, sleepy, happy_arc (^^), wink, dot, shoujo (engine.MANGA_EYES). Gradient iris, big highlights, twinkling star sparkles, tear drops animate. Use them for fictional characters, reactions and kawaii moments (heart = in love, teary = sad, happy_arc = laughing, starry = amazed); default eyes stay for real people unless the user asks.
- EARS (user, 2026-12-06): Person(ear_style=...) round (default), small, big, pointy, elf (fantasy only). Cute animal-ear headbands are headgear: hat=('cat_ears'|'bunny_ears'|'bear_ears'|'fox_ears'|'mouse_ears', colour) (bunny ears wiggle). Original kawaii accessories only, never a copy of a mascot's look.
- FACE VARIETY IS DEFAULT (user, 2026-12-06): new videos use the face library by default; crowds get random face shapes, lips, ears and the new facial hair, and about 20% get cute manga eyes. Test sheets: previews_out/face_shapes_test_sheet.png, manga_eyes_test_sheet.png, facial_hair_test_sheet.png, lips_test_sheet.png, ears_test_sheet.png.
- PACING: CLEAR, NOT RUSHED (user, 2026-12-06, 'not so fast pacing, I cannot follow' + 'not so long'): voices at natural speed (Anding about 1.03x, Vincent about 1.0x, never 1.12x), about 0.45 s breath between lines (spec pad 0.45), and heads never snap around: gestures don't change facing; a character only turns when the speaker changes. Keep length near 60 s by cutting a fact (Top 3 instead of Top 4), never by speeding up the talking. ANDINGTV titles must fit inside the name frame (title pill max width 560). This replaces 'voice slightly sped up' in ANDINGTV RETENTION.
- LENGTH 57-59 SECONDS (user, 2026-12-06, 'i thought under a minute 57-59'): ANDINGTV videos land at 57-59 s total, hook and outro included. Reach it by cutting lines (intros the hook already covers, extra goodbyes) or a fact, never by speeding up voices.
- NO 'TOP' / NO 'NUMBER' (user, 2026-12-06): ANDINGTV videos never say 'top', 'number one/two/three' or show '#1'-style countdown text. Facts flow without counting: 'Alam n'yo ba?' -> 'At eto pa!' -> 'Pero ang pinakagrabe...'. On-screen titles follow the same wording (ALAM N'YO BA? / AT ETO PA / PINAKAGRABE) and teasers say 'MAY MAS GRABE PA...' / 'SUSUNOD: ANG PINAKAGRABE!'. This replaces the countdown part of ANDINGTV RETENTION.
- MOVIE-INSPIRED SERIES (user, 2026-12-09): when the user asks to remake a movie (e.g. "8 Mile"), make an ORIGINAL story in that genre and setting with our rapper cast (underdog battle rapper, rival crew, final battle), NOT the film's exact plot, scenes, characters or dialogue. Continuous series of 56-60 s parts until the story ends; Parts end on a cliffhanger, the last part says THE END.
- BATTLE RAP SCENES (user, 2026-12-09): in a battle, each rapper spits an ORIGINAL verse written in their own style, flow and themes (their signature ad-libs and catchphrase-level nods are fine). Never their real lyrics, never verbatim or near-verbatim lines from their songs. Crowd reacts (oohs, hands up, "OHHH!"), DJ scratch between rounds, host with mic.
- SNOOP C-WALK (user, 2026-12-09): when Snoop Dogg raps or a party/concert scene has Snoop, he does the Crip Walk / C-Walk dance (heel-toe shuffles, V-steps, smooth glide), as he does publicly on stage.
- DANCE LIBRARY (user, 2026-12-09; replaces "dance only at parties and concerts"): characters dance whenever the scene fits (party, club, concert, wedding, birthday, street cypher, victory, celebration): C-walk, two-step, Harlem shake, Milly Rock, Dougie, running man, cabbage patch, Kid 'n Play kick-step, robot, moonwalk, breakdance (toprock, six-step, windmill, headspin, freeze), krump, Wu-Tang kung-fu poses, shmoney, nae nae, whip, dab, twerk-free hip sway, slow dance, line dance, waltz at weddings. Each move drawn with correct footwork.
- AFFECTION (user, 2026-12-09): hugs, bear hugs, dap + hug, embraces, cuddling on a couch, holding hands, forehead touch, cheek kiss, a short kiss. Kept PG and clothed; adults only. Romantic affection only between fictional characters or real couples who are publicly together (or were, in that year); friends hug and dap, never kiss.
- SINGING (user, 2026-12-09): characters can sing (hooks, R&B runs, choir, karaoke, lullaby, happy birthday-style toast with an ORIGINAL melody, harmonies, crowd sing-along). Always ORIGINAL words and melodies, never a real song's lyrics or tune. Music-note particles near the mouth while singing.
- SKY (user, 2026-12-09): the sky matches the time, place and mood: sun (sunrise, noon, sunset glow), moon (crescent, half, full, blood moon for horror), stars and twinkles, Milky Way in the countryside, shooting stars, planets, comets, auroras for sci-fi or snowy north, eclipse for big dramatic moments, clouds, storm clouds, rainbows after rain. City skies are lighter with fewer stars.
- FLOOR STAINS (user, 2026-12-09): floors carry stains that fit the scene: spilled drink, beer puddle, coffee ring, oil on a garage or roadside, mud and footprints, rain puddles, paint splatter in a studio/art room, gum on the sidewalk, grease in a kitchen, scuff marks on a stage, blood spot/pool only in crime or horror (no gore), wine on a wedding floor, confetti after parties.
- PLACES + PROPS (user, 2026-12-09): every kind of place, fully dressed with the right things: forest (trees, logs, birds, deer), city/downtown, urban block, suburbs, roadside/highway (signs, guardrail, gas station), house interiors fully furnished (living room sofa, TV, rug, lamps, frames; kitchen; bedroom), recording studio (mixing console, monitors, mic + pop filter, vocal booth, keyboard, acoustic foam), stages and concerts (truss, lights, speakers stacks, LED screen, monitors, crowd barrier), award show (red carpet, podium, trophy, seats), tour bus interior (bunks, lounge, TV), trailer/trailer park, zoo (lions, elephants, giraffes, monkeys, zebras in enclosures), farm, beach, park, school gym, mall, airport, club, diner, basketball court, mobile-home lot, factory/plant (Detroit).
- HUMAN INTERACTION (user, 2026-12-09): drinking (cups, bottles, toasts, clink), smoking (cigarette or cigar; adults only, background, never glamorised and kept rare because TikTok limits it), parties, dancing together, handshakes, daps, high-fives, arguments, laughing, toasts, cheering, comforting a friend.
- MOTION (user, 2026-12-09): driving a car (hands on wheel, car moving with road scroll), riding a bicycle or a big bike (motorcycle), skateboarding, running, jumping, backflip, front flip, cartwheel, breakdance moves, shooting a basketball (arc + swish), dunking, throwing a football, swimming, walking past, climbing stairs. Motion arcs are smooth with simple motion lines.
- SPORTS (user, 2026-12-09): every sport available and drawn correctly with the right uniform, ball, court/field and markings: basketball, football, baseball, soccer, boxing (ring, gloves), MMA, tennis, golf, hockey, volleyball, track, swimming, skateboarding, BMX, bowling, wrestling, chess.
- OCCASIONS (user, 2026-12-09): birthdays (cake, candles, balloons, party hats), weddings (arch, flowers, white dress, tux, rings, first dance), Thanksgiving (turkey dinner, family table), Christmas, New Year (countdown, fireworks), Halloween (costumes, pumpkins), graduation, baby shower, funeral/memorial (respectful, flowers), Fourth of July, album release party, award night.
- EVENT STAGES + ZOOM (user, 2026-12-09): concerts and award nights are full event stages (lights sweeping, LED screen, smoke, crowd with phones up, presenter podium for awards). In these event scenes the CAMERA may zoom: a smooth push-in on the performer or winner and a pull-out to show the crowd. This is a camera move on the whole frame; the "speaker never grows while talking" staging rule still holds in ordinary dialogue scenes.
- ANDING ON GANGSTASHORTS (user, 2026-12-09): Anding appears as a regular cameo in gangstashorts skits with his own distinct look: RED baseball cap with plain white "NYC" letters (original lettering, never the real Yankees logo), and a different hip-hop outfit each time (oversized hoodie, varsity jacket, jersey with an original number, baggy jeans or cargo pants, Timbs-style boots, chain). He blends into the scene and says a line telling viewers to subscribe to gangstashorts in Wu-Tang slang with a New York (Staten Island) accent, e.g. "Yo, word is bond, subscribe to gangstashorts, son! Peace!" Original voice; do not imitate any real person.
- ANDING AS VILLAIN (user, 2026-12-09): in the battle-rap series, Anding plays the main antagonist (leader of the rival crew, the champ to beat). Comic-villain energy, no real crimes pinned on real people.
- STREET EXTRAS (user, 2026-12-09): street scenes are busy: extras of every race and background walk past in the background in both directions (pedestrians, couples, kids with parents, workers, crews of friends in matching colours, delivery riders, dog walkers). Crews/colours are never tied to one race and no group is shown as criminal because of who they are.
- PERSONALITIES (user, 2026-12-09): every real artist acts with their publicly known personality, humour, catchphrase-style ad-libs and slang from where they came from (e.g. Snoop laid-back Long Beach, Method Man playful Staten Island, Ice Cube scowl + punchlines, Dre quiet perfectionist, 50 Cent troll humour). Eminem is played with his documented public persona: sharp, sarcastic, self-deprecating, hard-working Detroit underdog. No invented beliefs about race or invented private family claims for any real person.
- UNIFORMS + CLUBS (user, 2026-12-09): every kind of uniform: police (patrol, SWAT, detective, state trooper, sheriff), firefighter, EMT, military, security guard, nurse, chef, pilot, flight attendant, mail carrier, construction, factory worker, waiter, referee, coach. Biker clubs wear leather vests with ORIGINAL back patches (e.g. "STEEL WOLVES MC"); never a real club's name or patch (no Hells Angels or similar real marks).
- LIGHT + SHADOW (user, 2026-12-09): every scene is lit for its place and time: warm sunlight with long shadows at sunset, cool blue moonlight at night, neon spill in clubs, streetlamp pools on wet streets, spotlights on stages, TV glow in living rooms, flicker for fire/candles, red-blue police light sweep. Contact shadows under every person, car and prop, falling away from the main light.
- MYTH BUSTED SERIES (user, 2026-12-09): the "Rapper's Delight" myth-busted format (first-rap/, YouTube's best performer) becomes a regular series: exactly 60.0 s, same slide style and graphic rules, the same narrator (female, New York accent, Speko voice Sulafat). It ends with the spoken line "Stay tuned to gangstashorts for more Hip Hop legends' stories!" and Anding appears on the ending wearing a T-shirt reading "LIKE & SUBSCRIBE" with a play-button icon and bell (original icon, not the real YouTube logo). That narrator and that end line are for THIS series only.
- OLD LOOK ONLY ON THUMBNAILS (user, 2026-12-09): the old gold art-deco thumbnail style (thumb_overlay.py) stays for thumbnails. VIDEOS never go back to the old flat slide graphics: every new video, Myth Busted included, uses the newest character and scene style (big-head ref faces, 2.5D, full sets, lighting, all current graphic rules).
- OG ANDING (user, 2026-12-09): in gangstashorts skits Anding's name is "OG ANDING" (name tag OG ANDING, never "King"). Each character addresses him with a title that fits their own slang and region: Snoop "nephew" / "cuz", Wu-Tang "son" / "God" / "boss", Slim "boss" / "OG", others their own equivalent (e.g. "big homie", "unc"). Never mixed within one character.
- CALENDAR GREEN FOR NEW SKITS (user, 2026-12-10): every new skit post (TikTok or YouTube) goes on Google Calendar in GREEN (colorId 10, Basil), 15 min, popup 30 min. Other posts keep colorId 3.
- CALENDAR ORANGE FOR MYTHS (user, 2026-12-10): every Myth Busted / Hip-Hop Myths post goes on Google Calendar in ORANGE (colorId 6, Tangerine), 15 min, popup 30 min. New skits = green (10); other posts = colorId 3.
- MYTH BUSTED: VOICE-ONLY HOST (user, 2026-12-10): the Myth Busted narrator is NEVER shown on screen, only heard (spec GROUPS vo=('NARR',), NARR last in cast). The FEATURED ARTISTS appear as characters in every scene, with all the backgrounds and situations the narration needs (fictional extras like PRESENTER/STAGEHAND for unnamed people). At the end OG ANDING appears SILENT (no lines) carrying a waving LIKE & SUBSCRIBE banner flag on a pole (original play icon + bell, no platform logo). Replaces the on-screen host of the Myth #2 first draft.
- ACCURATE ANIMALS (user, 2026-12-10): animals in vision bubbles and scenes are drawn as accurate, recognisable animals (true anatomy: body shape, horns, ears, legs with hooves/paws, tail), never blobs or stick shapes. Reusable library engine/animals.py (carabao, cow; add more there).
- NO UNNECESSARY MOVES (user, 2026-12-10): characters do NOT dance or make extra moves/gestures that the story does not need. Default: no dancing (no ACT_OVR 'dance'), no hand-off point/tap moves (hand=()), no automatic talking gestures (no_gesture=True). They stand naturally, lip-sync, and turn to whoever is speaking. A move is used only when the script calls for it (e.g. carrying something, pointing at a specific thing).
- ANDING TRANSLATES BISAYA (user, 2026-12-10): In ANDINGTV skits with Bisaya/Visayan speakers (Mama Liza, Shi), Mama and Shi speak ONLY Bisaya narration; strict turn order MAMA -> ANDING -> SHI -> ANDING -> MAMA -> ANDING ... (never two Bisaya lines in a row); Anding explains EVERY Bisaya line in Tagalog right after it ("Sabi ni Mama...", "Ibig sabihin..."), so Tagalog viewers understand everything. No Bisaya line is left untranslated; the closer is Anding's Tagalog explanation + comment ask.
- BATTLE CROWD (user, 2026-12-10): every rap battle / cypher scene has a packed crowd of fans watching (cheering, clapping, hands up) plus crowd SFX: cheers after each bar, gasps at reveals, big cheer for the winner.
- HUMAN WORLD ONLY (user, 2026-12-10): every character, crowd and extra is HUMAN. Never use the old cow-style helpers (crowd_person, crowd_backs, cows.py) for people; use human Person/O_ fans (spec_battle_common._fan). Check render frames for cow heads before sending.
- RE-RECORDED LINE = CLEAR ITS CACHE (2026-12-10): when a line wav is replaced, delete its key from <dir>/wx.json (or set "redo": true) before skit_build, or the old subtitle and timing are reused. Always check a still of the fixed line before posting.
- RULE CHECKER RUNS BEFORE EVERY RENDER (2026-12-10): engine/render_part.sh runs engine/rule_check.py first and stops on any ERROR (Babe/Andeng/Andro names, Bisaya order MAMA->ANDING->SHI->ANDING, 56-60 s length, no ANDINGTV countdown wording, human world only, stale wx.json subtitles, stale plan.json, unneeded dance). Never skip it with RULECHECK=off unless the user asks. Add new rules to the checker when they can be checked.
- STANDARD THUMBNAIL FOR EVERY VIDEO (user, 2026-12-10, "make this thumbnail making standard to all the future video"): every future video (ANDINGTV and gangstashorts, every series) ships with a thumbnail in the Sagada/Pampanga style: a frame from the finished video with its border, the scene inside ZOOMED so the featured characters are big and readable (zoom 1.4-1.7, faces fully in frame, nobody cut in half), dark fade at the top, brand pill (ANDINGTV or GANGSTASHORTS), a GIANT 2-line hook title (line 1 white, line 2 yellow ending in ?! when it is a question), and a yellow place/topic pill (e.g. SAGADA, DAVAO, PAMPANGA). Make it with engine/std_thumb.py, look at it before sending, and send each thumbnail as its own separate download (SendUserFile, one file per card). Reference: AndingTV_Sagada_FB_Reels/Sagada_cover_v2.jpg. Replaces the older fb_thumb.py / battle_thumb.py cover look for new videos.
- LIP-SYNC NAME CHECK (user, 2026-12-10): every speaking character's Person variable must be named exactly like its CAST key (MSJACKSON = Person(...) for CAST 'MSJACKSON'), or an alias KEY = var must exist — render_cowvoice.set_speaker looks up SC.<KEY>, so a mismatch leaves the mouth frozen. rule_check.py now errors on this before every render.
- VIVID COLORS + CHARACTER CONTRAST (user, 2026-12-10, after Ms. Jackson): starting with the NEXT skit, use more vivid, saturated colors (sets, outfits, neon, sky) — no muddy or greyed palettes. Every character must stand out from the background: clothes and skin must contrast with the set behind them (dark set -> bright outfits, bright set -> deeper outfits), add a soft outline/rim light around characters and keep the area behind them calmer/darker than the characters. Check a STILL before rendering: if anyone blends into the set, change the outfit or the set colors.
- THUMBNAIL AS FIRST FRAME (user, 2026-12-10): every video that gets posted shows its std_thumb.py thumbnail as the opening frame WITHOUT affecting the hook: overlay the thumbnail on the first 4 frames only (~0.13 s, ffmpeg overlay enable='lt(n,4)'), copy the audio untouched so the hook still starts at 0:00 and the length does not change. Upload this *_POST.mp4 version, not the plain FINAL.
- NEMOTRON + CLAUDE COLLAB (2026-12-10): gangstashorts uses a two-AI workflow. Nemotron (OpenCode, free model via engine/oc_assist.sh) writes the text; Claude builds, checks, and posts everything.
  - **Nemotron does:** script drafts (3-part skits), topic brainstorming, idea lists, YouTube titles, TikTok captions, thumbnail text (LINE1/LINE2), and slide ideas. Run with: `bash engine/oc_assist.sh <name> "<task>"`.
  - **Claude does:** fact-check every Nemotron draft against publicly documented sources; rule-check against MASTER_RULES; fix errors; Speko TTS voice generation; render engine (render_part.sh / render_cowvoice.py); std_thumb.py thumbnails; rule_check.py; vidIQ posting (TikTok + YouTube); Google Calendar; repo backup.
  - **Workflow order:** Nemotron drafts → Claude fact-checks + rule-checks → Claude fixes → show corrected draft to user → **user approves** → Claude generates voices → Claude renders → Claude shows still → user approves → Claude posts.
  - **Nemotron hard limits:** cannot call MCP tools (Speko, vidIQ, Calendar); cannot render; cannot post; has no live internet during tasks. Never trust a Nemotron fact claim without cross-checking.
  - **Claude hard limit:** never publish or post anything without the user's explicit approval, even after fact-checking.
  - **Quality gate:** Claude is the final gate. If the Nemotron draft has wrong facts, wrong engine keys, missing "reportedly", or rule violations, Claude fixes all of them before showing the user.
- ANDINGTV ENVIRONMENT ENGINE (user, 2026-12-11, "copy the gangstashorts background styles and environment movements... like the Andre 3000 graphics engine"): ANDINGTV sets are built with engine/andingtv_env.py: gangstashorts streetscape facades (Filipino shophouse rows with window grilles, plants, aircon) plus Ms. Jackson / André 3000 environment motion (drifting clouds, flapping birds, swaying lanterns/banderitas/laundry/trees, sagging power lines with hopping birds, TV flicker and curtain sway in windows, neon + wet-street reflections in rain, flickering lamps, jeepneys/tricycles/kalesa passing with real scale, pedestrians walking). Static layers are cached so renders stay fast.
- PARES CART + PEOPLE EATING (user, 2026-12-11): food scenes show the real stall: pares cart with a big umbrella in alternating red / green / yellow / blue panels, a big kaldero on a gas burner with boiling soup, bubbles, steam, beef bobbing, rice case, stacked bowls, toyo/chili/vinegar, the vendor ladling into a bowl. Customers stand near the cart and EAT with accurate hands (GESTURE ACCURACY rule): bowl held at the chest + spoon dip -> mouth -> chew; plate + spoon; sipping broth with both hands and blowing on it.
- PAMPANGA CHARACTER LOOK FOR ANDINGTV (user, 2026-12-11, "use the graphics engine of the characters of Vincent Pampanga post... only the characters not the environment"): ANDINGTV characters use the Vincent/Pampanga chibi look: render with HEAD=2.8 BLUSH=0.38 BRAND=ANDINGTV, hosts at H_FRONT = 430, cute 1.4x hands. Backgrounds stay on the ANDINGTV environment engine. Always render ANDINGTV with BRAND=ANDINGTV (never the gangstashorts frame).
- ALL AGES (user, 2026-12-11, "apply all kind of age... in the characters"): every crowd, customer group and cast mixes ages: kids (Person height ~0.7), teens (~0.88), adults, seniors (age=1: gray/white hair, forehead lines, crow's feet, eye bags drawn by engine.py). Lolo/Lola characters are always seniors.
- ALL ANGLES (user, 2026-12-11, "apply all kinds of angle facing like side front back half side ways"): characters use every facing: front, back, 3/4 ('l'/'r'), half-side ('hl'/'hr', slight turn) and side profile ('sl'/'sr', strong turn, narrower body) (engine.FACING_EXT). Mix them in every crowd: walkers in profile/3-4/half-side, bystanders window-shopping from the back or facing front, eaters turned toward the cart.
- COMMON ANIMALS BY ENVIRONMENT (user, 2026-12-11, "apply all kinds of common animals, animals depends on the environment"): every scene has the animals that really live there, accurate anatomy, animated (andingtv_env.py street animals + pets.py + animals.py): city street/market = aspin street dogs (begging, sniffing, trotting, sleeping), stray cats (tabby/tuxedo/calico, prowling or sitting), pigeons pecking, maya birds on wires; night = sleeping aspin under a stall, cat in a doorway, moths around lamps; barangay/provincial street = native chickens and a crowing rooster ("KUKUTILAOK!"); farm = carabao, cows, goats; beach = crabs, gulls; forest = birds, deer. The user's own pets (pets.py) still wander in on ANDINGTV.
- DETAILED + CORRECT ANIMALS (user, 2026-12-11, "make those animals detailed and correct"): street animals come from engine/andingtv_animals.py with true anatomy: aspin dogs with jointed legs (shoulder-elbow-wrist-paw, hip-stifle-hock-paw), toes, deep chest + tucked waist, darker saddle, wet nose, semi-erect ears with folded tips, curled tail (walk/trot/sniff/sit/beg/sleep); cats with slit pupils, ear tufts, tabby "M", whiskers, raised or low twitching tail (walk/stalk/sit/sleep); rock pigeons with plump breast, wing bars, dark tail band, white cere, iridescent neck, short pink legs; native chickens with serrated comb, wattles, earlobe, scaly shanks with 3 toes + hind toe, rooster hackle cape, sickle tail, spurs. Check every new animal on a big test sheet before rendering.
- CLEAN THIN LINES (user, 2026-12-11, "linings of characters and environment... too thick"): render ANDINGTV with INK=0.6: engine.InkContext thins every thin dark outline (sets and characters, including the chibi outline width ow) to 60%; text and caption outlines keep full weight. Standard ANDINGTV render env: INK=0.6 HEAD=2.8 BLUSH=0.38 BRAND=ANDINGTV.
- BIRDS FLYING IN THE SKY (user, 2026-12-11, "add birds flying in the sky too"): every outdoor scene has birds in flight that fit the place and time (andingtv_animals.av_flyer / av_flock): city by day = pigeons wheeling in a flock + barn swallows swooping; sunset / fields = white egrets in a V formation (S-folded neck, legs trailing, slow wingbeats) + maya sparrows in bounding flight; night = no birds, small bats flitting instead. Broad wings with dark primaries and fingered trailing edge, real flap rhythm per species.
- NEON SIGNS (user, 2026-12-11, "add some neon sign"): ANDINGTV streets carry detailed tube neon (andingtv_neon.py): glass tubes on dark boards with standoffs, transformer box + cable, border tubes, icons (steaming bowl, mic, star, cup), projecting blade signs on iron brackets, chasing arrows; real behaviour (hum, stutter, one flickering letter, start-up flicker at dusk); glow on the wall + wet-street reflections at night; daytime neon dim/faint or switched off. Text is Tagalog/Filipino shop words, never real brands.
- REAL MANILA STREET DETAILS (user, 2026-12-11, from a reference photo): add the things real PH side streets have (andingtv_streetlife.py): spaghetti cable bundles with zip ties + slack coils, concrete poles (stencilled number, red/white base, transformer cans, cobra-head streetlight, stapled flyers), parked padyak pedicabs (painted name, plastic rain cover), yellow barangay welcome board with officials roster, painted tin ad sign, rusty yero awnings, unfinished hollow-block top floor with rebar + blue water tank + dish, fiesta tarpaulin, monobloc tambayan, cracked/patched asphalt, pothole puddle, manhole. All names/products invented; no real brands or real officials.
- PHOTO REFERENCE = ADD ITS DETAILS (user, 2026-12-11, standing): every time the user uploads a photo of a place, study it, list the details our environment for that place lacks (street furniture, signs, wires, poles, vehicles, decorations, building types, skyline), and build + add them to that environment. Real brands/logos in the photo become invented equivalents.
- ANDING PERSONALITY = GINAMOS DOCU (user, 2026-12-11, all future ANDINGTV): Anding talks like in the Ginamos documentary: warm Batangueno host ("Ala eh, mga kababayan!", "ga", "Tandaan..."), explains like a teacher, BALANCED: decent jolliness (one light joke or playful line per scene) + seriousness for facts. Voice: Speko Umbriel fil-PH (his established voice), ~1.03x.
- KEY-PERSON GREETINGS SHORT (user, 2026-12-11): a key person greets Anding in ONE short line (~2 s) and Anding answers in ONE short line (~2 s), then straight to the content. No "pogi" (or any looks-compliment) in scripts. No slurs or ethnic nicknames (e.g. never "Tsekwa"). Each key person gets their own distinct voice (never one voice for all).
- HOOK MAX 3 SECONDS (user, 2026-12-11): the ANDINGTV hook is at most 3 s; a specific curiosity QUESTION works best (e.g. "Bakit 'PARES' ang tawag sa pares?") and the body answers it.
- CLIFFHANGER (user, 2026-12-11): multi-part episodes end with an effective cliffhanger spoken by ANDING: tease a specific unanswered thing that Part N+1 reveals ("Pero may isang kalye sa ... na ...") + "abangan".
- ANDING TEACHER BODY LANGUAGE (user, 2026-12-11): while explaining, Anding moves like a teacher presenting a lesson: open-palm presenting, counting on fingers for lists, pointing at the info bubble, turning to look at the thing he talks about (the pares cart/pot), hand on chin for questions; varies per scene, never frozen.
- INFO BUBBLES, COMIC STYLE (user, 2026-12-11): when Anding talks about ingredients or information, pop a comic-style bubble (thick ink outline, halftone/gradient fill, small caption tag) showing exactly what he names (star anise, toyo, beef brisket, sinangag, sabaw...) drawn accurately and vividly; reasonable size (about 1/4-1/3 of the frame), never covering the whole background or any face.
- NARRATION vs DIALOGUE BUBBLES (user, 2026-12-11): two separate, readable text styles: NARRATION (Anding talking to viewers) = rectangular comic caption box (yellow, ink border) at the top/bottom; SPOKEN DIALOGUE between characters = round speech balloon with a tail to the speaker. Large readable sans, karaoke-highlight the current word.
- ENVIRONMENT SFX (user, 2026-12-11): every scene has a full ambient sound bed for its place: traffic, jeepney horns, tricycle engines, footsteps/chatter, birds (day), crickets/rain (night), sizzling/boiling pot + ladle clinks at the food cart, wind, neon buzz, dogs/roosters when visible; spot SFX synced to visible events.
- FOOD CART SCALE (user, 2026-12-11): the pares cart counter is at CHEST level of an adult, the vendor's head and shoulders are clearly visible above the pot.
- FACE EACH OTHER WHEN TALKING (user, 2026-12-11): during dialogue lines the two characters face each other (3/4 turn toward the partner); during narration Anding faces the viewer.
- SERIES POSTING ORDER (user, 2026-12-11, "schedule all three"): multi-part ANDINGTV series go out IN ORDER, one part per night at 8 PM PH on the ANDINGTV FB page (Part 1 -> Part 2 -> Part 3 on consecutive nights). Never schedule a later part before the earlier part is posted or scheduled. Pares Culture: Part 1 Dec 12, Part 2 Dec 13, Part 3 Dec 14 (8 PM PH).
- VENDOR GREETING = "ORDER KA NA" (user, 2026-12-11, "replace upo ka to order ka"): food vendors greet Anding by inviting him to order ("Anding! Bagong luto, order ka na!"), not "upo ka".
- CLEAN THUMBNAIL FRAME (2026-12-11, production note for std_thumb): grab the thumbnail frame with comic balloons and subtitles off (plan comic/bubble false + BUBBLE_OFF=1), keep the bottom strip from the normal frame, and use zoom 1.0 when the two hosts stand at the frame edges (duo_w layout) so nobody is cut in half.
- MYTH BUSTED NARRATION PACKAGE, ALWAYS (user, 2026-12-11): EVERY future Myth Busted video uses the same package as Myth Busted #2: the Sulafat female New York narrator (Speko google-tts:gemini-3.8-flash-lite-tts, warm tour-guide delivery) is voice-only and never shown; the featured artist(s) appear on screen as characters in every scene (fictional extras like PRESENTER/STAGEHAND for unnamed people); real people are never the culprit and disputed claims are hedged ("reportedly"); it ends with the spoken line "Stay tuned to gangstashorts for more Hip Hop legends' stories!" while OG Anding appears silent with the waving LIKE & SUBSCRIBE flag (original icon); badge MYTH BUSTED #N. This applies to anything called a myth (including Eminem Oscar = Myth Busted #4; Ja Rule stays #3). Template: spec_mythbusted2.py / spec_mythbusted4.py. The first-person Hip-Hop Myths format (myth1-5) is retired for new myths unless the user asks for it.
- ANDINGTV LOOK EVERYWHERE (user, 2026-12-11, "All backgrounds characters and environment like anding TV" — do not make the user repeat it): every video on every channel, gangstashorts and Myth Busted included, uses the full ANDINGTV package by default: Pampanga chibi characters (INK=0.6 HEAD=2.8 BLUSH=0.38, hosts H_FRONT 430, 1.4x hands), the ANDINGTV environment engine (andingtv_env.py: cached static layers, environment motion, animals for the place), and 3D one-point-perspective sets (andingtv_3d.py for streets, room3d.py for interiors and stages: receding walls/ceiling/floor, real-size 3D box furniture with shaded faces, contact shadows, fully furnished rooms, live TV/fire/lamp/weather-in-window motion, moving stage lights). Never flat hand-drawn 2D backgrounds. Only the brand frame changes per channel.
- NO ZACH-STYLE 3D (user, 2026-12-11, "Nope for this zach"): do not use the /zach-d-films or /zach-3d-films realistic 3D cartoon style (three.js people, armour, slow-mo impacts) for our videos. Our characters stay the chibi ANDINGTV engine. Quick inserts like /graph may still be offered.
- ANDING CAMEO (user, 2026-12-05): the user ANDING (from Mindoro, thick Batangas accent, brown cap, glasses, maroon tee) appears as a CAMEO in EVERY video made for him (a short appearance, 1-3 lines). Other characters call him "ANDREW" when they talk to him, EXCEPT his wife SHI, who always calls him "ANDENG". His wife SHI (long dark hair with bangs, black outfit, thick Cebuano accent) appears with him. Characters defined in engine/pinoy_cast.py.
- Anding skits: story/drama first, mood-matched delivery; light Pinoy punchlines only in calm moments between tense beats; Tagalog slang only, no US slang.
- **LIP SYNC (every skit):** the mouth of whoever is talking moves with their real voice: it opens on loud syllables and closes on pauses, in every pose (standing, seated, riding, driving, hook, finale). Characters who are listening keep their mouths closed, with no fake flapping. A shock or cheer face still lip-syncs while that character speaks. Engine: cows.LIPSYNC['others_quiet'] is set when the plan has speakers, and engine LIP['fn'] drives both the ref-face and simple-face mouths.
- **NICKNAMES (user, 2026-12-05): whenever a character talks TO someone, the line calls that person by their nickname** (applies to every character, every skit): Eminem=Slim (or Em), Snoop Dogg=Snoop, Tupac=Pac, Biggie=Big/Biggie, Method Man=Meth, Ghostface=Ghost/Tony, Raekwon=Rae/Chef, RZA=Rza/Bobby, ODB=Dirty, GZA=Genius, Ice-T=T, Ice Cube=Cube, Dr. Dre=Dre, Eazy-E=Eazy, 50 Cent=Fif/50, Jay-Z=Hov, Nas=Nasty Nas/Esco, Rick Ross=Rozay, Flavor Flav=Flav, Busta Rhymes=Bus-a-Bus/Busta, Missy Elliott=Missy/Misdemeanor, Cardi B=Cardi, Puff/Diddy=Puff, Kanye=Ye, Drake=Drizzy, Kendrick=K-Dot, Lil Wayne=Weezy, Ludacris=Luda, T.I.=Tip, Nate Dogg=Nate, Xzibit=X, Proof=Proof, Bizarre=Bizarre, Krayzie/Layzie/Bizzy=by name, Big Boi=Big Boi, Andre=Dre 3000, Snoop & Pac etc. Full table: engine/iconic.py NICK. Keep it natural: the name sits at the start or end of the line.
- **Every real artist wears their REAL ICONIC LOOK** from `engine/iconic.py` (exec it in every skit spec after the cast): e.g. Eazy-E jheri curl + black 'Compton' cap + shades + buttoned flannel; Ice Cube jheri curl + black cap; Snoop braids + blue flannel + khakis; Tupac front-tied bandana + gold hoops; Biggie colourful knit sweater + kangol + shades; 50 vest + du-rag; Eminem bleached buzz + white tee; Wu members in their signature fits. No brand or team logos. Add any new artist to iconic.py before using them.
- **Real stature + figure, still chibi/cute**: every artist's height follows their real height (`Person(height=...)`, set in iconic.py from inches: 1+(in-70)*0.014, so Snoop/Biggie tall, Eazy/Cardi/Missy/Prodigy short) and build follows their real frame (Biggie big, 50 muscular, Snoop/Jay lanky). Women get a curvy hourglass figure (`curvy=True`: small waist, full hips/thighs, fuller bust, clothed and tasteful) with fitted clothes and long styled hair.
Order: **HOOK → PROMISE → VALUE → OPEN LOOP 1 → VALUE → OPEN LOOP 2 → VALUE → CTA**.
- **Hook (first ~3–4 s):** a cold open / flash-forward to the most shocking moment (with a vision bubble), then a VHS "REWIND · X MINUTES EARLIER" back to the start.
- **Promise:** a headline card during the hook that says what they will see (e.g. "ONE MISSING KUNG FU TAPE... AND THE WORST NIGHT IN PARK HILL").
- **Value:** the story beats plus slang cards and facts.
- **Open loops:** two "?" question tags at turning points (e.g. "WHO TOOK THE TAPE?", "WHO'S AT THE DOOR?"). Close one later; leave one for part 2.
- **CTA:** at the end, a black "COMMENT" pill with a gold keyword pill (e.g. WORD LIFE) "for PART 2", next to the to-be-continued ending.
- Inside a house, rooms are fully furnished (couch, coffee table, lamps, clock, photos, calendar, plants, curtains, era props), and wall and floor lines (panels, boards, bricks) are clearly visible.

## 1. KEYWORDS AND TRIGGERS
| User says | Do this |
|---|---|
| **"content <artist/topic>"** | Start right away, with no questions. Follow every current rule, finish, send the preview, then post on schedule right away (no need to wait for "post"). |
| **"dog"** (or "cow") | Dog world: animal heads (section 3A). "cow" now also means dog world. |
| **"human"** | Human mode: detailed human heads (section 3B), same story rules. |
| **"Shaolin world"** | Kung-fu world in dog style (section 3C), unless "human" is also said. |
| **"sample"** | Send the 720p preview now (or 3–5 style options before changing a style). |
| **"post" / "post now pick the best time"** | Schedule in the best open slot on all platforms, add a Google Calendar event, then report the links. |
| **"growth"** | Short channel report right away (section 11). |
| **a new rule** | Save it into this file (in place), say in 1–2 lines what changes, and use it for new videos. Re-make old videos only if the user says yes. |
| **"skit <which skit>"** | Make that skit as a skit video, exactly like the Wu-Tang "Kung Fu Tape" skit (wu-skit/, engine/scenes_wuskit.py). The user names which skit. Use: original lines in the same mood, tone and turns; the real members as characters; equal alternating lines; slang cards; uncut curses (no slurs); detailed vision bubbles (blood spot/pool allowed, no gore); faces in every mood and facing each other; SFX (knocks, doors; **a knocking character stands right at the door, the door is drawn at the same scale with its bottom on their floor, and the fist visibly hits it on every thud, with the door rattling and an impact puff** — `knock` action + KNOCKS times); one backdrop per scene with fade-through-black transitions; the DRAMATIZED badge; **no mascot**: end on a sepia freeze-frame of the last scene with an arrow banner "TO BE CONTINUED..." above the heads and "on gangstashorts" in gold (about 3.6 s, `mascot: false`); about 40–75 s. Default is human mode, or dog/Shaolin if said. Send the preview, then post on schedule right away. |
| **"skit <genre>"** (user, 2026-12-05) | Make an ORIGINAL 3-part skit (60–65 s each) in that genre with iconic-library rappers, all current skit rules (staging, black fades, slang/accents, auto-post): **"skit murder"** = murder mystery whodunit (fictional victim, no real artist is the killer, blood spot/pool ok, no gore); **"skit drama"** = drama (betrayal, loyalty, emotional turns); **"skit action"** = action (chases, heists, stunts, cartoon fights, no gore); **"skit scifi"** = sci-fi (space, time travel, robots, the future); **"skit romance"** = romance (crushes, dates, love triangles; tasteful, clothed, modest); **"skit comedy"** (also typed "akit comedy") = straight comedy (misunderstandings, roasts, sight gags). **"skit true"** = TRUE STORY skit: a real event from that artist's life, told accurately from well-documented public facts (dates, places, people), dramatized dialogue but no invented events; use "allegedly" for anything disputed; badge "TRUE STORY • dramatized dialogue". **Post titles always name the skit type**, e.g. "MURDER MYSTERY SKIT", "COMEDY SKIT", "DRAMA SKIT", "ACTION SKIT", "SCI-FI SKIT", "ROMANCE SKIT", "TRUE STORY SKIT" (e.g. "Who Killed Mr. Platinum? 🔍 MURDER MYSTERY SKIT Part 1/3 #Shorts"); same tag in the TikTok caption and the calendar event title. Start right away, no questions. |
| **"recreate this skit"** | Make an ORIGINAL skit in the same setup, mood and tone (raw, real, same emotional turns), not a word-for-word copy. Keep equal lines per member, Wu slang, uncut curses, no slurs, and a fictional victim/name for any crime news. Use the badge "DRAMATIZED • original skit in the style of …". |
| **"superpower my rules"** | Re-consolidate this file: newest rule wins, de-duplicate, back up the old one. |

## 2. STORY FORMAT (current default)
**First-person artist voice (no narrator)**
- The featured artist tells their own real story to the viewer like a close friend: "Yo. It's 50... Curtis Jackson, that's my real name."
- Hook first, self-intro in or right after the hook, then the story in present tense, with natural pauses and "let me tell you".
- Facts come only from the artist's own public statements and documented reports. Attribute disputed claims ("Ja Rule says…", "allegedly").
- Always show the badge **"DRAMATIZED • based on his/her own interviews & public reports"**.
- The voice is an ORIGINAL natural human voice with the artist's regional accent, cadence and slang (Speko `google-tts:gemini-3.8-flash-lite-tts`). Never clone or imitate the real voice. No cow tone, no announcer voice, no heavy pitch effects.
- Act the emotion per scene and match the face to it: smug on wins, raw and shaken on violence, bitter on setbacks, rising fire on comebacks. Expressions available: smirk, angry, pain, sad, cheer.
- **Mood follows the scene.** Never make a serious topic funny. Shootings, deaths, arrests, prison and court are told quiet and respectful, with no jokes or bouncing. Light or ironic beats can be playful. Triumph is proud and warm.
- **Speed follows the scene** (5th value of each plan.json group):
  - hooks and comebacks: 1.05–1.12
  - serious beats: about 0.95, with longer pauses
  - ending: about 1.04
- **Language:** the user chose UNCUT. Artists may curse naturally the way they really talk, a few times and not every line. Speech bubbles show the words uncut; title cards stay clean. The trade-off (lower ad revenue) is accepted.
- **Slang:**
  - Use the artist's own slang.
  - Wu-Tang videos use Wu slang (Peace God, Shaolin, science, cream/C.R.E.A.M., bring da ruckus, Killa Bees, cipher, dropping science). A **"WU SLANG" card** pops up with the word and its meaning as it is said.
  - Other scenes can add their own slang card the same way.
- **Ending:**
  - **Skits:** no mascot. Use the "TO BE CONTINUED... on gangstashorts" freeze-frame instead (template: s_outro in engine/scenes_wuskit.py). The banner never covers faces.
  - The artist never promotes the channel. The **gangstashorts MASCOT** pops up from the bottom, lip-synced, with a hype voice (Puck): "Yo! Hit follow on gangstashorts… for more hip-hop legend stories! Peace!"
  - Set `plan.json` `"mascot": true` with tail audio `raw_mascot.wav`.
  - The end card text says: "Stay tuned to gangstashorts for more Hip Hop legends' stories!" (on screen only).
  - End on the payoff. There is no spoken narrator outro.

**Retention build (every video)**
- In the first 1–2 s, say the biggest name plus the most shocking or curious line, a little faster, with hook text and motion from frame 1. Place and date intros ("Queens, 1986…") come after the hook.
- Change the hook TYPE every video:
  1. shocking number
  2. question
  3. "everyone thinks X… wrong"
  4. cold-open quote
  5. "Picture this…"
  6. "What if…"
  7. quiz tease
  8. "in one night…"
  9. secret reveal
- Log the hook type in history.json and never repeat a hook.
- Promise a payoff in the hook and call back to it in the last 10 s, ending on a mirror one-liner.
- Use an open loop about every 20 s ("here's the twist…").
- Put a new visual or fact on screen every 3–5 s.
- Cold open at the wildest moment, then jump back (rewind SFX).
- Show fact label cards for dates, numbers and names (white bold line, small gold line, red edge).
- Use big punchline text with one red word.

**Groups (e.g. Wu-Tang)**
- Every member gets EQUAL lines, alternating member by member: round 1 is each member once, round 2 is each member again.
- Each member has their own original voice, accent and signature look. Wu voices: RZA Charon, GZA Orus, ODB Fenrir, METH Algenib, RAE Rasalgethi, GHOST Sadachbia, DECK Iapetus, UGOD Alnilam, MASTA Schedar.
- Only the member who is talking gets the lip sync, the bubble and the step forward.
- **Hangout feel:**
  - Shoot group scenes with 3, 4, 5 or all members in one frame.
  - The speaker steps forward and grows a little; the others turn to face him.
  - Lines are PASSED: at each handoff, the last speaker and the next one step toward each other and do a NY friend gesture (fist bump/dap, a shoulder tap, or pointing "you're up").
  - Use a whip-pan (slide plus speed streaks) between scenes, never hard cuts.
  - Keep one backdrop per scene.
  - The member who "came in last" walks in.
- Show only members correct for the year, with a "Note:" in the descriptions if the count could confuse viewers (e.g. 9 vs 10 members).

## 3. WORLDS (how characters look)
**A. DOG WORLD** (`WORLD=dog COW_ALL=1`, engine/cows.py)
- Heads are cute chibi dogs modeled on the user's shih-tzu photo:
  - long fluffy hanging ears
  - coloured sides with darker eye patches
  - a white blaze down the forehead into a white snout
  - a big black button nose
  - no horns, no spots
- Bodies are slightly round. Legs: `LEGS=0.5`.
- Fur tone follows the person's publicly documented background.
- The **featured artist is the glowing PURPLE dog** (darker purple for a Black artist), drawn bigger (`FEAT_SCALE=1.45`) and sized or nudged so he never covers a side character's face.
- Real hair, facial hair, glasses and signature marks are drawn on the dog (e.g. Nelly's band-aid: `Person.bandaid=True`).
- The mascot is a tan-and-white dog in a red jacket over a white tee, a GANGSTASHORTS name tag, a gold chain, gold shades, red sneakers and a mic.

**B. HUMAN MODE** (no COW_ALL)
- The same story rules as dog world, with fully detailed human heads in the "ref" face style:
  - almond eyes with a heavy upper lid
  - solid brows
  - a line-drawn nose
  - a white-teeth smile
  - outlined lips and blush
- Big-head proportions: `HEAD=2.45 LEGS=0.62 NORM=0.93`. Keep characters at least 300 px apart.
- `heritage=` comes only from the publicly documented background: latino, afro_latino, black, white, east_asian, south_asian or middle_eastern. It gives natural variety and is never caricature.
- Skin tone, hair texture, real era hairstyle and facial hair match the real person, with **no real likeness**.
- The mascot is a human gangstashorts character (goatee, waves, the same red/gold outfit idea).

**C. SHAOLIN WORLD** (scenes_rza.py helpers)
- Staten Island as Shaolin: misty purple mountains under a big sun, temple courtyards with red pillars and curved roofs, swinging red lanterns, falling cherry blossoms, kung-fu VHS/TV props, swords (never crossing a face), a ferry to the island.
- Characters wear long-sleeve kung-fu robes with name tags.
- No Wu-Tang "W" or other real logos. Albums are drawn generically in the real cover's colour scheme.

**For every world**
- One look per person on every slide; only the outfit changes.
- Every named person wears a name tag or pendant. The tag moves to the waist if a big pendant is worn.
- **Signature outfit per artist** comes from `plan.json` `outfits` + `looks` (per story part, null = scene default). Examples:
  - 50 Cent ONLY: big gold chain with a diamond pendant; shirtless in cocky moments.
  - Others wear their own documented style (hats, glasses, jerseys, suits, jewelry), with no brand logos.
- Era fit: late-80s to early-2000s clothes are baggy, 2010s+ fitted, suits tailored. The artist's real style wins.
- Clothes carry generic graphic prints (crown, mic, flame…), never real brands.
- Women look glamorous and confident and are never sexualized.
- Uniforms are correct and complete: police with duty belt, holster, badge, radio and cap; FBI jackets; judges in robes; prisoners in orange or khaki.

## 4. ANIMATION AND ACTING
- **SKIT STAGING (user, 2026-12-05):** the speaker NEVER grows, zooms or steps forward while talking; everyone keeps their natural size and spot. Characters never fully overlap or cover each other: back-row people stand in the GAPS of the front row so every face shows. Place characters on purpose (the key character front and centre, listeners grouped around them). Size comes from depth: near = bigger, far = smaller (perspective). Scene transitions are a plain FADE THROUGH BLACK only (no swipes, whip-pans or streaks). Engine: `stage(front=[...], back=[...], far=[...])` in scenes_wuskit.py returns cast+lay; `persp_h(y)` gives natural height. Front-row height H_FRONT=380 so the set stays visible at real scale (see REAL SCALE + WEATHER). Name tags are BIG and readable on a phone (TAG_SCALE 1.65, centred on the chest).
- **Faces show the mood (user, Dec 4 2026):** every face clearly portrays the emotion of the moment:
  - angry: low V-brows, narrowed eyes, furrow lines, down-turned mouth, no grin;
  - worried or sad: raised inner brows;
  - shock: wide eyes;
  - serious: flat mouth.
  - The talking mouth only grins on happy lines.
  - LISTENERS react too, with their own per-line expression (scenes `LISTEN` map), e.g. Meth worried while Rae yells, everyone shocked at bad news.
  - **Use ALL moods, all the time (user, Dec 4 2026):** every video uses the full range of moods across its lines: happy, cheer, smirk, angry, sad, worried, shock, serious and pain. Each line gets the mood its words carry (plan.json `exprs`), and every listener gets a reaction on every line. Nobody keeps one default face through a scene. Moods change when the story turns (joke, then argument, then bad news, then urgency).
- **Facing each other when talking (user, Dec 4 2026):** the speaker turns (3/4 view, so the lip sync still reads) toward the person they are talking TO, and the listeners turn to the speaker. Every line has an addressee (scenes `ADDR` map: a name, or the door/off-screen side). Nobody talks straight to the camera in a conversation scene.
- **Calm hands.** While talking, the arms rest at the sides. The voice, lip sync, face, a slow nod and a slight sway carry the talking. No gesture loops and no folded-arm switching. Hands move only when the action needs it (mic, phone, a handoff gesture).
- **Lip sync:**
  - The mouth follows the audio loudness frame by frame (cows.MOUTH/MOUTH2, human `E.LIP['fn']`).
  - The mouth is closed in silences.
  - In groups, only the current speaker's mouth moves (`plan["speakers"]`, `plan["members"]`).
- **Poses match the script:**
  - sit when seated (court, car, bunk, desk)
  - walk when entering or leaving
  - run when chasing
  - dance whenever the scene fits (see DANCE LIBRARY)
  - otherwise stand, talk, mic, clap, point or hips
- Joints bend naturally, feet point the way the body faces, and arms are one tapered shape.
- **Mic** sits just below the chin, tilted toward the mouth, and never covers the face. It appears only when performing or speaking into one.
- **Camera:**
  - 2.5D: slow push-in, drift, parallax, soft ground shadows, warm upper-left key light, vignette.
  - Each scene opens slightly zoomed in and eases out over 0.5 s.
  - A small punch-in at each sentence.
  - Text overlays stay fixed.
- **Always in frame:** whole bodies stay inside the inner frame (`_keep_in_frame`).
- **Constant motion beyond the characters:**
  - cars passing, birds, pigeons, a dog or cat, stage beams, dust and smoke
  - studios full of gear: LED racks, waveform monitors, faders
  - lowrider hops on West Coast streets
  - library: batch2_common
- **Text never covers a face.** Bubbles, subtitles, labels and stamps auto-move (FACE_BOXES, face_clear_y, the bubble prepass).
- **No glitches:** short fades on every audio join and smooth scene-time mapping.
- **Vision bubbles (user, Dec 4 2026):** when a character describes something (a memory, last night, what just happened), a big thought bubble pops up above them showing that scene as a mini illustration, with a red time chip ("LAST WEEK", "LAST NIGHT", "MINUTES AGO") and a bubble tail pointing to the speaker. It pops in, stays for the line, then pops out. Bubbles are DETAILED and match exactly what the line says (who, where, what happened): props, places, people, police tape, shell casings, ambulance, crowd.
  - Shooting or injury (user, Dec 4 2026): a realistic blood spot is allowed, soaked into the shirt plus a small pool on the ground.
  - Still no open wounds, gore, close-ups or anything "cool".
  - The mood stays grave: friends kneeling, a neighbour screaming, police lights. (engine: scenes_wuskit.py `vision_bubble` + `VISION`)

## 5. ART STYLE AND SETTINGS
- **Look:** professional 2D editorial or documentary cartoon, as if one illustrator drew everything.
  - Lines: clean dark charcoal or brown outlines, 3–3.5 px on main subjects and 1–1.5 px on face details.
  - Fills: flat to semi-flat, warm natural palette with boosted primaries.
  - Shading: soft cel shading, cool-grey shadow at 20–30 %, one light from the upper left.
  - Avoid: photoreal, 3D-render, anime and painterly looks.
- **Grade** (build_final/style_grade): slightly warm, plus contrast and vibrance, light grain, no vintage fade.
- **Settings:**
  - Every setting is NEW (check history.json) and accurate to the place and era.
  - Use real-scale perspective: an adult is 1.75 m ≈ 520 px at y 1640; door 2.1 m, car 4.5 m (streetscape.ppm/m2px/prop).
  - Streets never overlap buildings: buildings across the street, then sidewalk, parked cars, road, near curb, and the characters on the near sidewalk.
  - NY flat-cartoon streetscape: brownstones, fire escapes, storefront signs, hydrants, street signs, era cars (engine/streetscape.py).
- **Real-looking objects:**
  - trophies, hoops and globes (props.py)
  - realistic jails: block walls, steel bunk and toilet, a barred door
  - studios full of gear
  - albums in their true cover colours, without logos
- **Weather and light:** rain, snow, fog, sun or night lamps when the story calls for it, with shadows away from the light.
- **Crowds:** packed and overlapping, back rows smaller and dimmer, mixed people, anatomical raised hands (crowds.py), drawn in front of the stage.
- **No text-only screens.** Every moment has characters or graphics, and text sits on a picture.

## 6. FORMAT, LENGTH, AUDIO
- **Vertical 1080×1920 only.** Horizontal is on hold until the user says so (the old horizontal rules are in the archive).
- **Length:**
  - Solo video: **65–72 s** (aim about 68 s, hard limits 60–90 s, including the 0.3 s cover and mascot).
  - Group video: up to **just under 2:00**.
  - No Part 1 / Part 2 splits.
  - To trim, raise the plan tempo or lower `maxgap`; to cut sentences, use engine/make_short.py.
- **Border** is flush to the edge (sides 0–158 px, top and bottom 0–90 px), with rainbow-letter "gangstashorts" looping around it.
- **Safe zone:** all text and faces stay inside x 158–922 and y 250–1510. Slide titles sit at y 300. The audit runs every render (audit_faces.py).
- **Watermark v2:**
  - the user's circular logo top-left at (162,158), with breathing opacity
  - next to it, rainbow-cycling lowercase "gangstashorts" at (284,191), about 55 % opacity (wm_text.py)
  - not on the cover frame
- **Cover:** the FINAL opens with the thumbnail as a 0.3 s cover frame and carries it as embedded MP4 cover art (build_final.sh).
- **Beat:** an ORIGINAL instrumental (gritty 90s boom-bap, with mood by story), no vocals and no samples. Make it with `engine/beatmaker.py <proj>/music/beat.wav <sec> <nostalgic|tense|triumphant|playful> [bpm] [seed]` (render_cowvoice needs it) or ElevenLabs Music.
- **Mix:**
  - The voice is always loudest. The beat is about 10 LU under, ducked 15–19 dB under speech, 0.6 s fade in and 2.2 s fade out.
  - Master to −14 LUFS with a true peak of −1.5 dB, AAC 256k.
  - SFX are original and synthesized, sit under the voice and fit the scene: rewind on flashbacks, siren, crowd, flash, scratch, whoosh, gavel, phone, cash register…
- **Subtitles and bubbles** follow the transcript, with mishearings fixed (gangstashorts, names). Transcribe locally with faster-whisper `small.en` on a numpy array (decode with ffmpeg first).

## 7. THUMBNAILS (vertical 1080×1920; OLD style = default)
- Built with `engine/thumb_overlay.py`:
  - the gold "gangstashorts •" border band plus the deco frame
  - a header ("THE FULL STORY" / "MYTH BUSTED"…)
  - the GANGSTASHORTS PRESENTS box beside the red **TRIVIA** sign
  - the hook plate
  - a big NAME with a period on a gold plate, plus a big tagline (up to 118 px, on a dark strip)
- **Design** rotates fire → silver (gothic) → chrome, never the same twice in a row. **Tilt** is A/B/C/D, at most 3.5°. Use heavy block fonts only (Anton, Bangers, Black Ops One) with thick outlines, and no small text.
- **Art:**
  - Canva AI, text-free, using the Rakim reference (MAHcEX4w1VM).
  - The artist is a rim-lit silhouette (no face) with SIGNATURE era items researched and written into the prompt: Raekwon's ski jacket and skully, Busta's dreads, Tupac's bandana…
  - The backdrop is the artist's home turf, with small gold place chips added in code.
  - Brighten the art (brighten.py) and shift `art_c` down 200 px. Regenerate if a logo appears.
- Will Smith is never the lead face; lead with Ice Cube for Hollywood stories.
- thumb_v3 and thumb_v4 are alternatives only, used if asked.

## 8. COPY (three ready-to-copy blocks)
- **TikTok:** ONE block (title, description and hashtags together).
- **Facebook Reels:** title / description / hashtags.
- **YouTube Shorts:** title of at most 100 characters (best 40–70) ending with **#Shorts**, and a description that lists sources.
- **#gangstashorts is always the FIRST hashtag.**
- Every caption ends with a varied follow line ("Follow for a new hip hop story every day 🎤").
- Add a "Note:" line when a count or lineup could confuse viewers.
- Song notes: the original beat first, then 3–4 optional in-app picks.
- Playlists: name the playlist(s) per video in the post report (Full Stories, Hip Hop Quizzes, Wu-Tang Clan Stories, Beefs & Rivalries, Eminem Stories, Myths Busted…). The user adds them by hand; links are not received yet.

## 9. POSTING (vidIQ) + CALENDAR
- **Auto-post (standing permission, 2026-12-04):** every finished video is sent as a 720p preview (in chat and on the Previews page) AND scheduled/posted right away on every connected platform. No need to ask permission or wait for "post". The user can still say "hold" to stop a post.
- **Slots** (3 a day, filled in order with no gaps):
  - 12:00 UTC = 8 pm Shanghai
  - 17:00 UTC = 1 am Shanghai
  - 00:00 UTC = 8 am Shanghai
  - "best time" means the next good open slot for a US audience.
- **Steps:**
  1. `vidiq_video_upload` (localFile → run the curl → uploadId).
  2. `social_post_draft_create`.
  3. `social_post_publish`.
- **Accounts:**
  - TikTok `_000cGm9b5ch_bLOTSewG7ZGr1TPujyY_XDb`: PUBLIC_TO_EVERYONE, comments on, music confirmed, AI-generated label on.
  - YouTube `UCvh4BlNf4XD8e_Gu95cgWhw`: public, category 10.
  - Facebook Page "gangstashorts": connected (platformAccountId 1487626287763379). Every post gets a FACEBOOK_PAGES destination at the same time as the TikTok slot, with the caption filled in (never empty).
- ⚠️ YouTube goes live immediately, whatever the scheduled time. Tell the user each time.
- **Google Calendar:**
  - Every scheduled post gets an event right away, with the title naming the platforms: "🎤 TikTok + YouTube Shorts + Facebook: <title>".
  - 15 min, purple (colorId 3), free, popup 30 min before.
  - The description holds the platforms and the vidIQ post id.
  - Update or delete the event if a post moves.
- After a post: check the status and report the live links, and remind the user that TikTok can land in drafts. Log the IDs in post_ids.txt and schedule.json.
- **YouTube comment replies** (standing permission): at each post check, up to 10 short, friendly, fact-based replies on gangstashorts videos only. No spam, hate or arguing, and never reply twice in a thread.
- Unposted videos are re-rendered under the newest rules before they go out.

## 10. DELIVERY
- Preview page "gangstashorts Previews" has a one-tap player, newest on top, with title, length, post time and poster. Update it and send the link with every video.
- Download hubs:
  - Hub 1: https://claude.ai/artifact/CRSqAkckGZAJQ3z2tf2j2d
  - Hub 2: https://claude.ai/artifact/9QYkTqUqPsGfmtfqeKCkkq
  - Hub 3: https://claude.ai/artifact/U1dp2w6EeepNzEsatuMtob
  - Each hub holds the FINAL, slides, thumbnail, audio, script, subtitles, copy, songs, sources and beat.
  - Files are at most 15 MB each and each hub at most 256 MB; start a new hub when one nears full.
- End every delivery with the facts to double-check and the sources.
- Write messages for slow ship internet: short, with few images.

## 11. USER, TIME, GROWTH
- **Time zone:**
  - The user is in **Shanghai, UTC+8** (the ship moves, so watch screenshots and "my time is now…").
  - Always give times as "in X h (8:00 AM UTC+8)".
  - The calendar is in UTC+8.
- **"growth"** report:
  - YouTube: 28-day views, subs, top videos.
  - TikTok: followers, likes, videos.
  - Facebook: "posted" plus the link.
  - The change since the last GROWTH_LOG.md row, progress toward monetization, and 1–3 next steps.
  - Append the snapshot to GROWTH_LOG.md.
  - Free fallback: the TikTok public profile and yt-dlp.
- Audience: hip hop fans aged 18–34, mainly in the US. Not made for kids.
- Channel: @gangstashorts15 (formerly DugongTV; the old videos stay up).

## 12. PRE-PUBLISH CHECKLIST (all must pass)
- [ ] Facts verified on the web, with "allegedly" where disputed, and sources listed.
- [ ] Hook names the star in the first 2 s, hook type differs from the last video, and the payoff has a callback.
- [ ] First person in the artist's voice (original voice, regional accent, slang), with the DRAMATIZED badge.
- [ ] Groups: equal alternating lines, handoff gestures, whip-pans, one backdrop per scene.
- [ ] The right world (dog / human / Shaolin), purple featured dog or detailed human, signature outfit and marks.
- [ ] Calm hands, lip sync only on the speaker, mouth closed in silences.
- [ ] No text over faces and nothing outside the safe zone (audit is clean).
- [ ] Length: 65–72 s solo or under 2:00 group.
- [ ] Beat present and the mix at −14 LUFS with the voice on top.
- [ ] Mascot follow-call ending and the "Stay tuned" card.
- [ ] Watermark logo and rainbow text at the top-left.
- [ ] No real logos, likeness or voice clones, and nothing sexualized or glamorized.
- [ ] Preview sent. Post/schedule right away (standing permission). Add the calendar event and report the links.

## 13. ENGINE CHEAT-SHEET (/home/user/gangstashorts/engine)
| Job | Command |
|---|---|
| Dog solo | `WORLD=dog FEAT_SCALE=1.45 ARTIST_MOVES=1 SCENES=scenes_<x> COW_ALL=1 FEATURED=<NAME> LEGS=0.5 python3 render_cowvoice.py ../<proj>/plan.json` |
| Human group | `FEAT_SCALE=1.0 ARTIST_MOVES=1 SCENES=scenes_wuhuman LEGS=0.62 python3 render_cowvoice.py ../wu-human/plan.json` |
| Stills only | Add `STILLS=t1,t2` to any render. |
| Beat | `python3 beatmaker.py ../<proj>/music/beat.wav <sec> <mood>` |
| Final build | `build_final.sh <dir> <prefix> <duration>` (cover frame, cover art, watermark) |
| Face audit | `SCENES=... python3 audit_faces.py <proj> [step]` |
| Thumbnail | `DESIGN=fire\|gothic\|chrome TILT=A-D python3 thumb_overlay.py ...` |
| Speko wav path | `python3 -c "import json;print(json.load(open(F))[0]['text'])" \| grep -o "/root/[^ ]*\.wav"` |

`plan.json` keys:
- groups `[rs, re, os, oe, tempo, src, words_key]`
- `maxgap`, `tail`, `badge`, `exprs`, `looks`, `outfits`, `mascot`, `speakers`, `members`, `fix`

Template projects: nelly-dog (dog solo), rza-shaolin (Shaolin plus slang), wu-human (human group).

Backups: the project goes to GitHub (branch `claude/gangstashorts-producer-vtq2vt`). Never commit secrets.

## 14. RETIRED (kept only in rules_archive, do NOT use)
| Retired | Replaced by |
|---|---|
| Soft Sulafat narrator and the cow narrator (Umbriel/Algenib persona) | First-person artist voice |
| Cow small talk (Sal & Linda) | Removed |
| Cow world | Dog world |
| Spoken "Stay tuned…" outro | Mascot follow call |
| 61–70 s, under-1-min and 1:00–1:30 length rules | 65–72 s solo / under 2:00 group |
| Long-form 5–7 min plus the QUIZ variation, YouTube Part 1/Part 2 split, horizontal 16:9 rules | On hold: vertical only |
| Thumbnail v3/v4 and "comic for all" | Old style with fire/silver/chrome rotation |
| Gold text watermark (bottom-right) | Watermark v2, top-left |
| PHT / UTC-4 / UTC+7 time zones | Shanghai UTC+8 |
| "Post without asking" | Review first, then "post" |
| Countdown, ticking-clock and object-narrator structures | Dropped (myth-vs-truth restored 2026-12-06 as the hook) |

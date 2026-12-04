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

## 0. PRIORITY ORDER (when two rules clash, the higher one wins)
1. **Safety and truth.** Verified facts only. Say "allegedly" for disputed claims, and use court records for crime topics. No real likeness, logos or voice clones. Never sexualize anyone or glamorize drugs or violence.
2. **The user's newest instruction.** It beats anything written here.
3. **#1 goal: audience retention.** Every choice of voice, speed, length, cuts and visuals is judged by "does it keep people watching?"
4. Format and style rules (sections 2–8).
5. Posting and admin (sections 9–11).

## 1. KEYWORDS AND TRIGGERS
| User says | Do this |
|---|---|
| **"content <artist/topic>"** | Start right away, with no questions. Follow every current rule, finish, send the preview, then wait for "post". |
| **"dog"** (or "cow") | Dog world: animal heads (section 3A). "cow" now also means dog world. |
| **"human"** | Human mode: detailed human heads (section 3B), same story rules. |
| **"Shaolin world"** | Kung-fu world in dog style (section 3C), unless "human" is also said. |
| **"sample"** | Send the 720p preview now (or 3–5 style options before changing a style). |
| **"post" / "post now pick the best time"** | Schedule in the best open slot on all platforms, add a Google Calendar event, then report the links. |
| **"growth"** | Short channel report right away (section 11). |
| **a new rule** | Save it into this file (in place), say in 1–2 lines what changes, and use it for new videos. Re-make old videos only if the user says yes. |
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
- **Calm hands.** While talking, the arms rest at the sides. The voice, lip sync, face, a slow nod and a slight sway carry the talking. No gesture loops and no folded-arm switching. Hands move only when the action needs it (mic, phone, a handoff gesture).
- **Lip sync:**
  - The mouth follows the audio loudness frame by frame (cows.MOUTH/MOUTH2, human `E.LIP['fn']`).
  - The mouth is closed in silences.
  - In groups, only the current speaker's mouth moves (`plan["speakers"]`, `plan["members"]`).
- **Poses match the script:**
  - sit when seated (court, car, bunk, desk)
  - walk when entering or leaving
  - run when chasing
  - dance only at parties and concerts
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
- **Review first:** every finished video is sent as a 720p preview (in chat and on the Previews page). It is posted only after the user says "post".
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
  - Facebook Page: needs reconnecting (it is missing from the vidIQ list). Retry FB when it is back.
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
- [ ] Preview sent. Post only after "post". Add the calendar event and report the links.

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
| Countdown, myth-vs-fact, ticking-clock and object-narrator structures | Dropped |

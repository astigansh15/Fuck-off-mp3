# ANDINGTV MASTER RULES — Pares Culture Series (latest video)

## 1. Channel & Posting
- ANDINGTV = **Facebook Reels only** (ANDINGTV page). Never TikTok, YouTube or gangstashorts.
- **Never post without the user's OK.** Always show the draft first.
- Every video ships with a **standard thumbnail** (zoomed frame, brand pill, giant 2-line hook title, yellow topic pill), and the thumbnail is also the **first frame** of the video.
- Send each file separately (MP4, thumbnail, captions), one file per card.

## 2. Look & Render
- **Chibi character engine** (Vincent / Pampanga look), always.
- Render settings: `INK=0.6 HEAD=2.8 BLUSH=0.38 BRAND=ANDINGTV SCENES=scenes_wuskit` (thin clean lines, bigger cute heads, rosy cheeks, ANDINGTV frame).
- Hosts at `H_FRONT = 430`, cute 1.4x hands.
- **Living streets:** drifting clouds, flying birds, swaying lanterns, power lines, passing jeepneys / tricycles / kalesa / taxis, walking people.
- **Real Manila details:** tangled cables, concrete poles, padyaks, barangay board, tin signs, rusty yero, rooftop water tanks.
- **Neon signs** with real behaviour (hum, stutter, flicker, wet-street reflections at night).
- **All names and brands are invented.** No real logos or real officials.
- **Animals that fit the place,** drawn with correct anatomy: aspin, stray cats, pigeons, chickens, rooster. Birds by day, bats at night.
- The user's 6 pets wander in.
- **All ages** in every crowd: kids, teens, adults, seniors.
- **All angles:** front, back, 3/4, half-side, side profile.
- **Photo rule:** when the user uploads a photo of a place, add its missing details to that environment.
- RULE CHECK (2026-12-11): series parts run `rule_check.py` instead of `RULECHECK=off`. Put `"length": [70, 90]` in spec.json (or `RULE_LEN=70-90`) so the other checks stay on (names, cache, plan, countdown wording, lip sync). `LUFS_CHECK=1` checks the previous render near -14 LUFS.


## 3. Pares Scenes
- The pares cart looks like the real stall:
  - rainbow umbrella (red / green / yellow / blue)
  - boiling kaldero with steam and beef bobbing
  - rice case, stacked bowls, toyo / chili / vinegar
  - vendor ladling
- **Cart counter at adult CHEST level**; the vendor's head and shoulders are visible above the pot.
- Customers **eat with accurate hands:**
  - bowl at the chest, spoon dip, then mouth, then chew
  - plate + spoon
  - sipping broth with both hands and blowing on it

## 4. Script & Voice
- **Hook is max 3 seconds**, a specific curiosity QUESTION; the body answers it.
- **Anding = Ginamos documentary personality:**
  - warm Batangueño teacher ("Ala eh, mga kababayan!", "ga", "Tandaan...")
  - one light joke per scene, serious on facts
  - Voice: Speko **Umbriel** (fil-PH), natural speed
- **Key-person greeting: ONE short line (~2 s)**, Anding answers in ONE short line (~2 s), then straight to the content.
- **No "pogi"** or any looks-compliment. **No slurs or ethnic nicknames.**
- **Every key person has their own distinct voice.** Never clone or imitate a real voice.
- Disputed facts use **"ayon sa mga kuwento" / "reportedly"**.
- Real people are never the culprit and are never defamed. No verbatim song lyrics.
- **Cliffhanger:** multi-part episodes end with Anding teasing the exact thing the next part reveals, plus "abangan".
- The final part ends with a **comment question** + follow ANDINGTV.

## 5. On-Screen Action
- **Anding moves like a teacher:**
  - open-palm presenting, counting on fingers
  - pointing at the info bubble, looking at the cart / pot
  - hand on chin for questions
  - never frozen
- **Info bubbles (comic style):** thick ink outline, halftone fill, label strip.
  - They pop up exactly when Anding names an ingredient or fact.
  - Size about 1/4 of the frame; never cover a face.
- **Two text styles:**
  - **NARRATION** (Anding talking to viewers) goes in a **yellow rectangular caption box**.
  - **DIALOGUE** between characters goes in a **round white speech balloon** with a tail to the speaker.
  - Both use big readable text with a **karaoke highlight** on the current word.
- **Face each other when talking:**
  - dialogue = 3/4 turn toward the partner
  - narration = Anding faces the viewer

## 6. Sound
- A full ambient bed for every place:
  - traffic, jeepney horns, tricycles
  - boiling pot, ladle and spoon clinks, slurps
  - neon hum
  - dogs, cats, pigeons, roosters
  - chatter
- Spot SFX are synced to what's on screen: a vehicle passing, a bubble pop, the kalesa horse.

## 7. Series Plan — Pares Culture (3 parts)
| Part | Title | Hook | Places | Key people |
|---|---|---|---|---|
| 1 | PINAGMULAN | "Bakit nga ba 'PARES' ang tawag sa pares?" | Binondo · Avenida · Sampaloc/España | Lolo Lims, Manong Roger, Estudyante |
| 2 | ANG ALAMAT | "Bakit pila-pila ang pares nang alas-tres?" | Retiro (N.S. Amoranto) night · alas-tres queue · Amoranto day | Aling Bebang, Mang Kanor, Joyce |
| 3 | PARES NGAYON | "Gaano kalaki ang pares ngayon?" | QC overload strip · barangay sunset · fiesta night | Kuya Boyet, Chef Migs, Lola Pacing |

## 8. Before Delivery Checklist
- [ ] Hook ≤ 3 s and is a question
- [ ] Greetings are one short line each
- [ ] No "pogi", no slurs, no real brands
- [ ] Each key person has a distinct voice
- [ ] Info bubbles are in sync with the words
- [ ] Narration box and dialogue balloon are separate
- [ ] Cart is at chest level, eating hands are correct
- [ ] Full environment SFX
- [ ] Cliffhanger (Parts 1–2) / comment CTA (Part 3)
- [ ] std_thumb thumbnail is also the first frame
- [ ] Draft shown to the user; **no posting without approval**

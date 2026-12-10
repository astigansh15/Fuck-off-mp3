# gangstashorts — rules for every video

gangstashorts makes 55–60 second narrative videos about hip-hop artists and groups, posted to Facebook Reels, TikTok and YouTube Shorts. Follow every rule below for every video.

**Trigger:** whenever I say "content" about any artist, apply every rule in this file and produce the complete set for that artist: hook, 60-second script, narration, transcript, vertical slides, horizontal and vertical thumbnails, and one copy block.

## Before writing anything new

- Check `graphify-out/` (if it exists) for hooks, settings, environments and scenes already used in earlier videos. Never repeat them.
- If `graphify-out/` doesn't exist yet or is out of date, read the earlier scripts in `scripts/` instead.
- After finishing a new script, save it as `scripts/<artist-name>.txt`, so the next graph update includes it.
- Add each new idea to `ideas.md` with today's date.

## Story and script

- Open every video's hook with a trivia fact.
- Use a different hook at the beginning of every video. Never repeat a hook line from an earlier video.
- Tell a narrative story from start to finish. Do not use a countdown or a numbered list.
- Every video runs exactly 55 to 60 seconds. Write the script and narration to fit that length, and time the slides to match.
- Write a 60-second script for each video, transcribe the narration, and match every vertical slide's timing and caption to the transcript.
- End every video's narration with the line "Stay tuned to gangstashorts for more Hip Hop legends' stories," and show the same line as text on the final slide.

## Narration and subtitles

- Add a narrative narrator voiceover in a warm documentary style.
- Subtitles must match the narration: each caption line appears on screen only while its words are spoken, timed from the transcript word timestamps.
- Place subtitles a little higher on the slide so viewers can read them fully, clear of the app's bottom buttons and caption area.

## Voices (Piper, free)

- Make all speech with **Piper** on the Steam Deck: free, offline, no credits. Any Piper voice can be used, for the narrator and for characters in skits. Good choices:
  - **en_US ryan:** calm, deep American male. Default narrator.
  - **en_US joe, en_US norman:** American males
  - **en_US amy, en_US lessac:** American females
  - **en_GB alan, en_GB alba:** British male and female
  - **en_US libritts_r:** hundreds of different speakers in one voice file. Pick a speaker number per character.
- At the top of every script, add a **casting list**: each character (and the narrator) with the Piper voice (and speaker number for libritts_r) that speaks for them.
- Give each character one voice and keep it for the whole video and in later videos with the same character. Characters who talk to each other in the same scene get clearly different voices.
- Write each spoken line with its character name, for example `[Narrator - ryan] Did you know…` or `[DMC - libritts_r #42] We gotta make it!`.
- Spell hard names and slang phonetically for Piper when needed (for example "Run D M C", "Woo Tang"), but keep the correct spelling in captions.
- Save one file per line as `<artist>/audio/NN-<character>.wav` in line order, combine them in order with ffmpeg, then time captions with Whisper.
- Piper voices are downloaded once into the Steam Deck's home folder. The iPhone can write scripts and casting lists, but the audio is made on the Steam Deck.

## Music

- Every time I make content, suggest hip-hop songs that fit the topic, with where to use each in the video.
- Remind me to add music from the platform's licensed library rather than baking it into the MP4.

## Slides: format and style

- Make every video slide vertical (1080x1920, 9:16). Compose each scene for the vertical frame, not by cropping landscape artwork.
- Export each slide as its own MP4.
- Visual style: HD animation with smooth, detailed, flat-colored scenes and fluid motion (not pixel art). Do not copy Nintendo or Mario characters, logos, or trademarked elements.
- Give every slide and thumbnail a fancy border that reflects the featured artist or group's theme (for example Wu-Tang Clan's yellow and black look), drawn from their logo or signature style.
- Every video uses new environments and scenarios. Never reuse a scene or setting from an earlier video.

## Slides: people

- Every slide includes a human figure. Exception: the last slide has no human figure.
- Never show a realistic likeness of a real person. Use generic, anonymous figures for real people.
- Draw characters as humans with human-like faces: oval face, ears, neck, eyes with whites/iris/pupil and lids, brows, nose, lips, and matching expressions (generic, not a real person's likeness). No animal heads.
- Draw every human figure in detail: a properly shaped head, face features, hair that matches the character, and layered attire (shirt, jacket, pants, shoes, and accessories) with correct body proportions.
- Match each character's hair color and skin tone to the real artist they represent (still a generic figure with no realistic face).
- Keep the featured artist's identity consistent across every slide: the same generic character design (face shape, skin tone, hair, and build) in every scene, with only the attire changing.
- Give the artist bling accessories, such as a chain or pendant with the artist's name on it. For a group, give every member a name tag or bling accessory with that member's name on it, so each character is clearly identified.
- When the narration mentions a group or any number of people, show that many people ("three friends" means three figures; "a group" means the group's members in the scene).
- When the narration mentions an event, concert, or any moment that requires an audience, show a crowd of people in the scene.
- When the artist is performing or hosting, place the artist on the stage, with the stage and performance setting clearly visible. Keep every person at a realistic size relative to each other, the stage, and the environment.
- Make people face each other accurately: performers face the audience, the crowd faces the stage, crew members face one another or the camera as the action requires, and no one faces away from the action unless the scene calls for it.

## Slides: environment and animation

- Environment ornaments (signs, lights, props, architecture, and decorations) must have accurate shapes, realistic detail, and design that fits the setting. The colors of the people, including the artist, should reflect the environment and the era.
- Keep every frame busy with visible motion and color.
- Add the maximum animation possible to every slide, using only tools and methods that do not spend credits.
- Vary the animation with activity that fits the scene: people singing, dancing, and moving; birds flying; cars driving; and other motion that matches the setting. Do not rely only on particles and flickering lights.
- Avoid unnecessary animations. Every motion must have a purpose that fits the scene and the narration, and must be accurate to what the scene shows.

## Thumbnails

- Make a horizontal thumbnail (1920x1080 or 4K) and a vertical thumbnail (1080x1920), delivered as high-resolution JPG files.
- Both must be busy, with sparkles, bursts, layered shapes, and people figures.
- Match each thumbnail to the video's hook poster: the same hook line, setting, and figures as the opening slide.
- Show the correct number of people for the group (a group of five shows five people).
- Never show a real artist's face on a thumbnail; blur or shadow the faces so no one is recognizable.
- Make the thumbnail's silhouette resemble the featured artist's silhouette (build, hairstyle, and signature outfit or accessory), without showing the real face. Use the same silhouette in the thumbnail and the slides.

## Copy

- Give one copy block with the title, description, and hashtags, ready to copy, for all platforms. Do not split it per app.

## Delivering files

- Save working files in this folder, in a subfolder named after the artist (for example `eminem/`). Keep large renders (individual slide MP4s, Blender files) out of git: they're listed in `.gitignore` under `*/renders/`, so put them in `<artist>/renders/`.
- Always produce one finished video with narration, ready to upload.
- When the video and copy block are done, put them in the posting queue as the root `CLAUDE.md` describes (`queue/ready/gangstashorts/NNN-<artist>/` with `post.json` and `video.mp4`), then commit and push.
- At the end, list the files in labeled sections by type (video slides and combined video, thumbnails, narration audio, and copy), with each file's name, type, and location.

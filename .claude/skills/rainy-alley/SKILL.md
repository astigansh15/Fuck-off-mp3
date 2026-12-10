---
name: rainy-alley
description: Build and render a cinematic, realistic rainy night alley in Blender using only Blender (no downloads). Use when Andeng asks for the rain alley, a rainy night scene, a moody alley backdrop or clip, or wants to tweak its rain, lights, fog or camera. Rendering only works on the Steam Deck.
---

# Rainy alley (Blender, procedural)

`scripts/rainy_alley.py` builds the whole scene from code: brick and plaster walls,
wet asphalt with ripples, fire escape, props, neon signs, sodium lamp, volumetric
fog, particle rain and a slow dolly camera. Nothing is downloaded.

## Where to run it

- **Steam Deck:** can render. Blender is installed in the home folder.
- **iPhone / cloud session:** no Blender. Edit the script and explain; do not try to render.
  Say: "Open this project on the Steam Deck and say 'render rainy alley'."

## Run it (on the Deck, from this skill's folder)

```
blender -b -P scripts/rainy_alley.py -- --still --draft --out stills   # fast test frame
blender -b -P scripts/rainy_alley.py -- --still --out stills           # full 1920x1080 frame
blender -b -P scripts/rainy_alley.py -- --anim --vertical --out clips  # video, 1080x1920
```

Always render **one still first**, show it to Andeng, and only make video after he approves.

Flags: `--stage N|name`, `--all-stages`, `--still`, `--anim`, `--draft`, `--vertical`,
`--seconds N`, `--out DIR`, `--save`.

## Build steps (each adds to the one before)

1 shapes, 2 colours, 3 textures, 4 wet, 5 lights, 6 fog, 7 rain, 8 film.
Use `--stage <name>` to stop at one step, or `--all-stages` for a draft still of every step.
When something looks wrong, find the step where it first appears.

## Knobs at the top of the script

`LIGHT_SCALE` (too dark/bright), `FOG_DENSITY` (haze), `RAIN_ALIVE` (rain amount),
`RAIN_WIND` (sideways lean, 0 = straight), `ADD_FIGURE` (silhouette), `SECONDS`, `SEED`.

## Rules

- The script has not been test-rendered in the cloud; expect small fixes after the first
  Deck run. Fix them in the script and re-render a draft still.
- No music or sound in the MP4. Remind Andeng to add music from Facebook's licensed library.
- To post a clip, follow the root `CLAUDE.md` queue rules; keep `video.mp4` under 95 MB
  (re-encode with ffmpeg at a lower bitrate if bigger).
- Do not commit rendered stills or clips here unless they go into the queue.

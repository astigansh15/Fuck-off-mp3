# Content hub: gangstashorts + AndingTV

This project is Andeng's shared home for two Facebook pages. He opens it from two places:

- **Steam Deck** (Claude Code in a terminal): can render videos. Blender, ffmpeg, Piper and faster-whisper are installed there in the home folder.
- **iPhone** (Claude app → Code, cloud session): for writing ideas, scripts and captions. Don't try to render video there; leave rendering for the Deck.

## Folders

```
gangstashorts/   rules (CLAUDE.md), ideas.md, scripts/, and work in progress per artist
andingtv/        rules (CLAUDE.md), ideas.md, posts.txt (post log with stats)
queue/ready/<page>/<NNN-short-name>/   posts waiting to be published automatically
queue/posted/<page>/                   posts already published (moved here by the robot)
scripts/post_to_facebook.py           the posting robot
.github/workflows/post.yml            runs the robot on a schedule on GitHub
```

## Which rules apply

Before any work for a page, read that page's `CLAUDE.md` (`gangstashorts/CLAUDE.md` or `andingtv/CLAUDE.md`) and follow it. If it's unclear which page a request is for, ask.

## When Andeng types an idea

Messages like "idea: …", "new idea …" or "content <artist>":

1. Add the idea to that page's `ideas.md` with today's date.
2. Write what the page's rules ask for (for gangstashorts: hook, 60-second script, copy block; for AndingTV: caption and hashtags), and save it in the page's folder.
3. If a video is needed:
   - **On the Steam Deck:** make it, following the page's rules.
   - **On the iPhone:** stop after the script and copy, and tell Andeng: "Script is ready. Open this project on the Steam Deck and say 'render <name>' to make the video."
4. When the post is complete, put it in the queue (below) and commit and push, so the robot can publish it.

## Putting a post in the queue

Create `queue/ready/<page>/<NNN-short-name>/`, where `<page>` is `gangstashorts` or `andingtv` and `NNN` is the next number (001, 002 …). The robot posts the lowest number first. Inside:

- `post.json`:
  ```json
  {
    "title": "Eminem: The Story From 8 Mile to the Oscars",
    "message": "The full caption with hashtags, exactly as it should appear on Facebook"
  }
  ```
- `video.mp4` (optional). Without a video, the robot makes a text post with `message`.
- Keep `video.mp4` under 95 MB: GitHub refuses files over 100 MB. If it's bigger, re-encode it with ffmpeg at a lower bitrate.
- Don't put music in the MP4. Remind Andeng to add music from Facebook's licensed library after posting.

The robot posts one item per page each time it runs, then moves it to `queue/posted/<page>/`.

## Never

- Never write a Facebook token, password or page access key into any file. This project is **public**. Tokens live only in GitHub's Secrets settings.
- Never delete anything in `queue/posted/`; it's the record of what went out.

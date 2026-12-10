# Content hub: gangstashorts + AndingTV

One place for both Facebook pages. Type an idea from your **Steam Deck** or your **iPhone**, and Claude turns it into a post. GitHub publishes the posts by itself, twice a day.

## How it works

1. **Type an idea** to Claude in this project, for example `idea: Run-DMC's Adidas deal` or `content Cypress Hill`.
   - On the **iPhone**: Claude app → **Code** → choose this project.
   - On the **Steam Deck**: `cd ~/content-hub && claude`.
2. Claude writes the script and caption following the page's rules (`gangstashorts/CLAUDE.md`, `andingtv/CLAUDE.md`).
3. Videos are made on the **Steam Deck** (Blender, Piper, Whisper, ffmpeg). The iPhone writes the script and leaves the video for the Deck.
4. Finished posts go into `queue/ready/<page>/`. The **posting robot** publishes the next one for each page at **9:17 AM and 7:17 PM Manila time**, and moves it to `queue/posted/`.

To post right away: GitHub → this project → **Actions** → **Post to Facebook** → **Run workflow**.

## One-time setup

### 1. Get the project on the Steam Deck

```
cd ~
git clone https://github.com/astigansh15/Fuck-off-mp3.git content-hub
```

Move anything you already made in `~/gangstashorts` or `~/andingtv` into `~/content-hub/gangstashorts` or `~/content-hub/andingtv`.

### 2. Connect your Facebook pages (the robot can't post without this)

The robot needs a **Page ID** and a **Page access token** for each page. The tokens are like passwords for posting.

1. Go to developers.facebook.com, create an app, and use the **Graph API Explorer**.
2. Give it the permissions **pages_manage_posts** and **pages_read_engagement**, and log in as the admin of both pages.
3. Get each page's ID and a **long-lived** Page access token. A short-lived token stops working after about an hour.
4. In GitHub: this project → **Settings** → **Secrets and variables** → **Actions** → **New repository secret**. Add four:
   - `GANGSTASHORTS_PAGE_ID`
   - `GANGSTASHORTS_PAGE_TOKEN`
   - `ANDINGTV_PAGE_ID`
   - `ANDINGTV_PAGE_TOKEN`

A page without its secrets is skipped, so you can set up one page first.

The robot can post only to Facebook **Pages**, not to a personal profile. If AndingTV is a profile, it needs to be a Page (or use Facebook's professional mode) first.

## Important

- **This project is public.** Anyone can see the scripts, ideas and queued captions. Tokens are safe only in GitHub Secrets: never put one in a file. To keep your ideas private, make the project private in Settings → General → Danger Zone → Change visibility.
- Videos must be under 100 MB to go into GitHub. Claude keeps them under 95 MB.
- Add music from Facebook's licensed library after a post goes out; the robot doesn't add music.

## Files

```
CLAUDE.md                     how Claude works in this project
gangstashorts/CLAUDE.md       gangstashorts video rules
gangstashorts/ideas.md        idea list
gangstashorts/scripts/        finished scripts
andingtv/CLAUDE.md            AndingTV rules
andingtv/ideas.md             idea list
andingtv/posts.txt            post log with stats
queue/ready/                  waiting to be posted
queue/posted/                 already posted
scripts/post_to_facebook.py   the posting robot
.github/workflows/post.yml    the schedule
```

"""Build the one-tap 'gangstashorts Previews' page.
usage: python3 previews_page.py   (reads previews_site/videos.json, writes previews_site/index.html)
videos.json: [{"id","title","dur","post_utc","file","poster"}], newest first.
"""
import json, os, html
D = '/home/user/gangstashorts/previews_site'
V = json.load(open(os.path.join(D, 'videos.json')))

def mmss(s):
    s = int(round(s)); return f'{s // 60}:{s % 60:02d}'

cards = []
for v in V:
    t = html.escape(v['title'])
    when = v.get('post_utc', '')
    cards.append(f'''<article class="clip" id="{v['id']}">
  <video controls playsinline preload="none" poster="{v['poster']}" src="{v['file']}"></video>
  <div class="meta">
    <h2>{t}</h2>
    <p class="facts"><span>{mmss(v['dur'])}</span><span class="post" data-utc="{when}">{'Posting ' + when.replace('T', ' ').replace(':00Z', ' UTC') if when else 'Not scheduled yet'}</span></p>
  </div>
</article>''')

page = f'''<title>gangstashorts Previews</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Anton&family=Inter:wght@400;600&display=swap">
<style>
/* layout: one column of tall phone-shaped players, newest first, like a TikTok feed you tap through */
:root {{
  --bg: #f6f1e7; --panel: #ffffff; --ink: #18120a; --muted: #6b5d48; --gold: #b07d12; --line: #e3d7c1;
  --display: "Anton", Impact, "Arial Narrow", sans-serif; --body: "Inter", system-ui, sans-serif;
}}
@media (prefers-color-scheme: dark) {{ :root:not([data-theme="light"]) {{
  --bg: #0f0c08; --panel: #1a150e; --ink: #f4ead6; --muted: #b3a283; --gold: #f2c14e; --line: #33291b; color-scheme: dark }} }}
:root[data-theme="dark"] {{ --bg: #0f0c08; --panel: #1a150e; --ink: #f4ead6; --muted: #b3a283; --gold: #f2c14e; --line: #33291b; color-scheme: dark }}
body {{ background: var(--bg); color: var(--ink); font-family: var(--body); font-size: 15px; }}
.wrap {{ max-width: 980px; margin: 0 auto; padding-block: 28px 48px;
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)); }}
header h1 {{ font-family: var(--display); font-weight: 400; font-size: clamp(34px, 7vw, 56px); letter-spacing: .02em; margin: 0; color: var(--gold); text-wrap: balance; }}
header p {{ color: var(--muted); margin: 6px 0 22px; max-width: 60ch; }}
.feed {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 22px; }}
.clip {{ background: var(--panel); border: 1px solid var(--line); border-radius: 14px; overflow: hidden; min-width: 0; display: flex; flex-direction: column; }}
.clip video {{ width: 100%; aspect-ratio: 9 / 16; max-width: 100%; background: #000; display: block; }}
.meta {{ padding: 12px 14px 14px; display: grid; gap: 6px; }}
.meta h2 {{ font-family: var(--display); font-weight: 400; font-size: 21px; line-height: 1.15; margin: 0; letter-spacing: .02em; text-wrap: balance; }}
.facts {{ margin: 0; display: flex; flex-wrap: wrap; gap: 6px 14px; color: var(--muted); font-size: 13px; font-variant-numeric: tabular-nums; }}
.facts span:first-child {{ color: var(--gold); font-weight: 600; }}
</style>
<div class="wrap">
<header><h1>gangstashorts Previews</h1>
<p>Tap play on any video to watch the 720p preview. Newest videos are first. Post times are shown in your phone's time.</p></header>
<main class="feed">
{chr(10).join(cards)}
</main>
</div>
<script>
document.querySelectorAll('.post[data-utc]').forEach(function (el) {{
  var u = el.getAttribute('data-utc'); if (!u) return;
  var d = new Date(u); if (isNaN(d)) return;
  el.textContent = 'Posting ' + d.toLocaleString(undefined, {{ weekday: 'short', month: 'short', day: 'numeric', hour: 'numeric', minute: '2-digit' }}) + ' (your time)';
}});
document.addEventListener('play', function (e) {{
  document.querySelectorAll('video').forEach(function (v) {{ if (v !== e.target) v.pause(); }});
}}, true);
</script>
'''
open(os.path.join(D, 'index.html'), 'w').write(page)
print('ok', len(V), 'videos')

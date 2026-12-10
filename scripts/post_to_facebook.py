"""Publish the next queued post for each Facebook page.

Queue layout:
    queue/ready/<page>/<NNN-name>/post.json   {"title": "...", "message": "..."}
    queue/ready/<page>/<NNN-name>/video.mp4   optional; without it a text post is made

For each page, the folder with the lowest name is posted, then moved to
queue/posted/<page>/ with a result.json recording the Facebook post id.

Credentials come only from environment variables (GitHub Secrets):
    GANGSTASHORTS_PAGE_ID, GANGSTASHORTS_PAGE_TOKEN
    ANDINGTV_PAGE_ID,      ANDINGTV_PAGE_TOKEN
A page whose credentials are missing is skipped, not failed.

Usage:
    python scripts/post_to_facebook.py            # post for real
    python scripts/post_to_facebook.py --dry-run  # show what would be posted
"""

import argparse
import json
import os
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
READY = ROOT / "queue" / "ready"
POSTED = ROOT / "queue" / "posted"
PAGES = ["gangstashorts", "andingtv"]

# Without a version in the URL, Facebook uses the app's default Graph API version.
# Set GRAPH_API_VERSION (for example "v23.0") to pin one.
_version = os.environ.get("GRAPH_API_VERSION", "").strip()
_prefix = f"/{_version}" if _version else ""
GRAPH = f"https://graph.facebook.com{_prefix}"
GRAPH_VIDEO = f"https://graph-video.facebook.com{_prefix}"


def next_item(page):
    folder = READY / page
    if not folder.is_dir():
        return None
    items = sorted(p for p in folder.iterdir() if p.is_dir() and (p / "post.json").is_file())
    return items[0] if items else None


def load_post(item):
    data = json.loads((item / "post.json").read_text(encoding="utf-8"))
    message = (data.get("message") or "").strip()
    if not message:
        raise ValueError(f"{item.relative_to(ROOT)}/post.json has no 'message'")
    return {"title": (data.get("title") or "").strip(), "message": message}


def publish(page_id, token, item, post):
    import requests  # imported here so --dry-run works without it

    video = item / "video.mp4"
    if video.is_file():
        with video.open("rb") as fh:
            resp = requests.post(
                f"{GRAPH_VIDEO}/{page_id}/videos",
                data={"title": post["title"], "description": post["message"], "access_token": token},
                files={"source": ("video.mp4", fh, "video/mp4")},
                timeout=900,
            )
    else:
        resp = requests.post(
            f"{GRAPH}/{page_id}/feed",
            data={"message": post["message"], "access_token": token},
            timeout=120,
        )
    try:
        body = resp.json()
    except ValueError:
        body = {"raw": resp.text[:500]}
    if resp.status_code != 200 or "error" in body:
        err = body.get("error", body)
        # Never print the token; Facebook's error messages don't include it.
        raise RuntimeError(f"Facebook refused the post ({resp.status_code}): {json.dumps(err)[:500]}")
    return body


def archive(page, item, result):
    dest_dir = POSTED / page
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / item.name
    if dest.exists():
        dest = dest_dir / f"{item.name}-{datetime.now(timezone.utc):%Y%m%d%H%M%S}"
    shutil.move(str(item), str(dest))
    # Keep the record small: drop the video once it is published.
    (dest / "video.mp4").unlink(missing_ok=True)
    (dest / "result.json").write_text(json.dumps(result, indent=2), encoding="utf-8")
    return dest


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    failures = 0
    for page in PAGES:
        item = next_item(page)
        if item is None:
            print(f"[{page}] queue empty")
            continue
        try:
            post = load_post(item)
        except (ValueError, json.JSONDecodeError) as exc:
            print(f"[{page}] skipped {item.name}: {exc}")
            failures += 1
            continue
        kind = "video" if (item / "video.mp4").is_file() else "text"
        print(f"[{page}] next: {item.name} ({kind}) - {post['title'] or post['message'][:60]}")
        if args.dry_run:
            continue

        page_id = os.environ.get(f"{page.upper()}_PAGE_ID", "").strip()
        token = os.environ.get(f"{page.upper()}_PAGE_TOKEN", "").strip()
        if not page_id or not token:
            print(f"[{page}] skipped: add {page.upper()}_PAGE_ID and {page.upper()}_PAGE_TOKEN in GitHub Secrets")
            continue
        try:
            body = publish(page_id, token, item, post)
        except Exception as exc:  # leave the item in ready/ so it is retried next run
            print(f"[{page}] FAILED, will retry next run: {exc}")
            failures += 1
            continue
        result = {
            "page": page,
            "type": kind,
            "facebook_id": body.get("id") or body.get("post_id"),
            "posted_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "title": post["title"],
        }
        dest = archive(page, item, result)
        print(f"[{page}] posted {item.name} -> {dest.relative_to(ROOT)} (id {result['facebook_id']})")

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

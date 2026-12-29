"""RSS 피드의 최신 글을 README의 BLOG-POST-LIST 마커 사이에 넣는다. 실패하면 종료 코드 1."""

import os
import re
import sys
from pathlib import Path

import feedparser

README = Path(__file__).resolve().parent.parent / "README.md"
MAX_POSTS = 5
START, END = "<!-- BLOG-POST-LIST:START -->", "<!-- BLOG-POST-LIST:END -->"


def render(entries):
    # 날짜가 없는 글은 맨 뒤로 보낸다
    entries = sorted(entries, key=lambda e: tuple(e.get("published_parsed") or ()), reverse=True)
    lines = []
    for e in entries[:MAX_POSTS]:
        title = re.sub(r"([\\\[\]<>])", r"\\\1", e.title)
        date = e.get("published_parsed")
        lines.append(f"- [{title}]({e.link})" + (f" ({date[0]}-{date[1]:02}-{date[2]:02})" if date else ""))
    return "\n".join(lines)


def replace_block(readme, block):
    if readme.count(START) != 1 or readme.count(END) != 1:
        sys.exit("ERROR: README.md에 BLOG-POST-LIST 마커가 한 쌍 있어야 합니다.")
    head, rest = readme.split(START)
    return f"{head}{START}\n{block}\n{END}{rest.split(END)[1]}"


if __name__ == "__main__":
    feed = feedparser.parse(os.environ["RSS_URL"])
    if not feed.entries:
        sys.exit(f"ERROR: 피드에 글이 없습니다 (HTTP {feed.get('status')}).")
    text = README.read_text(encoding="utf-8")
    README.write_text(replace_block(text, render(feed.entries)), encoding="utf-8")

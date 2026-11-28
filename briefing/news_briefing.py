"""
news_briefing.py
Collects the latest AI news from 3 free RSS feeds and saves the
newest 10 articles (title and link) to news.json.

How to run (in Terminal):
    cd "/Users/bibinpv/Desktop/Claude AI/Project/ai-course/ai-project/briefing"
    python3 news_briefing.py

Nothing to install: it only uses tools that come with Python.
"""

import json
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

# The 3 news feeds. To change the topic, swap these links for other RSS feeds.
FEEDS = {
    "TechCrunch": "https://techcrunch.com/category/artificial-intelligence/feed/",
    "MIT Technology Review": "https://www.technologyreview.com/topic/artificial-intelligence/feed",
    "VentureBeat": "https://venturebeat.com/category/ai/feed/",
}

HOW_MANY = 10  # how many articles to keep in total
OUTPUT_FILE = Path(__file__).resolve().parent / "news.json"

ATOM = "{http://www.w3.org/2005/Atom}"
OLDEST = datetime.min.replace(tzinfo=timezone.utc)


def download(url):
    """Fetch the feed from the internet (like opening the link in a browser)."""
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (news-briefing script)"})
    with urllib.request.urlopen(request, timeout=20) as response:
        return response.read()


def read_date(text):
    """Turn the feed's date text into a real date so we can sort by newest."""
    if not text:
        return OLDEST
    text = text.strip()
    try:
        date = parsedate_to_datetime(text)  # RSS style: "Thu, 26 Nov 2026 20:03:54 +0000"
    except (TypeError, ValueError):
        try:
            date = datetime.fromisoformat(text.replace("Z", "+00:00"))  # Atom style: "2026-11-26T20:03:54Z"
        except ValueError:
            return OLDEST
    if date.tzinfo is None:
        date = date.replace(tzinfo=timezone.utc)
    return date


def read_feed(source, xml_bytes):
    """Pull out the title, link and date of every article in one feed."""
    root = ET.fromstring(xml_bytes)
    articles = []

    # RSS feeds list articles as <item>
    for item in root.iter("item"):
        articles.append({
            "title": (item.findtext("title") or "").strip(),
            "link": (item.findtext("link") or "").strip(),
            "source": source,
            "date": read_date(item.findtext("pubDate")),
        })

    # Atom feeds list articles as <entry>
    for entry in root.iter(ATOM + "entry"):
        link = entry.find(ATOM + "link")
        articles.append({
            "title": (entry.findtext(ATOM + "title") or "").strip(),
            "link": link.get("href", "") if link is not None else "",
            "source": source,
            "date": read_date(entry.findtext(ATOM + "updated") or entry.findtext(ATOM + "published")),
        })

    return [a for a in articles if a["title"] and a["link"]]


def main():
    all_articles = []
    for source, url in FEEDS.items():
        try:
            found = read_feed(source, download(url))
            print(f"{source}: found {len(found)} articles")
            all_articles.extend(found)
        except Exception as problem:
            # One broken feed shouldn't stop the others
            print(f"{source}: couldn't read this feed ({problem})")

    # Newest first, keep the top 10
    all_articles.sort(key=lambda a: a["date"], reverse=True)
    newest = all_articles[:HOW_MANY]

    output = [
        {
            "title": a["title"],
            "link": a["link"],
            "source": a["source"],
            "published": a["date"].strftime("%Y-%m-%d") if a["date"] != OLDEST else "",
        }
        for a in newest
    ]

    OUTPUT_FILE.write_text(json.dumps(output, indent=2, ensure_ascii=False))
    print(f"\nSaved {len(output)} articles to {OUTPUT_FILE.name}")
    for number, a in enumerate(output, start=1):
        print(f"{number:2}. [{a['source']}] {a['title']}")


if __name__ == "__main__":
    main()

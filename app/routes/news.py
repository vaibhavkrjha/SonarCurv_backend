from fastapi import APIRouter
import feedparser
from bs4 import BeautifulSoup

router = APIRouter()

FEEDS = [
    "https://feeds.feedburner.com/TheHackersNews",
    "https://www.bleepingcomputer.com/feed/",
    "https://cyware.com/allnews/feed",
    "https://www.darkreading.com/rss.xml",
    "https://www.proofpoint.com/us/rss.xml",
    "https://securelist.com/feed/"
]

@router.get("/")
def get_news():
    articles = []
    for feed in FEEDS:
        try:
            parsed = feedparser.parse(feed)
            for entry in parsed.entries:
                raw = entry.get("summary", "") + entry.get("title", "")
                articles.append({
                    "title": entry.get("title", ""),
                    "link": entry.get("link", ""),
                    "published": entry.get("published", "Unknown"),
                    "content": BeautifulSoup(raw, "html.parser").text.strip(),
                    "source": entry.get("link", "").split("/")[2] if entry.get("link") else "Unknown"
                })
        except:
            continue
    return {"articles": articles}

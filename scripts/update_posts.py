"""Replace the Sky Workbench block in README.md with the latest posts from the blog's RSS feed."""

import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
from pathlib import Path

FEED = "https://skyworkbench.com/rss.xml"
README = Path(__file__).resolve().parent.parent / "README.md"
LIMIT = 3
BLOCK = re.compile(r"(<!-- skyworkbench:start -->\n).*?(<!-- skyworkbench:end -->)", re.S)


def latest_posts():
    request = urllib.request.Request(FEED, headers={"User-Agent": "profile-readme-updater"})
    with urllib.request.urlopen(request, timeout=30) as response:
        channel = ET.fromstring(response.read()).find("channel")
    for item in channel.findall("item")[:LIMIT]:
        date = parsedate_to_datetime(item.findtext("pubDate")).date().isoformat()
        title = item.findtext("title").strip().replace("[", "\\[").replace("]", "\\]")
        yield f"- [{title}]({item.findtext('link').strip()}) ({date})"


def main():
    posts = "\n".join(latest_posts())
    if not posts:
        sys.exit("The feed has no posts; leaving README.md unchanged.")
    text = README.read_text()
    updated, count = BLOCK.subn(lambda m: m.group(1) + posts + "\n" + m.group(2), text)
    if count != 1:
        sys.exit("README.md must contain exactly one skyworkbench block.")
    README.write_text(updated)


if __name__ == "__main__":
    main()

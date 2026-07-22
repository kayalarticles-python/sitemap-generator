import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from collections import deque
from xml.etree.ElementTree import Element, SubElement, ElementTree
from datetime import datetime

START_URL = "https://example.com/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

visited = set()
queue = deque([START_URL])

domain = urlparse(START_URL).netloc

while queue:
    url = queue.popleft()

    if url in visited:
        continue

    visited.add(url)

    try:
        print(f"Scanning: {url}")

        r = requests.get(url, headers=headers, timeout=15)

        if "text/html" not in r.headers.get("Content-Type", ""):
            continue

        soup = BeautifulSoup(r.text, "html.parser")

        for a in soup.find_all("a", href=True):
            link = urljoin(url, a["href"])
            parsed = urlparse(link)

            # Remove fragments
            clean = parsed._replace(fragment="").geturl()

            # Stay on same domain
            if parsed.netloc == domain:
                if clean not in visited:
                    queue.append(clean)

    except Exception as e:
        print(e)

# -----------------------------
# Save TXT
# -----------------------------
with open("all_pages.txt", "w", encoding="utf-8") as f:
    for page in sorted(visited):
        f.write(page + "\n")

# -----------------------------
# Generate sitemap.xml
# -----------------------------
urlset = Element(
    "urlset",
    xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
)

today = datetime.now().strftime("%Y-%m-%d")

for page in sorted(visited):
    url = SubElement(urlset, "url")

    loc = SubElement(url, "loc")
    loc.text = page

    lastmod = SubElement(url, "lastmod")
    lastmod.text = today

    changefreq = SubElement(url, "changefreq")
    changefreq.text = "weekly"

    priority = SubElement(url, "priority")

    if page.rstrip("/") == START_URL.rstrip("/"):
        priority.text = "1.0"
    else:
        priority.text = "0.8"

tree = ElementTree(urlset)
tree.write(
    "sitemap.xml",
    encoding="utf-8",
    xml_declaration=True
)

print(f"\nFound {len(visited)} pages")
print("Saved:")
print("  ? all_pages.txt")
print("  ? sitemap.xml")

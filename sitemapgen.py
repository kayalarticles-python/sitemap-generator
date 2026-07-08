import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from collections import deque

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

            # Remove fragments (#section)
            clean = parsed._replace(fragment="").geturl()

            # Stay on same domain
            if parsed.netloc == domain:
                if clean not in visited:
                    queue.append(clean)

    except Exception as e:
        print(e)

with open("all_pages.txt", "w", encoding="utf-8") as f:
    for page in sorted(visited):
        f.write(page + "\n")

print(f"Found {len(visited)} pages")

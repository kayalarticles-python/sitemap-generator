# Website Page Link Extractor (Python Web Crawler)

A simple Python web crawler that automatically discovers and extracts all internal pages of a website by following every internal hyperlink.

Unlike XML sitemap parsing, this crawler scans the website itself, making it useful when:

- The sitemap contains only limited URLs
- Some pages are missing from the sitemap
- The website has no sitemap
- You want to discover all reachable internal pages

---

## Features

- Crawls an entire website automatically
- Finds all internal URLs
- Ignores external websites
- Removes duplicate URLs
- Removes URL fragments (#section)
- Saves all discovered pages into a text file
- Simple and lightweight
- No Selenium required

---

## Requirements

Python 3.8+

Install dependencies:

```bash
pip install requests beautifulsoup4
```

---

## Project Structure

```
.
├── sitemapgen.py
├── all_pages.txt      # Generated after crawling
└── README.md
```

---

## Configuration

Open **sitemapgen.py**

Replace:

```python
START_URL = "website_URL here"
```

with your website:

```python
START_URL = "https://example.com/"
```

---

## Run

```bash
python sitemapgen.py
```

Example output:

```
Scanning: https://example.com/
Scanning: https://example.com/about/
Scanning: https://example.com/services/
Scanning: https://example.com/contact/

Found 437 pages
```

---

## Output

The crawler generates:

```
all_pages.txt
```

Example:

```
https://example.com/
https://example.com/about/
https://example.com/contact/
https://example.com/services/
https://example.com/blog/post-1/
```

---

## How It Works

1. Starts from the homepage.
2. Downloads the HTML.
3. Extracts every hyperlink.
4. Converts relative URLs to absolute URLs.
5. Keeps only internal links.
6. Skips already visited pages.
7. Continues until no pages remain to crawl.
8. Saves all discovered URLs.

---

## Limitations

This crawler only discovers pages that are reachable through HTML links.

It does **not** crawl:

- JavaScript-generated pages
- Login-protected pages
- Forms
- API endpoints
- AJAX-loaded content

For JavaScript-heavy websites, Selenium or Playwright may be required.

---

## Future Improvements

- Export CSV
- Export XML Sitemap
- Multi-threaded crawling
- Progress bar
- Depth limit option
- Include/exclude URL patterns
- Robots.txt support
- Broken link detection
- Crawl delay
- Resume interrupted crawls

---

## Example Use Cases

- SEO audits
- Website migration
- URL inventory
- Internal link analysis
- Sitemap generation
- Website documentation
- Broken link checking

---

## License

MIT License

Feel free to modify and use this project for personal or commercial purposes.

---

## Author

Developed by **T. Kayalvizhi Balakrishnan**

GitHub: https://github.com/kayalarticles-python

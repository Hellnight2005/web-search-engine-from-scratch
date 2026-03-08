import requests                      # download webpages
from bs4 import BeautifulSoup        # parse HTML
from urllib.parse import urljoin     # convert relative URL → absolute URL
import time                          # delay between requests


def dfs_crawl(url, visited, max_pages, depth, max_depth):

    # stop if we reached page limit
    if len(visited) >= max_pages:
        return

    # stop if depth limit reached
    if depth > max_depth:
        return

    # skip already visited pages
    if url in visited:
        return

    print(f"\nDepth {depth} | Visiting:", url)

    try:
        # request webpage
        response = requests.get(url, timeout=5)

        # parse HTML
        soup = BeautifulSoup(response.text, "html.parser")

        # mark visited
        visited.add(url)

        # print page title
        if soup.title:
            print("Title:", soup.title.string)

        # find all links
        for link in soup.find_all("a", href=True):

            href = link["href"]

            # convert relative URL to absolute URL
            full_url = urljoin(url, href)

            # recursively visit next page (DFS)
            dfs_crawl(full_url, visited, max_pages, depth + 1, max_depth)

    except Exception:
        print("Error loading page")

    # polite crawling delay
    time.sleep(1)


# -------- START CRAWLING --------

start_page = "https://books.toscrape.com"

visited_pages = set()

max_pages = 5    # maximum pages to crawl
max_depth = 2       # maximum depth allowed

dfs_crawl(start_page, visited_pages, max_pages, 0, max_depth)

print("\nTotal pages crawled:", len(visited_pages))
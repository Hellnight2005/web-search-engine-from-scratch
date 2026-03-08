import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
from collections import deque
import time


def crawl(start_url, max_pages=10):

    visited = set()              # store visited pages
    queue = deque([start_url])   # BFS queue

    while queue and len(visited) < max_pages:

        url = queue.popleft()    # get next URL from queue

        if url in visited:
            continue

        print("\nVisiting:", url)

        try:
            response = requests.get(url, timeout=5)
            soup = BeautifulSoup(response.text, "html.parser")

            visited.add(url)

            # print title
            if soup.title:
                print("Title:", soup.title.string)

            # extract all links
            for link in soup.find_all("a", href=True):

                href = link["href"]

                # convert relative link to full URL
                full_url = urljoin(url, href)

                # only crawl http/https pages
                if full_url.startswith("http") and full_url not in visited:
                    queue.append(full_url)

        except Exception as e:
            print("Error loading page")

        time.sleep(1)  # polite crawling delay

    print("\nTotal pages crawled:", len(visited))


start_page = "https://books.toscrape.com"

crawl(start_page, 10)
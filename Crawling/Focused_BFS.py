import requests                     # used to download webpages
from bs4 import BeautifulSoup       # used to parse HTML content
from urllib.parse import urljoin    # converts relative URLs to full URLs
from collections import deque       # queue for BFS crawling
import time                         # used to add delay between requests


# -------- KEYWORDS WITH SCORES --------
# Each keyword has a weight representing importance

keywords = {
    "smartphone": 5,
    "mobile phone": 4,
    "android": 4,
    "iphone": 5,
    "samsung": 4,
    "battery": 2,
    "camera": 2,
    "display": 2,
    "processor": 3,
    "ram": 3,
    "storage": 2,
    "5g": 3,
    "charging": 2,
    "snapdragon": 4,
    "apple": 4
}

# -------- FUNCTION TO CALCULATE PAGE SCORE --------
# Instead of True/False, we calculate a score

def calculate_score(text):

    text = text.lower()   # convert text to lowercase
    score = 0             # initial score

    for word, weight in keywords.items():

        if word in text:
            score += weight   # add weight if keyword appears

    return score


# -------- FOCUSED CRAWLER FUNCTION --------

def focused_crawl(start_url, max_pages=20):

    visited = set()             # store visited pages
    queue = deque([start_url])  # BFS queue

    while queue and len(visited) < max_pages:

        url = queue.popleft()   # get next page from queue

        if url in visited:
            continue

        print("\nVisiting:", url)

        try:

            # download webpage
            response = requests.get(url, timeout=5)

            # parse HTML
            soup = BeautifulSoup(response.text, "html.parser")

            # extract full page text
            page_text = soup.get_text()

            # calculate keyword score
            score = calculate_score(page_text)

            # print page score
            print("Keyword Score:", score)

            # if score is high → relevant page
            if score > 0:

                # print("Relevant Dark Romance Page Found!")

                # print page title
                if soup.title:
                    print("Title:", soup.title.string)

            # mark page as visited
            visited.add(url)

            # extract links from page
            for link in soup.find_all("a", href=True):

                href = link["href"]

                # convert relative URL to full URL
                full_url = urljoin(url, href)

                # only crawl http/https links
                if full_url.startswith("http") and full_url not in visited:
                    queue.append(full_url)

        except Exception:
            print("Error loading page")

        # delay so we don't overload the server
        time.sleep(1)

    print("\nTotal pages crawled:", len(visited))


# -------- START CRAWLING --------

start_page = "https://scrapingtest.com/ecommerce/infinite-scroll"

focused_crawl(start_page, 25)
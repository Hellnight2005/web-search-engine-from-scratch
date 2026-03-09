import requests

def crawl_robots(site):
    url = site.rstrip("/") + "/robots.txt"
    res = requests.get(url)

    if res.status_code != 200:
        print("No robots.txt found")
        return

    lines = res.text.split("\n")

    disallow = []
    allow = []

    for line in lines:
        line = line.strip()

        if line.lower().startswith("disallow"):
            disallow.append(line.split(":")[1].strip())

        if line.lower().startswith("allow"):
            allow.append(line.split(":")[1].strip())

    print("Allowed Paths:", allow)
    print("Disallowed Paths:", disallow)

crawl_robots("https://hashnode.com/")
import bs4
import requests
from datetime import datetime

LOG_LEVEL = "info"
LEVEL_ORDER = ["debug", "info", "error"]

def logger(level, *args):
    if LEVEL_ORDER.index(level) >= LEVEL_ORDER.index(LOG_LEVEL):
        now = datetime.now().strftime("%H:%M:%S")
        print(f"[{now}] [{level.upper()}]", *args)

def get_urls():
    url = "https://www.musashino-u.ac.jp"
    response = requests.get(url)
    if response.status_code == 200:
        do = bs4.BeautifulSoup(response.text, "html.parser")
        # raw_links = []
        parsed_links = []
        for link in do.find_all("a"):
            # raw_links.append(link.get("href"))
            this = link.get("href")
            # print("This:", this)
            logger("debug", "This:", this)
            if this[0] == "#":
                # print("Skip:", this)
                logger("debug", "Skip:", this)
            elif this[0] == "/":
                if len(this) > 1:
                    parsed_url = (url + this).split("#")[0]
                    if parsed_url not in parsed_links:
                        parsed_links.append(parsed_url)
                        # print("Added parsed URL:", parsed_url)
                        logger("debug", "Added parsed URL:", parsed_url)
                    else:
                        # print("Skip parsed URL:", parsed_url)
                        logger("debug", "Skip parsed URL:", parsed_url)
                else:
                    # print("Skip:", this)
                    logger("debug", "Skip:", this)
            elif this[0:4] == "http":
                parsed_url = this.split("#")[0]
                if parsed_url not in parsed_links:
                    parsed_links.append(parsed_url)
                    # print("Added full URL:", parsed_url)
                    logger("debug", "Added full URL:", parsed_url)
                else:
                    # print("Skip full URL:", parsed_url)
                    logger("debug", "Skip full URL:", parsed_url)
            # print()
            logger("debug", "")

        logger("debug", "Finished parsing links.")
        for link in parsed_links:
            # print(link)
            logger("debug", link)
        logger("info", f"Total parsed links: {len(parsed_links)}")
        return parsed_links

    else:
        logger("error", "Website is down or URL is incorrect.")
        return None

def get_url_title(url):
    if not url or type(url) is not list:
        logger("error", "Invalid URL input.")
        return None

    result_dir = {}
    for index_, this_url in enumerate(url):
        response = requests.get(this_url)
        response.encoding = response.apparent_encoding
        if response.status_code == 200:
            do = bs4.BeautifulSoup(response.text, "html.parser")
            try:
                title = do.find("title").text
            except AttributeError:
                title = "*** No title ***"
            logger("info", f"[{index_+1}/{len(url)}] Title for {this_url}: {title}")
            result_dir[this_url] = title
        else:
            logger("error", f"[{index_+1}/{len(url)}] Failed to retrieve {this_url}")
            result_dir[this_url] = "*** Failed to retrieve {this_url}"
    logger("info", "Finished retrieving titles for all URLs.")
    return result_dir

if __name__ == '__main__':
    r = get_url_title(get_urls())
    print(r)

    # import json
    # with open("result.json", "w") as f:
    #     json.dump(r, f)

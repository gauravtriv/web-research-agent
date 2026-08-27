import httpx
from bs4 import BeautifulSoup
from urllib.parse import urljoin


from dataclasses import dataclass

@dataclass
class WebPage:
    url:str
    text:str
    links:list[dict]


def fetch_page_data(url: str) -> WebPage:

    headers = {
        "User-Agent": (
            "Mozilla/5.0 "
            "(Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/537.36 "
            "(KHTML, like Gecko) "
            "Chrome/120 Safari/537.36"
        )
    }

    # Create reusable HTTP client
    with httpx.Client(
        headers=headers,
        follow_redirects=True,
        timeout=10.0
    ) as client:

        # Download webpage HTML content
        response = client.get(url)

        # Raise HTTP failure clearly
        response.raise_for_status()

    # Parse downloaded HTML document
    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )


    links = []

## Extract web hyperlinks 

    for anchor in soup.find_all(
        "a",
        href = True
    ):
        href = anchor.get("href")
        label = anchor.get_text(
            " ",
            strip=True

        )

        if not href or not label:
            continue

        


        ## Convert relative URL absolute

        absolute_url = urljoin(
            url,
            href
        )

        

        links.append({
            "text":label,
            "url":absolute_url
        })

            # Remove irrelevant page elements
    for element in soup([
        "script",
        "style",
        "nav",
        "footer"
    ]):
        element.decompose()

    # Extract readable webpage text
    text = soup.get_text(
        separator="\n",
        strip=True
    )

    return WebPage(
            url = str(response.url),
            text= text,
            links=links
        )
    
def find_links(
            links:list[dict],
            keyword:str
    )->list[dict]:

    ## Normalize requested search keyword

    keyword = keyword.lower()

    matches = []

    for link in links:

        label = link["text"].lower()

        if keyword in label:
            matches.append(link)

    return matches

    


    
        

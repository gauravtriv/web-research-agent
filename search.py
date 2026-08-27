import httpx

from bs4 import BeautifulSoup
from urllib.parse import quote,urlparse,parse_qs


HEADERS = {
    "User-Agent": (

        "Mozilla/5.0 "
        "(Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 "
        "(KHTML, like Gecko) "
        "Chrome/120 Safari/537.36"

    )
}


def web_search(
        query:str,
        max_results:int=5
)-> list[dict]:
    
    ## Encode query for URL
    encoded_query = quote(query)

    url = (

        "https://html.duckduckgo.com/html/"
        f"?q={encoded_query}"

    )

    ## Create http client

    with httpx.Client(
        headers=HEADERS,
        timeout=10.0,
        follow_redirects=True
    )as client:
        
        ## send search request
        response = client.get(url)

        ## Check request succeeded
        response.raise_for_status()

    ## Parse search results

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )


    results = []




    ##Find search result blocks

    for result in soup.select(
        ".result"
    )[:max_results]:
        
        title = result.select_one(
            ".result__a"
        )

        snippet = result.select_one(
            ".result__snippet"
        )

        if not title:
            continue

        result_url = clean_search_url(
        title.get("href")
    )

        results.append({
            "title":title.get_text(
                " ",
                strip=True
            ),
            "url":result_url,
            "snippet":(
                snippet.get_text(
                    " ",
                    strip=True
                )
                if snippet
                else ""
            )
        })

    

    return results


def clean_search_url(url: str) -> str:

    # Add protocol to protocol-relative URL
    if url.startswith("//"):
        url = "https:" + url

    parsed = urlparse(url)

    # Extract original destination URL
    query_params = parse_qs(
        parsed.query
    )

    if "uddg" in query_params:
        return query_params["uddg"][0]

    return url
from browser_tools import read_webpage
from web_fetcher import fetch_page_data


def load_webpage(url: str) -> dict:

    # Store HTTP retrieval error
    http_error = None

    try:

        # Fetch webpage using HTTP
        page = fetch_page_data(url)

        # Check webpage text
        if page.text and len(page.text) > 200:

            return {
                "method": "http",
                "text": page.text,
                "error": None
            }

    except Exception as error:

        # Save HTTP failure reason
        http_error = str(error)

    try:

        # Use browser as fallback
        text = read_webpage(url)

        return {
            "method": "browser",
            "text": text,
            "error": None
        }

    except Exception as error:

        # Both retrieval methods failed
        return {
            "method": None,
            "text": None,
            "error": (
                f"HTTP failed: {http_error}; "
                f"Browser failed: {error}"
            )
        }
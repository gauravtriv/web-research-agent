def route_request(user_input:str)->dict:

    text = user_input.lower()

    ## Detect wikipedia search request

    if "wikipedia" in text:
        return {
            "action":"wikipedia_search"
        }
    
    if "http://" in text or "https://" in text:
        return {
            "action":"open_url"
        }
    
    return {
        "action":"fallback"
    }

from web_fetcher import fetch_page_data
from link_ranker import rank_links
from answerer import answer_question


def research_question(
        start_url:str,
        query:str,
        question:str
)->dict:
    
    first_page = fetch_page_data(start_url)

    ranked_links = rank_links(
        first_page.links,
        query
    )


    if not ranked_links:

        return answer_question(
            question,
            first_page.text
        )

    
    

    best_link = ranked_links[0]

    second_page = fetch_page_data(
        best_link["url"]
    )

    return answer_question(
        question,
        second_page.text
    )
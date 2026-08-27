from browser_planner import browser_planner
from browser_session import BrowserSession
from router import route_request
from answerer import answer_from_page
from browser_tools import search_wikipedia
from query_parser import parse_wikipedia_request



def run_browser_agent(user_input:str):

    request = parse_wikipedia_request(user_input)

    query = request["search_query"]

    question = request["question"]

    decision = route_request(user_input)

    action = decision["action"]

    if action == "wikipedia_search":


        page_text = search_wikipedia(query)

        return answer_from_page(question,page_text)
    
    if action == "fallback":

        return (
            "This browser workflow is not supported yet"
        )
    
    return "Unknown browser action"

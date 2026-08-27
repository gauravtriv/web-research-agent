from search import web_search
from web_loader import load_webpage
from answerer import answer_question

def run_web_agent(
        question:str
)->str:
    
    ##Search web for user question
    results = web_search(question)

    if not results:
        return "No search results found"
    
    ## trying search results sequentially

    for result in results:

        url = result["url"]

        print("Typing: ",url)

        try:

            ## retrieve selected webpage
            page = load_webpage(url)

            print("Method: ",
                  page["method"])


            if page["text"]:

                print("page loaded successfully")

                ## Answer using Webpage content

                return answer_question(
                    question,
                    page["text"]
                )
            
            ## show retrieval failure
            print(
                "Retrieval failed:",
                page["error"]
            )
            
        except Exception as error:

            ## continue if result fails
            print(
                "failed: ",
                url,
                error
            )

    return "could not retrieve useful information"
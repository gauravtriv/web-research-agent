import re
from urllib.parse import urlparse


def normalize(text:str)->list[str]:

    ## convert text into searchable words

    return re.findall(
        r"[a-z0-9]+",
        text.lower()
    )


def score_link(
        link:dict,
        query:str
)->int:
    
    ## Extract searchable link information

    link_text = normalize(link["text"])

    query_words = normalize(query)


    url_text = normalize(
        urlparse(link["url"]).path
    )


    score = 0


    for word in query_words:

        ## strong match in link text

        if word in link_text:
            score +=5

        ## weaker match in url

        if word in url_text:
            score +=2

    return score

def rank_links(
        links:list[dict],
        query:str
)->list[dict]:
    
    ## Score every available link


    scored_links = []

    for link in links:

        score = score_link(link,query)

        if score >0:
            scored_links.append({
                **link,
                'score':score
            })

    ## sort links by relevance

    scored_links.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return scored_links
    



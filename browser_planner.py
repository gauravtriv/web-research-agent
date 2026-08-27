import json
from config import client,MODEL


def browser_planner(goal:str,page_state:dict)->dict:

    prompt = f"""
 You control a web browser.

 Your job is to decide exactly one next browser action
 that helps complete the user goal.

 User goal:
 {goal}

Current browser state:

URL: 
{page_state["url"]}

title:
{page_state["title"]}

visible page text:
{page_state["text"]}

Available actions:

1.open 
2.fill 
3.click
4.press
5.read
6.finish

Return valid json only.



To open a webpage:

{{
    "action": "open",
    "target": "https://example.com",
    "value": null,
    "answer": null
}}


To fill an input:

{{
    "action": "fill",
    "target": "CSS selector",
    "value": "text to enter",
    "answer": null
}}


To click:

{{
    "action": "click",
    "target": "CSS selector",
    "value": null,
    "answer": null
}}


To press a key:

{{
    "action": "press",
    "target": "CSS selector",
    "value": "Enter",
    "answer": null
}}


If enough information is available:

{{
    "action": "finish",
    "target": null,
    "value": null,
    "answer": "final answer"
}}


Rules:

- Return exactly one action.
- Never return multiple actions.
- Do not invent information.
- Only use elements that likely exist.
- Prefer unique IDs when visible.
- Finish when the goal is satisfied.


"""
    
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                'role':'user',
                'content':prompt
            }
        ],
        temperature=0,
        response_format={'type':'json_object'
                         }
    )

    raw_result = response.choices[0].message.content

    return json.loads(raw_result)
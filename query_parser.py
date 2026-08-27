import json

from config import client, MODEL


def parse_wikipedia_request(user_input: str) -> dict:

    prompt = f"""
Extract two things from this request:

1. search_query:
   The topic that should be searched on Wikipedia.

2. question:
   What the user wants to know about that topic.

Return JSON only.

Example:

User:
Search Wikipedia for lithium ion battery and tell me who invented it

Output:
{{
    "search_query": "lithium ion battery",
    "question": "Who invented it?"
}}

User request:
{user_input}
"""

    # Parse request into components
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0,
        response_format={
            "type": "json_object"
        }
    )

    # Convert JSON response dictionary
    result = response.choices[0].message.content

    return json.loads(result)
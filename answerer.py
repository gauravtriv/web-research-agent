from config import client,MODEL

def answer_question(
        question:str,
        page_text:str
)->str:
    
    page_text = page_text[:15000]

    prompt = f"""
Answer the users request using only the webpage information below.

user request:
{question}

webpage_content:
{page_text}

- Answer directly
- Do not invent information
- Use only webpage content
- If information unavailable. say so

"""
    
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ],temperature=0
    )

    return response.choices[0].message.content.strip()
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

API_KEY = os.getenv('API_KEY')
MODEL = os.getenv('MODEL')

if not API_KEY:
    raise ValueError(
        "OPENAI_API_KEY is missing. "
        "Create a .env file using .env.example."
    )


client = OpenAI(
    base_url= os.getenv('BASE_URL'),
    api_key=os.getenv('API_KEY')
)
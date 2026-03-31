import os
from groq import Groq
from config import LLM_MODEL
from dotenv import load_dotenv

# load .env file
load_dotenv()


client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_answer(prompt):

    completion = client.chat.completions.create(
        model=LLM_MODEL,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return completion.choices[0].message.content
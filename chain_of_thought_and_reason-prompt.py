import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ"))

user_input = input("Enter data: ")

resp = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "system",
            "content": """
            Work through the user query step by step and decide the anser.do this chain of thought 5 times and select the answer which got maximum times.
            examples are:
            question:18+5*2,
            processing:
            step-1:5*2=10,
            step-2:10+18=28
            now repeat the chain of thought for 5 times
            answer:
            now give answer which came maximum times in the 5 trails
            """,
        },
        {"role": "user", "content": user_input},
    ],
    temperature=0.3,
)

print("Category:", resp.choices[0].message.content.strip())

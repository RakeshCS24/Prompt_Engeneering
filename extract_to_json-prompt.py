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
            The user will give some data.in it every user data has name,age,marks.if any data is not givel state it not given.arrange all this in the json format.
            """,
        },
        {"role": "user", "content": user_input},
    ],
    temperature=0.3,
)

print("Category:", resp.choices[0].message.content.strip())

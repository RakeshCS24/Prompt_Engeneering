import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ"))

user_input = input("Enter text to classify: ")

resp = client.chat.completions.create(
    model="openai/gpt-oss-120b",
    messages=[
        {
            "role": "system",
            "content": """
            Hey i am giving you examples for reference:
            review:"The delivary is fast and clean", category:"positive",
            review:"The food is cold and bad",category:"negative"'
            review:"The food is good but the delivary is bad",category="Neutral",
            Classify the user's text into one of these categories: Positive, Negative, or Neutral. Reply with only the category name.
            """,
        },
        {"role": "user", "content": user_input},
    ],
    max_tokens=100,
    temperature=0.3,
)

print("Category:", resp.choices[0].message.content.strip())

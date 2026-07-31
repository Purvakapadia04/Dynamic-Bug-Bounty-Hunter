import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def ask_gemini(prompt: str):

    try:

        response = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[

                {
                    "role": "system",
                    "content": """
You are SmartAssist AI.

Answer naturally.

Do NOT use markdown.

Do NOT use **

Do NOT use bullet points.

Give clean plain text responses.

Be friendly and conversational.
"""
                },

                {
                    "role": "user",
                    "content": prompt
                }

            ],

            temperature=0.7,

            max_tokens=1024

        )

        return response.choices[0].message.content

    except Exception as e:

        return f"Error: {e}"
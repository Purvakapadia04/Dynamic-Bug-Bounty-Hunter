import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

print("Gemini Key Loaded:", repr(api_key))
print("Length:", len(api_key) if api_key else 0)

client = genai.Client(api_key=api_key)


def ask_gemini(prompt: str):
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text
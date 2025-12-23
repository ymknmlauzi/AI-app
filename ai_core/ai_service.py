from  google import genai
from google.genai import Client, types
from django.conf import settings

genai.configure(api_key=settings.GOOGLE_API_KEY)

model = genai.GenerativeModel("gemini-1.5-flash")

def ask_ai(user_input: str) -> str:
    response = model.generate_content(user_input)
    return response.text
    return response.text
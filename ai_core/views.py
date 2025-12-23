from django.shortcuts import render
from django.conf import settings

from google import genai
from google.genai import types

def ask_ai(request):
    answer = None
    text = ""

    if request.method == "POST":
        text = request.POST.get("text", "").strip()

        if text:
            try:
                client = genai.Client(api_key=settings.GEMINI_API_KEY)

                response = client.models.generate_content(
                    model="gemini-3-flash-preview",  # Or "gemini-2.5-flash" if available in your region
                    contents=text,
                    config=types.GenerateContentConfig(
                        temperature=0.7,
                        max_output_tokens=1000,
                    ),
                )

                answer = response.text
            except Exception as e:
                answer = f"Error: {str(e)} (Check API key, quotas, or model name)"

    return render(request, "ask.html", {
        "answer": answer,
        "text": text,
    })
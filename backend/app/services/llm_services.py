from google import genai

from app.utils.config import settings

client = genai.Client(api_key=settings.GEMINI_API_KEY)


def ask_llm(prompt: str) -> str:
    """
    Send a prompt to Gemini and return the generated text.
    """

    response = client.models.generate_content(
        model=settings.GEMINI_MODEL,
        contents=prompt,
    )

    return response.text
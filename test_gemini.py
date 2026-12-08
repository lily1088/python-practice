from google import genai
from pydantic import BaseModel

# Automatically reads GEMINI_API_KEY from your environment
client = genai.Client()

# Example using Pydantic for structured output
class Movie(BaseModel):
    title: str
    year: int

response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Recommend one classic sci-fi movie.",
    config={
        "response_mime_type": "application/json",
        "response_schema": Movie,
    },
)

print(response.text)
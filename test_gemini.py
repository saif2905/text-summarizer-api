from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
Secret_API_key=os.getenv("GEMINI_API_KEY")

client=genai.Client(api_key=Secret_API_key)

response=client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Summarize this in one sentence:" \
    " Python is a programming language created by Guido van Rossum and first released in 1991. " \
    "It is known for its readable syntax and is widely used in web development, data science, and automation."
)
print(response.text)
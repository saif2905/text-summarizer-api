# Text Summarizer API

A FastAPI service that summarizes text using Google's Gemini model.

## Features
- POST `/summarize` endpoint that takes a text and returns a summary
- Optional `style` field, restricted to three options with an Enum: `short summary`, `bullet points`, `long summary`
- Error handling for the AI service:
  - `429` when the API is rate limited
  - `502` when the AI service fails or returns an empty reply
- API key is loaded from a `.env` file, not stored in the code

## Tech Stack
Python, FastAPI, Pydantic, Google Gemini API (`google-genai`), python-dotenv

## Setup
1. Install the dependencies:
   ```
   pip install -r requirements.txt
   ```
2. Create a `.env` file in the project folder with your own Gemini key:
   ```
   GEMINI_API_KEY=your_key_here
   ```
3. Start the server:
   ```
   uvicorn main:app --reload
   ```
4. Open `http://127.0.0.1:8000/docs` to try the API in Swagger.

## Example Request
POST `/summarize`
```
{
  "message": "Paste the text you want summarized here.",
  "style": "bullet points"
}
```

## Example Response
```
{
  "Summary": "..."
}
```
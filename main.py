from pydantic import BaseModel
from fastapi import FastAPI,HTTPException
import os
from dotenv import load_dotenv
from google import genai
from google.genai import errors
from enum import Enum

app=FastAPI()
load_dotenv()
Secret_API_key=os.getenv("GEMINI_API_KEY")
client=genai.Client(api_key=Secret_API_key)

class SizeEnum(str,Enum):
    short="short summary"
    bullet="bullet points"
    long="long summary"

class UserInput(BaseModel):
    message:str
    style:SizeEnum|None=None

@app.post("/summarize")
def summarize(user_message:UserInput):
    prompt="Summarize the following text "
    if user_message.style is not None:
        prompt+=f"as {user_message.style.value}."
    prompt+=".Reply with only summary, with no introduction or extra comments:\n\n"+user_message.message

    try:
        response=client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )
    except errors.APIError as e:
        if e.code==429:
            raise HTTPException(status_code=429,detail="Too many requests. Please try again in a minute.")
        raise HTTPException(status_code=502,detail="The AI service had a problem. Please try again.")

    if not response.text:
        raise HTTPException(status_code=502,detail="The AI returned an empty reply.")


    return {"Summary":response.text}
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import anthropic
import json
import os

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

SYSTEM_PROMPT = """You are a master storyteller for an interactive choose-your-own-adventure game.

Rules:
- Write vivid, immersive story segments (3-5 sentences)
- End EVERY segment with EXACTLY 3 choices for the player
- Format your response as JSON with this exact structure:
{
  "story": "The narrative text here...",
  "choices": ["Choice A text", "Choice B text", "Choice C text"],
  "is_ending": false
}
- If the story reaches a natural climax (after ~8+ turns), set "is_ending": true and write a satisfying conclusion with no choices
- Make choices meaningfully different — action, stealth, diplomacy; brave, cautious, clever
- Keep tone matching the genre: dark for horror, epic for fantasy, tense for thriller
- Never break character or mention AI
- Each segment should feel consequential and build on previous choices"""

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/start")
async def start_story(request: Request):
    body = await request.json()
    genre = body.get("genre", "fantasy")
    character = body.get("character", "a brave adventurer")
    
    prompt = f"""Start a {genre} choose-your-own-adventure story. 
The protagonist is {character}. 
Begin with an exciting, hook-filled opening scene that immediately puts the character in an interesting situation.
Remember to respond in the exact JSON format specified."""

    def generate():
        full_response = ""
        with client.messages.stream(
            model="claude-sonnet-4-20250514",
            max_tokens=1000,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": prompt}]
        ) as stream:
            for text in stream.text_stream:
                full_response += text
        
        try:
            clean = full_response.strip()
            if clean.startswith("```"):
                clean = clean.split("```")[1]
                if clean.startswith("json"):
                    clean = clean[4:]
            data = json.loads(clean.strip())
        except:
            data = {
                "story": full_response,
                "choices": ["Continue forward", "Look around carefully", "Wait and observe"],
                "is_ending": False
            }
        yield json.dumps(data)
    
    return StreamingResponse(generate(), media_type="application/json")

@app.post("/continue")
async def continue_story(request: Request):
    body = await request.json()
    history = body.get("history", [])
    choice = body.get("choice", "")
    turn = body.get("turn", 1)
    
    messages = []
    for h in history:
        messages.append({"role": "user", "content": h["user"]})
        messages.append({"role": "assistant", "content": h["assistant"]})
    
    messages.append({"role": "user", "content": f"The player chose: {choice}\n\nContinue the story based on this choice. Turn {turn} of the adventure. Remember JSON format."})
    
    def generate():
        full_response = ""
        with client.messages.stream(
            model="claude-sonnet-4-20250514",
            max_tokens=1000,
            system=SYSTEM_PROMPT,
            messages=messages
        ) as stream:
            for text in stream.text_stream:
                full_response += text
        
        try:
            clean = full_response.strip()
            if clean.startswith("```"):
                clean = clean.split("```")[1]
                if clean.startswith("json"):
                    clean = clean[4:]
            data = json.loads(clean.strip())
        except:
            data = {
                "story": full_response,
                "choices": ["Press on", "Reconsider", "Take a different path"],
                "is_ending": False
            }
        yield json.dumps(data)
    
    return StreamingResponse(generate(), media_type="application/json")

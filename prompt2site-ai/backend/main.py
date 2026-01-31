from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI
import os
import json
import re

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class PromptRequest(BaseModel):
    prompt: str

system_prompt = """
You are a professional web designer.

Always generate a COMPLETE modern website with:

- Proper HTML5 structure
- Internal CSS inside <style> tag
- Responsive design
- Navigation bar
- Hero section
- Sections spacing
- Good fonts & colors
- Buttons with hover effects

Return ONLY clean HTML code.
Do NOT include explanations.
"""

@app.post("/generate-website")
def generate_site(req: PromptRequest):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": req.prompt}
        ],
        temperature=0.7
    )

    raw_output = response.choices[0].message.content

    # Remove markdown code blocks if present
    raw_output = re.sub(r"```html", "", raw_output)
    raw_output = re.sub(r"```", "", raw_output)

    # Try parsing JSON
    try:
        parsed = json.loads(raw_output)
        html_code = parsed.get("html", raw_output)
    except:
        html_code = raw_output

    # Final cleanup
    html_code = html_code.strip()

    return {"html": html_code}

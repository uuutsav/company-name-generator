from fastapi import FastAPI, HTTPException, Header, Request
from pydantic import BaseModel
import random

app = FastAPI()

# 1. Define the Input Format (This matches Poniak's Input Schema)
class UserInput(BaseModel):
    industry: str
    keywords: str

# 2. Define the Secret Key (Alice makes this up)
MY_SECRET_KEY = "alice-secret-123"

@app.post("/generate-name")
async def generate_company_name(payload: UserInput, authorization: str = Header(None)):
    
    # 3. Security Check: Block anyone who isn't Poniak
    if authorization != f"Bearer {MY_SECRET_KEY}":
        raise HTTPException(status_code=401, detail="Unauthorized")

    # 4. The "AI" Logic (Simulated)
    prefixes = ["Tech", "Nova", "Cyber", "Blue", "Future"]
    suffixes = ["Labs", "Systems", "AI", "Dynamics", "Solutions"]
    
    generated_name = f"{random.choice(prefixes)} {payload.keywords.capitalize()} {random.choice(suffixes)}"
    
    return {
        "result": generated_name,
        "message": f"Generated a name for the {payload.industry} industry."
    }
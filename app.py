"""Simple FastAPI app for Hospital Info Chatbot."""
from fastapi import FastAPI, Query
from pydantic import BaseModel
from typing import List, Optional

# Env + Supabase
import os
from dotenv import load_dotenv
from supabase import create_client, Client

# ---------------------- App & Supabase setup ----------------------
app = FastAPI()

load_dotenv()  # reads SUPABASE_URL & SUPABASE_KEY from .env
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
if not SUPABASE_URL or not SUPABASE_KEY:
    raise RuntimeError("Missing SUPABASE_URL or SUPABASE_KEY in .env")

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# ---------------------- Basic health routes ----------------------
@app.get("/")
def read_root():
    """Return a Hello World message for testing."""
    return {"message": "Hello, World! from Hospital Info Chatbot"}

@app.get("/ping-supabase")
def ping_supabase():
    """Try to read 1 row from 'pages' to confirm the connection works."""
    try:
        resp = supabase.table("pages").select("id,title").limit(1).execute()
        rows = resp.data or []
        return {"ok": True, "count": len(rows), "sample": rows}
    except Exception as e:
        return {"ok": False, "error": str(e)}

# ---------------------- /ask stub (for now) ----------------------
class AskResponse(BaseModel):
    answer: str
    link: Optional[str] = None
    sources: List[str] = []
    safety: bool = False
    fallback_phone: Optional[str] = None

@app.get("/ask", response_model=AskResponse)
def ask(question: str = Query(..., min_length=2), lang: str = "en"):
    """
    Stub: just echoes the question back.
    Next step we'll add safety checks + Supabase search.
    """
    return AskResponse(
        answer=f"You asked: {question}",
        link=None,
        sources=[],
        safety=False,
        fallback_phone=None,
    )

from fastapi import FastAPI
from pydantic import BaseModel
from playwright.sync_api import sync_playwright
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI()
# SESSION_FILE = "auth_session.json"

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For testing, allow all origins. Later, restrict to your extension
    allow_credentials=True,
    allow_methods=["*"],  # Allow POST, OPTIONS, etc.
    allow_headers=["*"],  # Allow all headers
)

class ScrapeRequest(BaseModel):
    url: str

def get_playwright_context():
    """Open a browser for manual login if no session exists, else reuse session."""
    p = sync_playwright().start()
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://v2.dashboard.dev.dextr.ai/login")  # Replace with target site
    print("Please log in manually in the opened browser tab...")
    input("Press Enter...")
    # context.storage_state(path=SESSION_FILE)
    return context, browser, p

@app.post("/scrape")
def scrape(req: ScrapeRequest):
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=False)
            context = browser.new_context()
            page = context.new_page()
            page.goto("https://v2.dashboard.dev.dextr.ai/login")
            page.wait_for_timeout(10000)
            headings = page.eval_on_selector_all("h1", "els => els.map(e => e.innerText)")
            links = page.eval_on_selector_all("a", "els => els.map(e => e.href)")
            page.wait_for_timeout(100000)
            browser.close()
            return {"url": req.url, "headings": headings, "links": links}
    except Exception as e:
        return {"error": str(e)}

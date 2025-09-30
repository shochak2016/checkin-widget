import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

DB_BACKEND = os.getenv("sqlite")

CREDENTIALS_FILE = BASE_DIR / "credentials.json"
TOKEN_FILE = BASE_DIR / "token.json"

# Playwright / screenshots
SCREENSHOT_DIR = BASE_DIR / "screenshots"

# App HTTP server
API_HOST = os.getenv("CHECKIN_API_HOST", "127.0.0.1")
API_PORT = int(os.getenv("CHECKIN_API_PORT", "5000"))

# Gmail search query (tweak as you like)
DEFAULT_GMAIL_QUERY = '(subject:check-in OR subject:checkin OR subject:"manage booking" OR subject:"boarding pass" OR "check in" OR "check-in" OR has:attachment) newer_than:30d'
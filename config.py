import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Base directories
BASE_DIR = Path(__file__).resolve().parent
DATABASE_DIR = BASE_DIR / "database"
ASSETS_DIR = BASE_DIR / "assets"

# Ensure directories exist
DATABASE_DIR.mkdir(exist_ok=True)
ASSETS_DIR.mkdir(exist_ok=True)

# Configuration keys
API_KEY = os.getenv("API_KEY")
USER_DB_PATH = DATABASE_DIR / "users.json"

# App settings
APP_TITLE = "SmartCampusAI"
APP_ICON = "🎓"

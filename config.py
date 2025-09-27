import os
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_URL = "https://openrouter.ai/api/v1/chat/completions"
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

BOOSTER_PATH = r"C:\Booster"
OUTPUT_DIR = os.path.join(os.getcwd(), "output/generated_code")
LOG_DIR = os.path.join(os.getcwd(), "output/logs")

MAX_OUTPUT_CHARACTERS = 3000
COMMAND_TIMEOUT_SECONDS = 30
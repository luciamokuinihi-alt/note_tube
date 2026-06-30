# config.py
import os
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

# Get the OpenAI API key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Check if it was loaded correctly
if not OPENAI_API_KEY:
    raise ValueError("❌ ERROR: OPENAI_API_KEY not found in .env file!")

print("✅ OpenAI API key loaded successfully!")
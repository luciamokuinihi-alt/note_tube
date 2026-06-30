from config import OPENAI_API_KEY

if OPENAI_API_KEY:
    print(f"✅ API Key loaded: {OPENAI_API_KEY[:20]}...")
else:
    print("❌ API Key not found!")
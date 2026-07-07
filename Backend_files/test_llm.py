# test_llm.py
import asyncio
from services.llm_service import generate_notes_stream

async def main():
    transcript = "Hello everyone, today we're learning about Python functions. A function is a reusable block of code defined with the def keyword."
    async for chunk in generate_notes_stream(transcript):
        print(chunk, end="", flush=True)
    print()

asyncio.run(main())

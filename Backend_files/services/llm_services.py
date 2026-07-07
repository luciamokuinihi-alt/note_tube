# services/llm_service.py
import logging
import openai
from config import OPENAI_API_KEY, OPENAI_MODEL
from typing import AsyncGenerator

logger = logging.getLogger(__name__)

client = openai.OpenAI(api_key=OPENAI_API_KEY)

SYSTEM_PROMPT = """You are an expert tutor and note-taker.
Convert video transcripts into clear, well-structured study notes.

Use:
- Headings (#, ##)
- Bullet points for key concepts
- Tables where comparisons help
- **Bold** for important terms
- A short summary at the end

Be concise, organized, and easy to study from."""


async def generate_notes_stream(transcript: str) -> AsyncGenerator[str, None]:
    """
    Streams study notes chunk-by-chunk from OpenAI as they're generated.
    This is what makes notes appear in real time on the frontend.
    """
    user_prompt = f"""Convert this transcript into detailed, well-organized study notes:

---
{transcript}
---
"""
    try:
        logger.info("Calling OpenAI (streaming)...")
        stream = client.chat.completions.create(
            model=OPENAI_MODEL,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            stream=True,
            temperature=0.7,
            max_tokens=2000,
        )

        for chunk in stream:
            delta = chunk.choices[0].delta.content
            if delta:
                yield delta

        logger.info("OpenAI streaming completed.")

    except openai.AuthenticationError:
        logger.error("OpenAI authentication failed - check OPENAI_API_KEY")
        raise ValueError("Invalid OpenAI API key")
    except openai.RateLimitError:
        logger.error("OpenAI rate limit hit")
        raise ValueError("OpenAI rate limit exceeded. Try again in a moment.")
    except Exception as e:
        logger.error(f"OpenAI streaming failed: {e}")
        raise ValueError(f"Failed to generate notes: {str(e)}")
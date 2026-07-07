# services/youtube_service.py
import re
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound


def extract_video_id(youtube_url: str) -> str:
    """
    Pulls the 11-character video ID out of any common YouTube URL shape:
    - https://www.youtube.com/watch?v=dQw4w9WgXcQ
    - https://youtu.be/dQw4w9WgXcQ
    - https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=10s
    - https://www.youtube.com/shorts/dQw4w9WgXcQ
    """
    match = re.search(
        r'(?:youtube\.com\/(?:watch\?v=|shorts\/)|youtu\.be\/)([a-zA-Z0-9_-]{11})',
        youtube_url
    )
    if match:
        return match.group(1)
    raise ValueError(f"Invalid YouTube URL: {youtube_url}")


def extract_transcript(youtube_url: str) -> str:
    """
    Fetches the transcript and returns it as one plain-text string.
    Uses the current (v1.x) instance-based API: YouTubeTranscriptApi().fetch(...)
    """
    video_id = extract_video_id(youtube_url)

    try:
        ytt_api = YouTubeTranscriptApi()
        fetched = ytt_api.fetch(video_id, languages=["en"])
        transcript_text = " ".join(snippet.text for snippet in fetched)
        return transcript_text

    except TranscriptsDisabled:
        raise ValueError("This video has transcripts disabled by the uploader.")
    except NoTranscriptFound:
        raise ValueError("No English transcript is available for this video.")
    except Exception as e:
        raise ValueError(f"Failed to extract transcript: {str(e)}")
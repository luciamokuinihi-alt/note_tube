# schemas.py
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

# ============================================
# USER SCHEMAS
# ============================================


class UserCreate(BaseModel):
    """Request: Create a new user"""
    email: str


class UserResponse(BaseModel):
    """Response: User data (returned from API)"""
    id: int
    email: str
    created_at: datetime

    class Config:
        from_attributes = True  # Allow conversion from SQLAlchemy models


# ============================================
# VIDEO SCHEMAS
# ============================================

class VideoCreateRequest(BaseModel):
    """Request: User pastes YouTube URL"""
    youtube_url: str


class VideoResponse(BaseModel):
    """Response: Video data (DON'T include full transcript here)"""
    id: int
    youtube_url: str
    youtube_video_id: str
    created_at: datetime

    class Config:
        from_attributes = True


class VideoDetailResponse(BaseModel):
    """Response: Full video data WITH transcript (for detail page)"""
    id: int
    youtube_url: str
    youtube_video_id: str
    transcript_text: str  # Include full transcript only here
    created_at: datetime

    class Config:
        from_attributes = True


# ============================================
# NOTE SCHEMAS
# ============================================

class NoteCreateRequest(BaseModel):
    """Request: Save generated notes"""
    content: str
    video_id: int


class NoteResponse(BaseModel):
    """Response: Note data"""
    id: int
    content: str
    created_at: datetime
    video_id: int

    class Config:
        from_attributes = True


class NoteDetailResponse(BaseModel):
    """Response: Full note with video info"""
    id: int
    content: str
    created_at: datetime
    video: VideoResponse  # Include related video data

    class Config:
        from_attributes = True


# ============================================
# COMBINED RESPONSES
# ============================================

class GenerateNotesRequest(BaseModel):
    """Request: User submits YouTube URL to generate notes"""
    youtube_url: str


class GenerateNotesResponse(BaseModel):
    """Response: Streaming completion message"""
    note_id: int
    video_id: int
    completed: bool
    timestamp: datetime


# For streaming responses (you'll use this in routes.py)
class NoteStreamChunk(BaseModel):
    """Response: Single chunk of streaming notes"""
    text: str
    completed: bool = False
    

# routes.py
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Video, Note
from schemas import GenerateNotesRequest
from datetime import datetime


router = APIRouter()


# Dependency: Get database session
def get_db():
    """Provide database session to routes"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ============================================
# GET: List all notes
# ============================================

@router.get("/notes")
def list_notes(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    """List all notes with pagination"""
    
    notes = db.query(Note).offset(skip).limit(limit).all()
    
    return {
        "count": len(notes),
        "notes": [
            {
                "id": note.id,
                "created_at": note.created_at,
                "video_id": note.video_id,
                "preview": note.content[:100] + "..." if len(note.content) > 100 else note.content
            }
            for note in notes
        ]
    }


# ============================================
# GET: Retrieve a specific note
# ============================================

@router.get("/notes/{note_id}")
def get_note(note_id: int, db: Session = Depends(get_db)):
    """Get a specific note by ID"""
    
    note = db.query(Note).filter(Note.id == note_id).first()
    
    if not note:
        raise HTTPException(status_code=404, detail=f"Note {note_id} not found")
    
    return {
        "id": note.id,
        "content": note.content,
        "created_at": note.created_at,
        "video_id": note.video_id
    }


# ============================================
# GET: List all videos
# ============================================

@router.get("/videos")
def list_videos(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    """List all videos with pagination"""
    
    videos = db.query(Video).offset(skip).limit(limit).all()
    
    return {
        "count": len(videos),
        "videos": [
            {
                "id": video.id,
                "youtube_url": video.youtube_url,
                "youtube_video_id": video.youtube_video_id,
                "created_at": video.created_at
            }
            for video in videos
        ]
    }


# ============================================
# GET: Get video details with transcript
# ============================================

@router.get("/videos/{video_id}")
def get_video(video_id: int, db: Session = Depends(get_db)):
    """Get video details including transcript"""
    
    video = db.query(Video).filter(Video.id == video_id).first()
    
    if not video:
        raise HTTPException(status_code=404, detail=f"Video {video_id} not found")
    
    return {
        "id": video.id,
        "youtube_url": video.youtube_url,
        "youtube_video_id": video.youtube_video_id,
        "transcript_text": video.transcript_text,
        "created_at": video.created_at
    }


# ============================================
# POST: Create a test note manually
# ============================================

@router.post("/test/create-note")
def create_test_note(db: Session = Depends(get_db)):
    """Test endpoint: Create a sample note"""
    
    # Create a test video
    video = Video(
        youtube_url="https://www.youtube.com/watch?v=test",
        youtube_video_id="test123",
        transcript_text="This is a test transcript",
        created_at=datetime.utcnow()
    )
    db.add(video)
    db.commit()
    db.refresh(video)
    
    # Create a test note
    note = Note(
        content="# Test Notes\n\nThis is a test note created via API",
        video_id=video.id,
        created_at=datetime.utcnow()
    )
    db.add(note)
    db.commit()
    db.refresh(note)
    
    return {
        "success": True,
        "video_id": video.id,
        "note_id": note.id,
        "message": "Test note created successfully"
    }

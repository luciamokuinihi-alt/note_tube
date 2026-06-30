# models.py
from database import Base
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime

# ============================================
# USER MODEL
# ============================================
# Stores user information
# (You'll add auth later, but create this now for structure)


class User(Base):
    __tablename__ = "users"

    # Columns (fields in the database table)
    id = Column(Integer, primary_key=True, index=True)
    # Each user has unique email
    email = Column(String, unique=True, index=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships (connections to other tables)
    # One user has many videos
    videos = relationship("Video", back_populates="user")

    def __repr__(self):
        return f"<User(id={self.id}, email={self.email})>"


# ============================================
# VIDEO MODEL
# ============================================
# Stores YouTube video information and transcript

class Video(Base):
    __tablename__ = "videos"

    # Columns
    id = Column(Integer, primary_key=True, index=True)
    youtube_url = Column(String, index=True)  # The YouTube URL user pasted
    youtube_video_id = Column(
        String, unique=True, index=True)  # Extracted video ID
    transcript_text = Column(Text)  # Full transcript from YouTube
    created_at = Column(DateTime, default=datetime.utcnow)

    # Foreign key (connect to User table)
    user_id = Column(Integer, ForeignKey("users.id"))

    # Relationships
    user = relationship("User", back_populates="videos")
    # One video has many notes
    notes = relationship("Note", back_populates="video")

    def __repr__(self):
        return f"<Video(id={self.id}, youtube_id={self.youtube_video_id})>"


# ============================================
# NOTE MODEL
# ============================================
# Stores generated study notes for a video

class Note(Base):
    __tablename__ = "notes"

    # Columns
    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text)  # The actual study notes (markdown or text)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Foreign key (connect to Video table)
    video_id = Column(Integer, ForeignKey("videos.id"))

    # Relationships
    video = relationship("Video", back_populates="notes")

    def __repr__(self):
        return f"<Note(id={self.id}, video_id={self.video_id})>"

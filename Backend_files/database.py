# database.py
# importing the tool that creates database connection
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
# sessionmaker:factory to create database sessions
# declarative base:parent class for database models

# Create a SQLite database file called 'notetube.db'
# sqlite:/// means: create a file in the current directory
# ./notetube.dbis the file name and location
DATABASE_URL = "sqlite:///./notetube.db"

# Create the database engine
# echo=True means: print all SQL commands to console (helpful for learning)
engine = create_engine(
    DATABASE_URL,
    # SQLite needs this safety setting
    connect_args={"check_same_thread": False},
    echo=True  # Remove this later if it's too verbose
)

# SessionLocal is how your routes will connect to the database
# Gives a way to connect to the database
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base is the parent class for all your database models
# You'll inherit from this in models.py
Base = declarative_base()

# This function will be used in main.py to create all tables


def init_db():
    """Create all database tables when the app starts"""
    Base.metadata.create_all(bind=engine)

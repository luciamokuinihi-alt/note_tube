# NoteTube

Convert YouTube videos into structured study notes using AI in real-time.

Paste a YouTube URL → Extract transcript → Generate organized study notes with headings, bullet points, and key concepts → Stream notes live to frontend.

---

## 🎯 Project Status

**Backend: MVP Complete ✅**
- FastAPI server with async streaming
- YouTube transcript extraction
- OpenAI note generation with real-time streaming
- SQLite database with user management
- Simple bearer token authentication
- Full error handling and logging

**Frontend: In Progress 🔨**
- React UI to display streaming notes
- User registration/login
- Note history and retrieval

**Deployment: Not Started ⬜**
- Railway deployment setup
- Production environment configuration

---

## 🚀 Quick Start

### Prerequisites

- Python 3.9+
- pip (Python package manager)
- OpenAI API key (from https://platform.openai.com/api-keys)
- Git

### Backend Setup (5 minutes)

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/notetube.git
cd notetube/backend

# 2. Create virtual environment
python -m venv venv

# 3. Activate it
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Create .env file
# Copy .env.example to .env and add your OpenAI API key
cp .env.example .env
# Edit .env and add: OPENAI_API_KEY=sk-proj-your-key-here

# 6. Start the server
python main.py
```

**Expected output:**
```
🚀 Creating database tables...
✅ Database initialized!
INFO:     Uvicorn running on http://127.0.0.1:8000
```

### Test the API

Open browser:
```
http://127.0.0.1:8000/docs
```

This opens **Swagger UI** with interactive API documentation and a "Try it out" button for each endpoint.

---

## 📋 Architecture

```
┌──────────────────────────────────────┐
│         React Frontend (TBD)         │
│  - User registration / login         │
│  - Paste YouTube URL form            │
│  - Real-time note streaming display  │
└──────────────┬──────────────────────┘
               │ HTTP + Server-Sent Events
┌──────────────▼──────────────────────┐
│       FastAPI Backend                │
│                                      │
│  Routes: /notes/generate             │
│          /notes/{id}                 │
│          /notes (paginated)          │
│          /auth/register              │
│                                      │
│  Services:                           │
│  - youtube_service.py (transcripts)  │
│  - llm_service.py (OpenAI streaming) │
└──────────────┬──────────────────────┘
               │ SQL
┌──────────────▼──────────────────────┐
│    SQLite Database (notetube.db)     │
│                                      │
│  Tables:                             │
│  - users (id, email, api_token)      │
│  - videos (id, url, transcript)      │
│  - notes (id, content, video_id)     │
└──────────────────────────────────────┘
```

---

## 📁 Project Structure

```
notetube/
├── backend/
│   ├── venv/                    # Virtual environment (don't commit)
│   ├── services/
│   │   ├── __init__.py
│   │   ├── youtube_service.py   # Extract transcripts
│   │   └── llm_service.py       # Generate notes with OpenAI
│   ├── .env                     # Secrets (don't commit)
│   ├── .env.example             # Template (commit this)
│   ├── config.py                # Load settings from .env
│   ├── database.py              # SQLite + SQLAlchemy setup
│   ├── models.py                # User, Video, Note tables
│   ├── schemas.py               # Pydantic request/response schemas
│   ├── main.py                  # FastAPI app entry point
│   ├── routes.py                # All API endpoints
│   ├── auth.py                  # Simple bearer token auth
│   ├── notetube.db              # SQLite database (auto-created)
│   ├── requirements.txt          # Python dependencies
│   └── README.md                 # Backend-specific docs
│
├── frontend/                    # React app (coming soon)
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── README.md
│
├── .gitignore
├── README.md                    # This file
└── LICENSE
```

---

## 🔌 API Endpoints

### Authentication

#### `POST /auth/register`
Register a new user and get an API token.

**Request:**
```json
{
  "email": "user@example.com"
}
```

**Response:**
```json
{
  "user_id": 1,
  "email": "user@example.com",
  "api_token": "b49791bef16d5beca9510e62d73f74a6"
}
```

**Usage:**
- Save the `api_token` somewhere safe (it's your password)
- Include it in future requests: `Authorization: Bearer b49791bef16d5beca9510e62d73f74a6`

---

### Generate Notes (Main Endpoint)

#### `POST /notes/generate`
Paste a YouTube URL, get back streaming study notes in real-time.

**Headers:**
```
Authorization: Bearer <your_api_token>
```

**Request:**
```json
{
  "youtube_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
}
```

**Response:** Server-Sent Events (streaming)
```
data: {"text": "# Title", "completed": false}
data: {"text": "\n## Introduction\n", "completed": false}
data: {"text": "This video covers...", "completed": false}
...
data: {"completed": true, "note_id": 1, "video_id": 1}
```

**Flow:**
1. Extract video ID from URL
2. Fetch transcript from YouTube
3. Save video to database
4. Call OpenAI API, streaming chunks as they arrive
5. Save final notes to database
6. Send completion signal

---

### Retrieve Notes

#### `GET /notes`
List all your notes (paginated).

**Headers:**
```
Authorization: Bearer <your_api_token>
```

**Query Parameters:**
- `skip`: Start position (default: 0)
- `limit`: Page size (default: 10)

**Example:**
```
GET /notes?skip=0&limit=10
```

**Response:**
```json
{
  "total": 42,
  "skip": 0,
  "limit": 10,
  "notes": [
    {
      "id": 1,
      "video_id": 1,
      "created_at": "2024-01-15T10:30:00",
      "preview": "# Python Tutorial\n## What is a Function?..."
    }
  ]
}
```

---

#### `GET /notes/{note_id}`
Get a specific note by ID.

**Headers:**
```
Authorization: Bearer <your_api_token>
```

**Example:**
```
GET /notes/1
```

**Response:**
```json
{
  "id": 1,
  "content": "# Python Tutorial\n\n## What is a Function?\n\nA function is a reusable block of code...",
  "created_at": "2024-01-15T10:30:00",
  "video_id": 1
}
```

---

### Health Check

#### `GET /health`
Check if the server is running.

**Response:**
```json
{
  "status": "ok"
}
```

---

## 🔑 Environment Variables

Create a `.env` file in `backend/` (don't commit this):

```
OPENAI_API_KEY=sk-proj-your-actual-key-here
```

Get your key from: https://platform.openai.com/api-keys

---

## 🗂️ Database Schema

### `users` table
```sql
CREATE TABLE users (
  id INTEGER PRIMARY KEY,
  email VARCHAR UNIQUE,
  api_token VARCHAR UNIQUE,  -- Random 32-char string
  created_at DATETIME
)
```

### `videos` table
```sql
CREATE TABLE videos (
  id INTEGER PRIMARY KEY,
  youtube_url VARCHAR,
  youtube_video_id VARCHAR,
  transcript_text TEXT,      -- Full transcript from YouTube
  user_id INTEGER FOREIGN KEY,
  created_at DATETIME
)
```

### `notes` table
```sql
CREATE TABLE notes (
  id INTEGER PRIMARY KEY,
  content TEXT,              -- Generated study notes (markdown)
  video_id INTEGER FOREIGN KEY,
  user_id INTEGER FOREIGN KEY,
  created_at DATETIME
)
```

---

## 🛠️ Development

### Running Tests

```bash
python test_config.py      # Test .env loading
python test_llm.py         # Test OpenAI streaming
```

### Logging

Logs are printed to console with timestamps:
```
2024-01-15 10:30:45,123 [INFO] routes: Extracting transcript for dQw4w9WgXcQ
2024-01-15 10:30:46,456 [INFO] llm_service: Calling OpenAI (streaming)...
2024-01-15 10:31:02,789 [INFO] routes: Note saved: id=1
```

### Debugging

**Server won't start?**
```bash
python -m py_compile main.py routes.py services/*.py
```
This checks for syntax errors.

**Can't connect to database?**
```bash
rm notetube.db
python main.py
```
This recreates the database from scratch.

**API returns 401 Unauthorized?**
- Make sure you registered a user and got a token
- Include the token in the `Authorization` header: `Bearer <token>`

---

## 📦 Dependencies

### Backend

| Package | Version | Purpose |
|---------|---------|---------|
| fastapi | latest | Web framework |
| uvicorn | latest | ASGI server |
| sqlalchemy | latest | ORM for database |
| python-dotenv | latest | Load .env secrets |
| openai | latest | Call OpenAI API |
| youtube-transcript-api | 1.2.4 | Extract YouTube transcripts |
| httpx | latest | HTTP client |
| pydantic | latest | Request/response validation |

Install all with:
```bash
pip install -r requirements.txt
```

---

## 🚢 Deployment (Coming Soon)

### Railway Deployment

```bash
# 1. Create Railway account at https://railway.app
# 2. Connect your GitHub repo
# 3. Set environment variables in Railway dashboard:
#    OPENAI_API_KEY=sk-proj-...
# 4. Deploy

# Railway auto-detects Python + creates Procfile
```

**Production checklist:**
- [ ] Set `OPENAI_MODEL` to `gpt-4o-mini` (cost-optimized)
- [ ] Switch from SQLite to PostgreSQL (Railway provides this)
- [ ] Set `CORS` allowed origins (not "*")
- [ ] Add request rate limiting
- [ ] Set up monitoring/logging

---

## 🗺️ Project Roadmap

### Phase 1: Backend MVP ✅
- [x] FastAPI server with async streaming
- [x] YouTube transcript extraction (youtube-transcript-api)
- [x] OpenAI note generation with streaming
- [x] SQLite database (User, Video, Note models)
- [x] Simple bearer token auth (no JWT)
- [x] Error handling + console logging
- [x] Pagination for note history
- [x] API documentation (Swagger UI)

### Phase 2: Frontend (Next)
- [ ] React app with user registration
- [ ] Paste YouTube URL form
- [ ] Real-time streaming notes display
- [ ] Note history page with search
- [ ] Dark mode toggle
- [ ] Responsive mobile design

### Phase 3: Production
- [ ] Deploy backend to Railway
- [ ] Deploy frontend to Vercel/Railway
- [ ] Switch SQLite → PostgreSQL
- [ ] Add request rate limiting
- [ ] Set up monitoring (error tracking, performance)
- [ ] Add unit tests (pytest)
- [ ] Security audit (CORS, HTTPS, input validation)

### Phase 4: Nice-to-haves (if time)
- [ ] User preferences (note format, language)
- [ ] Share notes via link
- [ ] Email notes to user
- [ ] Organize notes into folders
- [ ] Note editing and custom annotations
- [ ] Browser extension for quick note generation
- [ ] Mobile app (React Native)

---

## 🤝 Contributing

This is an open-source project. Contributions welcome!

**How to contribute:**
1. Fork the repo
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Make changes and test locally
4. Commit with clear messages: `git commit -m "Add feature X"`
5. Push and open a pull request

**Code style:**
- Follow PEP 8 (Python style guide)
- Use type hints in Python
- Keep functions small and focused
- Add docstrings to public functions
- Log important events

---

## 📄 License

MIT License — see LICENSE file for details

---

## 🆘 Troubleshooting

### "ModuleNotFoundError: No module named 'fastapi'"
**Solution:** Activate your virtual environment
```bash
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate
```

### "openai.AuthenticationError: Invalid API key"
**Solution:** Check your `.env` file has the correct key from https://platform.openai.com/api-keys

### "TranscriptsDisabled: No transcripts available"
**Solution:** Try a different YouTube video that has captions enabled

### "sqlite3.OperationalError: no such table: users"
**Solution:** Delete `notetube.db` and restart the server (it recreates all tables)

### Server runs but Swagger UI shows no endpoints
**Solution:** Make sure `routes.py` exists and `main.py` has `app.include_router(router)`

---

## 📚 Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy ORM Tutorial](https://docs.sqlalchemy.org/)
- [OpenAI API Docs](https://platform.openai.com/docs/)
- [YouTube Transcript API](https://github.com/jdepoix/youtube-transcript-api)
- [Railway Docs](https://docs.railway.app/)

---

## 👤 Author

Built by [Your Name] as an MVP for converting YouTube videos into study notes.

---

## 📧 Support

Found a bug? Have a suggestion?
- Open an issue on GitHub
- Email: your-email@example.com

---

**Status:** Backend MVP complete. Ready for frontend development and user testing.

**Last updated:** January 2024

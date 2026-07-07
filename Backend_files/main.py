# main.py
import sys
print("✅ main.py started", file=sys.stderr)

try:
    print("📦 Importing FastAPI...", file=sys.stderr)
    from fastapi import FastAPI
    print("✅ FastAPI imported", file=sys.stderr)
    
    print("📦 Importing CORS...", file=sys.stderr)
    from fastapi.middleware.cors import CORSMiddleware
    print("✅ CORS imported", file=sys.stderr)
    
    print("📦 Importing database...", file=sys.stderr)
    from database import engine, init_db
    print("✅ database imported", file=sys.stderr)
    
    print("📦 Importing models...", file=sys.stderr)
    from models import Base
    print("✅ models imported", file=sys.stderr)

    print("🚀 Creating FastAPI app...", file=sys.stderr)
    app = FastAPI(
        title="NoteTube API",
        description="Convert YouTube videos to study notes",
        version="0.1.0"
    )
    print("✅ FastAPI app created", file=sys.stderr)

    print("🔧 Adding CORS middleware...", file=sys.stderr)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    print("✅ CORS middleware added", file=sys.stderr)

    print("📚 Creating startup event...", file=sys.stderr)
    @app.on_event("startup")
    def startup():
        print("🚀 Creating database tables...", file=sys.stderr)
        init_db()
        print("✅ Database initialized!", file=sys.stderr)
    print("✅ Startup event created", file=sys.stderr)

    print("🏥 Creating health endpoint...", file=sys.stderr)
    @app.get("/health")
    def health_check():
        return {"status": "ok", "message": "NoteTube API is running"}
    print("✅ Health endpoint created", file=sys.stderr)

    print("🏠 Creating root endpoint...", file=sys.stderr)
    @app.get("/")
    def root():
        return {
            "message": "Welcome to NoteTube API",
            "docs": "/docs",
            "version": "0.1.0"
        }
    print("✅ Root endpoint created", file=sys.stderr)

    print("📦 Importing routes...", file=sys.stderr)
    from routes import router
    print("✅ Routes imported", file=sys.stderr)
    
    print("🔗 Including router...", file=sys.stderr)
    app.include_router(router)
    print("✅ Router included", file=sys.stderr)

    print("\n" + "="*50, file=sys.stderr)
    print("✅ ALL SETUP COMPLETE!", file=sys.stderr)
    print("="*50 + "\n", file=sys.stderr)

    if __name__ == "__main__":
        print("🚀 Starting Uvicorn server...", file=sys.stderr)
        import uvicorn
        uvicorn.run(app, host="0.0.0.0", port=8000)

except Exception as e:
    print(f"\n❌ ERROR: {str(e)}", file=sys.stderr)
    import traceback
    traceback.print_exc()
    sys.exit(1)
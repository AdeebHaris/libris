from fastapi import FastAPI 
from fastapi.middleware.cors import CORSMiddleware
from app.routers import books, auth, sessions, ai, bookmarks
from app.database import Base, engine


Base.metadata.create_all(bind=engine)
app = FastAPI(title="BookTracker API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",
        "https://libris-booktracker.vercel.app",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth.router, prefix='/auth',tags=["Auth"])
app.include_router(books.router, prefix='/books', tags=["Books"])
app.include_router(sessions.router, prefix='/reading_sessions', tags=["Reading Sessions"])
app.include_router(ai.router, prefix='/ai', tags=["AI Reader Assist"])
app.include_router(bookmarks.router, tags=["Bookmarks"])
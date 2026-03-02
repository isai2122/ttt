from fastapi import FastAPI, APIRouter, HTTPException
from starlette.middleware.cors import CORSMiddleware
import sqlite3
import os
import logging
from pydantic import BaseModel, Field
from typing import List, Optional
import uuid
from datetime import datetime, timezone
import json
from contextlib import contextmanager

# Create the main app
app = FastAPI(title="IE Valdivia API - TEST")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# SQLite database path
DB_PATH = "/tmp/ievaldivia_test.db"


@contextmanager
def get_db():
    """Context manager for database connections"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()


def init_db():
    """Initialize SQLite database"""
    with get_db() as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS posts (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                image TEXT,
                type TEXT DEFAULT 'image',
                likes INTEGER DEFAULT 0,
                comments TEXT DEFAULT '[]',
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        ''')
        conn.execute('''
            CREATE INDEX IF NOT EXISTS idx_posts_created_at 
            ON posts(created_at DESC)
        ''')
    logging.info("✅ SQLite database initialized for testing")


# Pydantic Models
class Post(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    description: str
    category: str
    image: Optional[str] = None
    type: Optional[str] = 'image'
    likes: int = 0
    comments: List = []
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class PostCreate(BaseModel):
    title: str
    description: str
    category: str
    image: Optional[str] = None
    type: Optional[str] = 'image'


# Startup
@app.on_event("startup")
async def startup():
    init_db()


# API Routes
@api_router.get("/")
async def root():
    return {"message": "IE Valdivia API - TEST MODE (SQLite)", "status": "running"}


@api_router.post("/posts", response_model=Post)
async def create_post(post_in: PostCreate):
    """Create a new post"""
    try:
        post_id = str(uuid.uuid4())
        now = datetime.now(timezone.utc).isoformat()
        
        with get_db() as conn:
            conn.execute('''
                INSERT INTO posts (id, title, description, category, image, type, likes, comments, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (post_id, post_in.title, post_in.description, post_in.category, 
                  post_in.image, post_in.type, 0, '[]', now, now))
        
        logging.info(f"✅ Post created: {post_id}")
        
        return Post(
            id=post_id,
            title=post_in.title,
            description=post_in.description,
            category=post_in.category,
            image=post_in.image,
            type=post_in.type,
            likes=0,
            comments=[],
            created_at=datetime.fromisoformat(now),
            updated_at=datetime.fromisoformat(now)
        )
        
    except Exception as e:
        logging.error(f"❌ Error creating post: {e}")
        raise HTTPException(status_code=500, detail=f"Error creating post: {str(e)}")


@api_router.get("/posts", response_model=List[Post])
async def get_posts():
    """Get all posts ordered by creation date (newest first)"""
    try:
        with get_db() as conn:
            cursor = conn.execute('''
                SELECT id, title, description, category, image, type, likes, comments, created_at, updated_at
                FROM posts
                ORDER BY created_at DESC
            ''')
            rows = cursor.fetchall()
        
        posts = []
        for row in rows:
            posts.append(Post(
                id=row['id'],
                title=row['title'],
                description=row['description'],
                category=row['category'],
                image=row['image'],
                type=row['type'],
                likes=row['likes'],
                comments=json.loads(row['comments']),
                created_at=datetime.fromisoformat(row['created_at']),
                updated_at=datetime.fromisoformat(row['updated_at'])
            ))
        
        logging.info(f"✅ Retrieved {len(posts)} posts")
        return posts
        
    except Exception as e:
        logging.error(f"❌ Error retrieving posts: {e}")
        raise HTTPException(status_code=500, detail=f"Error retrieving posts: {str(e)}")


@api_router.delete("/posts/{post_id}")
async def delete_post(post_id: str):
    """Delete a post"""
    try:
        with get_db() as conn:
            cursor = conn.execute('DELETE FROM posts WHERE id = ?', (post_id,))
            
            if cursor.rowcount == 0:
                raise HTTPException(status_code=404, detail="Post not found")
        
        logging.info(f"✅ Post deleted: {post_id}")
        return {"message": "Post deleted successfully"}
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"❌ Error deleting post: {e}")
        raise HTTPException(status_code=500, detail=f"Error deleting post: {str(e)}")


# Include router
app.include_router(api_router)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_credentials=True,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

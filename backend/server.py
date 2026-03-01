from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
import asyncpg
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field
from typing import List, Optional
import uuid
from datetime import datetime, timezone
import json


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# PostgreSQL/Supabase connection
DATABASE_URL = os.environ.get('DATABASE_URL', 'postgresql://user:password@localhost:5432/ievaldivia')

# Create the main app
app = FastAPI(title="IE Valdivia API")

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")

# Global connection pool
pool = None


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


# Database initialization
async def init_db():
    """Initialize database connection pool and create tables if they don't exist"""
    global pool
    
    try:
        pool = await asyncpg.create_pool(
            DATABASE_URL,
            min_size=1,
            max_size=10,
            command_timeout=60
        )
        
        # Create posts table if it doesn't exist
        async with pool.acquire() as conn:
            await conn.execute('''
                CREATE TABLE IF NOT EXISTS posts (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL,
                    category TEXT NOT NULL,
                    image TEXT,
                    type TEXT DEFAULT 'image',
                    likes INTEGER DEFAULT 0,
                    comments JSONB DEFAULT '[]'::jsonb,
                    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
                    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
                )
            ''')
            
            # Create index on created_at for faster sorting
            await conn.execute('''
                CREATE INDEX IF NOT EXISTS idx_posts_created_at 
                ON posts(created_at DESC)
            ''')
            
            logging.info("✅ Database initialized successfully")
            
    except Exception as e:
        logging.error(f"❌ Error initializing database: {e}")
        raise


async def close_db():
    """Close database connection pool"""
    global pool
    if pool:
        await pool.close()
        logging.info("Database connection closed")


# Startup and shutdown events
@app.on_event("startup")
async def startup():
    await init_db()

@app.on_event("shutdown")
async def shutdown():
    await close_db()


# API Routes
@api_router.get("/")
async def root():
    return {"message": "IE Valdivia API - Running with Supabase (PostgreSQL)"}


@api_router.post("/posts", response_model=Post)
async def create_post(post_in: PostCreate):
    """Create a new post"""
    try:
        post_id = str(uuid.uuid4())
        now = datetime.now(timezone.utc)
        
        async with pool.acquire() as conn:
            await conn.execute('''
                INSERT INTO posts (id, title, description, category, image, type, likes, comments, created_at, updated_at)
                VALUES ($1, $2, $3, $4, $5, $6, $7, $8, $9, $10)
            ''', post_id, post_in.title, post_in.description, post_in.category, 
                post_in.image, post_in.type, 0, json.dumps([]), now, now)
        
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
            created_at=now,
            updated_at=now
        )
        
    except Exception as e:
        logging.error(f"❌ Error creating post: {e}")
        raise HTTPException(status_code=500, detail=f"Error creating post: {str(e)}")


@api_router.get("/posts", response_model=List[Post])
async def get_posts():
    """Get all posts ordered by creation date (newest first)"""
    try:
        async with pool.acquire() as conn:
            rows = await conn.fetch('''
                SELECT id, title, description, category, image, type, likes, comments, created_at, updated_at
                FROM posts
                ORDER BY created_at DESC
            ''')
        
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
                comments=json.loads(row['comments']) if isinstance(row['comments'], str) else row['comments'],
                created_at=row['created_at'],
                updated_at=row['updated_at']
            ))
        
        logging.info(f"✅ Retrieved {len(posts)} posts")
        return posts
        
    except Exception as e:
        logging.error(f"❌ Error retrieving posts: {e}")
        raise HTTPException(status_code=500, detail=f"Error retrieving posts: {str(e)}")


@api_router.get("/posts/{post_id}", response_model=Post)
async def get_post(post_id: str):
    """Get a single post by ID"""
    try:
        async with pool.acquire() as conn:
            row = await conn.fetchrow('''
                SELECT id, title, description, category, image, type, likes, comments, created_at, updated_at
                FROM posts
                WHERE id = $1
            ''', post_id)
        
        if not row:
            raise HTTPException(status_code=404, detail="Post not found")
        
        return Post(
            id=row['id'],
            title=row['title'],
            description=row['description'],
            category=row['category'],
            image=row['image'],
            type=row['type'],
            likes=row['likes'],
            comments=json.loads(row['comments']) if isinstance(row['comments'], str) else row['comments'],
            created_at=row['created_at'],
            updated_at=row['updated_at']
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"❌ Error retrieving post: {e}")
        raise HTTPException(status_code=500, detail=f"Error retrieving post: {str(e)}")


@api_router.put("/posts/{post_id}", response_model=Post)
async def update_post(post_id: str, post_in: PostCreate):
    """Update an existing post"""
    try:
        now = datetime.now(timezone.utc)
        
        async with pool.acquire() as conn:
            # Check if post exists
            existing = await conn.fetchrow('SELECT id FROM posts WHERE id = $1', post_id)
            if not existing:
                raise HTTPException(status_code=404, detail="Post not found")
            
            # Update post
            await conn.execute('''
                UPDATE posts
                SET title = $2, description = $3, category = $4, image = $5, type = $6, updated_at = $7
                WHERE id = $1
            ''', post_id, post_in.title, post_in.description, post_in.category, 
                post_in.image, post_in.type, now)
            
            # Fetch updated post
            row = await conn.fetchrow('''
                SELECT id, title, description, category, image, type, likes, comments, created_at, updated_at
                FROM posts
                WHERE id = $1
            ''', post_id)
        
        logging.info(f"✅ Post updated: {post_id}")
        
        return Post(
            id=row['id'],
            title=row['title'],
            description=row['description'],
            category=row['category'],
            image=row['image'],
            type=row['type'],
            likes=row['likes'],
            comments=json.loads(row['comments']) if isinstance(row['comments'], str) else row['comments'],
            created_at=row['created_at'],
            updated_at=row['updated_at']
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logging.error(f"❌ Error updating post: {e}")
        raise HTTPException(status_code=500, detail=f"Error updating post: {str(e)}")


@api_router.delete("/posts/{post_id}")
async def delete_post(post_id: str):
    """Delete a post"""
    try:
        async with pool.acquire() as conn:
            result = await conn.execute('DELETE FROM posts WHERE id = $1', post_id)
            
            # Check if any row was deleted
            if result == "DELETE 0":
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
    allow_origins=os.environ.get('CORS_ORIGINS', '*').split(','),
    allow_methods=["*"],
    allow_headers=["*"],
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

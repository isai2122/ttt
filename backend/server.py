from fastapi import FastAPI, APIRouter, HTTPException
from dotenv import load_dotenv
from starlette.middleware.cors import CORSMiddleware
from motor.motor_asyncio import AsyncIOMotorClient
import os
import logging
from pathlib import Path
from pydantic import BaseModel, Field, ConfigDict
from typing import List, Optional
import uuid
from datetime import datetime, timezone


ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

# MongoDB connection - with fallback for environment variables
mongo_url = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ.get('DB_NAME', 'ie_valdivia')]

# Create the main app without a prefix
app = FastAPI()

# Create a router with the /api prefix
api_router = APIRouter(prefix="/api")


# Define Models
class StatusCheck(BaseModel):
    model_config = ConfigDict(extra="ignore")  # Ignore MongoDB's _id field
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    client_name: str
    timestamp: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class StatusCheckCreate(BaseModel):
    client_name: str

# Post Models for IE Valdivia
class Post(BaseModel):
    model_config = ConfigDict(extra="ignore")
    
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str
    description: str
    category: str
    image: Optional[str] = None
    type: Optional[str] = 'image'
    likes: int = 0
    comments: List = []
    createdAt: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updatedAt: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class PostCreate(BaseModel):
    title: str
    description: str
    category: str
    image: Optional[str] = None
    type: Optional[str] = 'image'

# Add your routes to the router instead of directly to app
@api_router.get("/")
async def root():
    return {"message": "IE Valdivia API - Running"}

@api_router.post("/status", response_model=StatusCheck)
async def create_status_check(input: StatusCheckCreate):
    status_dict = input.model_dump()
    status_obj = StatusCheck(**status_dict)
    
    # Convert to dict and serialize datetime to ISO string for MongoDB
    doc = status_obj.model_dump()
    doc['timestamp'] = doc['timestamp'].isoformat()
    
    _ = await db.status_checks.insert_one(doc)
    return status_obj

@api_router.get("/status", response_model=List[StatusCheck])
async def get_status_checks():
    # Exclude MongoDB's _id field from the query results
    status_checks = await db.status_checks.find({}, {"_id": 0}).to_list(1000)
    
    # Convert ISO string timestamps back to datetime objects
    for check in status_checks:
        if isinstance(check['timestamp'], str):
            check['timestamp'] = datetime.fromisoformat(check['timestamp'])
    
    return status_checks

# Posts endpoints for IE Valdivia
@api_router.post("/posts", response_model=Post)
async def create_post(post_in: PostCreate):
    try:
        post_data = post_in.model_dump()
        post = Post(**post_data)
        
        # Convert to dict and serialize datetime to ISO string for MongoDB
        doc = post.model_dump()
        doc['createdAt'] = doc['createdAt'].isoformat()
        doc['updatedAt'] = doc['updatedAt'].isoformat()
        
        await db.posts.insert_one(doc)
        logger.info(f"Post created successfully: {post.id}")
        return post
    except Exception as e:
        logger.error(f"Error creating post: {e}")
        raise HTTPException(status_code=500, detail=f"Internal server error while creating post: {str(e)}")

@api_router.get("/posts", response_model=List[Post])
async def get_posts():
    try:
        posts = await db.posts.find({}, {"_id": 0}).sort("createdAt", -1).to_list(1000)
        
        # Convert ISO string timestamps back to datetime objects
        for post in posts:
            if isinstance(post.get('createdAt'), str):
                post['createdAt'] = datetime.fromisoformat(post['createdAt'])
            if isinstance(post.get('updatedAt'), str):
                post['updatedAt'] = datetime.fromisoformat(post['updatedAt'])
        
        logger.info(f"Retrieved {len(posts)} posts")
        return posts
    except Exception as e:
        logger.error(f"Error retrieving posts: {e}")
        raise HTTPException(status_code=500, detail=f"Internal server error while retrieving posts: {str(e)}")

@api_router.put("/posts/{post_id}", response_model=Post)
async def update_post(post_id: str, post_in: PostCreate):
    try:
        existing_post = await db.posts.find_one({"id": post_id}, {"_id": 0})
        if not existing_post:
            raise HTTPException(status_code=404, detail="Post not found")
        
        update_data = post_in.model_dump(exclude_unset=True)
        update_data["updatedAt"] = datetime.now(timezone.utc).isoformat()
        
        await db.posts.update_one({"id": post_id}, {"$set": update_data})
        updated_post = await db.posts.find_one({"id": post_id}, {"_id": 0})
        
        # Convert ISO string timestamps back to datetime objects
        if isinstance(updated_post.get('createdAt'), str):
            updated_post['createdAt'] = datetime.fromisoformat(updated_post['createdAt'])
        if isinstance(updated_post.get('updatedAt'), str):
            updated_post['updatedAt'] = datetime.fromisoformat(updated_post['updatedAt'])
        
        logger.info(f"Post updated successfully: {post_id}")
        return Post(**updated_post)
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error updating post: {e}")
        raise HTTPException(status_code=500, detail=f"Internal server error while updating post: {str(e)}")

@api_router.delete("/posts/{post_id}")
async def delete_post(post_id: str):
    try:
        delete_result = await db.posts.delete_one({"id": post_id})
        if delete_result.deleted_count == 0:
            raise HTTPException(status_code=404, detail="Post not found")
        logger.info(f"Post deleted successfully: {post_id}")
        return {"message": "Post deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error deleting post: {e}")
        raise HTTPException(status_code=500, detail=f"Internal server error while deleting post: {str(e)}")

# Include the router in the main app
app.include_router(api_router)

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

@app.on_event("shutdown")
async def shutdown_db_client():
    client.close()
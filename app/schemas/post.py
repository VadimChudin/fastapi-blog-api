"""Post schemas."""

from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class PostBase(BaseModel):
    """Base post schema."""
    title: str
    content: str
    is_published: bool = True


class PostCreate(PostBase):
    """Schema for post creation."""
    pass


class PostUpdate(BaseModel):
    """Schema for post update."""
    title: Optional[str] = None
    content: Optional[str] = None
    is_published: Optional[bool] = None


class Post(PostBase):
    """Schema for post response."""
    id: int
    author_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class PostWithAuthor(Post):
    """Schema for post with author information."""
    author: dict

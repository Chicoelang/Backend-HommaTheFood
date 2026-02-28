"""
Review model schemas
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class ReviewBase(BaseModel):
    """Base review schema"""
    restaurant_id: int
    reviewer_name: str = Field(..., min_length=1, max_length=255)
    rating: int = Field(..., ge=1, le=5)
    comment: Optional[str] = None

class ReviewCreate(ReviewBase):
    """Schema for creating a review"""
    pass

class ReviewUpdate(BaseModel):
    """Schema for updating a review"""
    reviewer_name: Optional[str] = Field(None, min_length=1, max_length=255)
    rating: Optional[int] = Field(None, ge=1, le=5)
    comment: Optional[str] = None

class Review(ReviewBase):
    """Review schema with all fields"""
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

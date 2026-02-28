"""
Restaurant model schemas
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

class RestaurantBase(BaseModel):
    """Base restaurant schema"""
    name: str = Field(..., min_length=1, max_length=255)
    address: Optional[str] = None
    phone: Optional[str] = None
    cuisine_type: Optional[str] = None
    description: Optional[str] = None

class RestaurantCreate(RestaurantBase):
    """Schema for creating a restaurant"""
    pass

class RestaurantUpdate(BaseModel):
    """Schema for updating a restaurant"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    address: Optional[str] = None
    phone: Optional[str] = None
    cuisine_type: Optional[str] = None
    description: Optional[str] = None

class Restaurant(RestaurantBase):
    """Restaurant schema with all fields"""
    id: int
    created_at: datetime
    
    class Config:
        from_attributes = True

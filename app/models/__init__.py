"""
Database models
"""
from app.models.restaurant import Restaurant, RestaurantCreate, RestaurantUpdate
from app.models.review import Review, ReviewCreate, ReviewUpdate

__all__ = [
    "Restaurant",
    "RestaurantCreate",
    "RestaurantUpdate",
    "Review",
    "ReviewCreate",
    "ReviewUpdate",
]

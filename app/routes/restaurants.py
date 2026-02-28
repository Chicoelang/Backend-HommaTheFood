"""
Restaurant API endpoints
"""
from fastapi import APIRouter, HTTPException, status
from typing import List
from app.models.restaurant import Restaurant, RestaurantCreate, RestaurantUpdate
from app.database import get_db

router = APIRouter()

@router.get("/", response_model=List[Restaurant])
async def get_restaurants():
    """Get all restaurants"""
    try:
        db = get_db()
        response = db.table("restaurants").select("*").execute()
        return response.data
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching restaurants: {str(e)}"
        )

@router.get("/{restaurant_id}", response_model=Restaurant)
async def get_restaurant(restaurant_id: int):
    """Get a specific restaurant by ID"""
    try:
        db = get_db()
        response = db.table("restaurants").select("*").eq("id", restaurant_id).execute()
        
        if not response.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Restaurant with id {restaurant_id} not found"
            )
        
        return response.data[0]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching restaurant: {str(e)}"
        )

@router.post("/", response_model=Restaurant, status_code=status.HTTP_201_CREATED)
async def create_restaurant(restaurant: RestaurantCreate):
    """Create a new restaurant"""
    try:
        db = get_db()
        response = db.table("restaurants").insert(restaurant.model_dump()).execute()
        return response.data[0]
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating restaurant: {str(e)}"
        )

@router.put("/{restaurant_id}", response_model=Restaurant)
async def update_restaurant(restaurant_id: int, restaurant: RestaurantUpdate):
    """Update a restaurant"""
    try:
        db = get_db()
        
        # Check if restaurant exists
        existing = db.table("restaurants").select("*").eq("id", restaurant_id).execute()
        if not existing.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Restaurant with id {restaurant_id} not found"
            )
        
        # Update only provided fields
        update_data = restaurant.model_dump(exclude_unset=True)
        response = db.table("restaurants").update(update_data).eq("id", restaurant_id).execute()
        return response.data[0]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating restaurant: {str(e)}"
        )

@router.delete("/{restaurant_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_restaurant(restaurant_id: int):
    """Delete a restaurant"""
    try:
        db = get_db()
        
        # Check if restaurant exists
        existing = db.table("restaurants").select("*").eq("id", restaurant_id).execute()
        if not existing.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Restaurant with id {restaurant_id} not found"
            )
        
        db.table("restaurants").delete().eq("id", restaurant_id).execute()
        return None
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting restaurant: {str(e)}"
        )

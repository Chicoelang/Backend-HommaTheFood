"""
Review API endpoints
"""
from fastapi import APIRouter, HTTPException, status, Query
from typing import List, Optional
from app.models.review import Review, ReviewCreate, ReviewUpdate
from app.database import get_db

router = APIRouter()

@router.get("/", response_model=List[Review])
async def get_reviews(restaurant_id: Optional[int] = Query(None)):
    """Get all reviews, optionally filtered by restaurant_id"""
    try:
        db = get_db()
        query = db.table("reviews").select("*")
        
        if restaurant_id is not None:
            query = query.eq("restaurant_id", restaurant_id)
        
        response = query.execute()
        return response.data
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching reviews: {str(e)}"
        )

@router.get("/{review_id}", response_model=Review)
async def get_review(review_id: int):
    """Get a specific review by ID"""
    try:
        db = get_db()
        response = db.table("reviews").select("*").eq("id", review_id).execute()
        
        if not response.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Review with id {review_id} not found"
            )
        
        return response.data[0]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching review: {str(e)}"
        )

@router.post("/", response_model=Review, status_code=status.HTTP_201_CREATED)
async def create_review(review: ReviewCreate):
    """Create a new review"""
    try:
        db = get_db()
        
        # Verify restaurant exists
        restaurant = db.table("restaurants").select("id").eq("id", review.restaurant_id).execute()
        if not restaurant.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Restaurant with id {review.restaurant_id} not found"
            )
        
        response = db.table("reviews").insert(review.model_dump()).execute()
        return response.data[0]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating review: {str(e)}"
        )

@router.put("/{review_id}", response_model=Review)
async def update_review(review_id: int, review: ReviewUpdate):
    """Update a review"""
    try:
        db = get_db()
        
        # Check if review exists
        existing = db.table("reviews").select("*").eq("id", review_id).execute()
        if not existing.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Review with id {review_id} not found"
            )
        
        # Update only provided fields
        update_data = review.model_dump(exclude_unset=True)
        response = db.table("reviews").update(update_data).eq("id", review_id).execute()
        return response.data[0]
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error updating review: {str(e)}"
        )

@router.delete("/{review_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_review(review_id: int):
    """Delete a review"""
    try:
        db = get_db()
        
        # Check if review exists
        existing = db.table("reviews").select("*").eq("id", review_id).execute()
        if not existing.data:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Review with id {review_id} not found"
            )
        
        db.table("reviews").delete().eq("id", review_id).execute()
        return None
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error deleting review: {str(e)}"
        )

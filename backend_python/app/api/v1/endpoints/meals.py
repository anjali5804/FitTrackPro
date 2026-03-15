from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.base import get_db
from app.services.meal_service import create_meal, get_meals_by_user, delete_meal
from app.schemas.user import Meal, MealCreate

router = APIRouter()

@router.post("/user/{user_id}", response_model=Meal)
def add_meal(
    user_id: int, 
    meal: MealCreate, 
    db: Session = Depends(get_db)
):
    return create_meal(db=db, meal=meal, user_id=user_id)

@router.get("/user/{user_id}", response_model=List[Meal])
def get_user_meals(
    user_id: int, 
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db)
):
    meals = get_meals_by_user(db, user_id=user_id, skip=skip, limit=limit)
    return meals

@router.delete("/{meal_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_meal_endpoint(
    meal_id: int, 
    db: Session = Depends(get_db)
):
    db_meal = delete_meal(db, meal_id=meal_id)
    if db_meal is None:
        raise HTTPException(status_code=404, detail="Meal not found")
    return None
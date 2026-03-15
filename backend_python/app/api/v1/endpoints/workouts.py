from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.base import get_db
from app.services.workout_service import create_workout, get_workouts_by_user, delete_workout
from app.schemas.user import Workout, WorkoutCreate

router = APIRouter()

@router.post("/user/{user_id}", response_model=Workout)
def add_workout(
    user_id: int, 
    workout: WorkoutCreate, 
    db: Session = Depends(get_db)
):
    return create_workout(db=db, workout=workout, user_id=user_id)

@router.get("/user/{user_id}", response_model=List[Workout])
def get_user_workouts(
    user_id: int, 
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db)
):
    workouts = get_workouts_by_user(db, user_id=user_id, skip=skip, limit=limit)
    return workouts

@router.delete("/{workout_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_workout_endpoint(
    workout_id: int, 
    db: Session = Depends(get_db)
):
    db_workout = delete_workout(db, workout_id=workout_id)
    if db_workout is None:
        raise HTTPException(status_code=404, detail="Workout not found")
    return None
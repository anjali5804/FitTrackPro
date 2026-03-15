from sqlalchemy.orm import Session
from app.models.user import Workout
from app.schemas.user import WorkoutCreate

def get_workout(db: Session, workout_id: int):
    return db.query(Workout).filter(Workout.id == workout_id).first()

def get_workouts_by_user(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(Workout).filter(Workout.user_id == user_id).offset(skip).limit(limit).all()

def create_workout(db: Session, workout: WorkoutCreate, user_id: int):
    db_workout = Workout(
        **workout.dict(),
        user_id=user_id
    )
    db.add(db_workout)
    db.commit()
    db.refresh(db_workout)
    return db_workout

def delete_workout(db: Session, workout_id: int):
    db_workout = db.query(Workout).filter(Workout.id == workout_id).first()
    if db_workout:
        db.delete(db_workout)
        db.commit()
    return db_workout
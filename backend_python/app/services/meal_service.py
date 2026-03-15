from sqlalchemy.orm import Session
from app.models.user import Meal
from app.schemas.user import MealCreate

def get_meal(db: Session, meal_id: int):
    return db.query(Meal).filter(Meal.id == meal_id).first()

def get_meals_by_user(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(Meal).filter(Meal.user_id == user_id).offset(skip).limit(limit).all()

def create_meal(db: Session, meal: MealCreate, user_id: int):
    db_meal = Meal(
        **meal.dict(),
        user_id=user_id
    )
    db.add(db_meal)
    db.commit()
    db.refresh(db_meal)
    return db_meal

def delete_meal(db: Session, meal_id: int):
    db_meal = db.query(Meal).filter(Meal.id == meal_id).first()
    if db_meal:
        db.delete(db_meal)
        db.commit()
    return db_meal
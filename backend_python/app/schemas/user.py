from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime

model_config = {
    "populate_by_name": True,
    "str_to_lower": False,
}

class UserBase(BaseModel):
    model_config = {"populate_by_name": True}
    
    email: EmailStr
    full_name: str
    age: Optional[int] = None
    height: Optional[float] = None  # in cm
    weight: Optional[float] = None  # in kg
    gender: Optional[str] = None
    fitness_goal: Optional[str] = None

class UserCreate(UserBase):
    password: str = Field(..., min_length=6)

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    age: Optional[int] = None
    height: Optional[float] = None
    weight: Optional[float] = None
    gender: Optional[str] = None
    fitness_goal: Optional[str] = None

class UserInDBBase(UserBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True

class UserInDB(UserInDBBase):
    pass

class User(UserInDBBase):
    pass

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None

class WorkoutBase(BaseModel):
    workout_type: str
    duration: int = Field(..., gt=0)  # minutes
    calories_burned: Optional[int] = None
    distance: Optional[float] = None  # km
    heart_rate_avg: Optional[int] = None
    heart_rate_max: Optional[int] = None
    notes: Optional[str] = None
    workout_date: Optional[datetime] = None

class WorkoutCreate(WorkoutBase):
    pass

class WorkoutUpdate(BaseModel):
    workout_type: Optional[str] = None
    duration: Optional[int] = Field(None, gt=0)
    calories_burned: Optional[int] = None
    distance: Optional[float] = None
    heart_rate_avg: Optional[int] = None
    heart_rate_max: Optional[int] = None
    notes: Optional[str] = None
    workout_date: Optional[datetime] = None

class WorkoutInDBBase(WorkoutBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class WorkoutInDB(WorkoutInDBBase):
    pass

class Workout(WorkoutInDBBase):
    pass

class MealBase(BaseModel):
    meal_type: str  # breakfast, lunch, dinner, snack
    food_name: str
    calories: int = Field(..., gt=0)
    protein: float = Field(..., gt=0)  # grams
    carbs: float = Field(..., gt=0)  # grams
    fat: float = Field(..., gt=0)  # grams
    notes: Optional[str] = None
    meal_date: Optional[datetime] = None

class MealCreate(MealBase):
    pass

class MealUpdate(BaseModel):
    meal_type: Optional[str] = None
    food_name: Optional[str] = None
    calories: Optional[int] = Field(None, gt=0)
    protein: Optional[float] = Field(None, gt=0)
    carbs: Optional[float] = Field(None, gt=0)
    fat: Optional[float] = Field(None, gt=0)
    notes: Optional[str] = None
    meal_date: Optional[datetime] = None

class MealInDBBase(MealBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class MealInDB(MealInDBBase):
    pass

class Meal(MealInDBBase):
    pass

class HealthMetricsBase(BaseModel):
    weight: Optional[float] = None  # kg
    bmi: Optional[float] = None
    heart_rate: Optional[int] = None  # resting heart rate
    blood_pressure_systolic: Optional[int] = None
    blood_pressure_diastolic: Optional[int] = None
    steps: Optional[int] = None
    sleep_hours: Optional[float] = None
    water_intake: Optional[int] = None  # glasses
    mood: Optional[str] = None
    stress_level: Optional[int] = Field(None, ge=1, le=10)  # 1-10 scale
    recorded_at: Optional[datetime] = None

class HealthMetricsCreate(HealthMetricsBase):
    pass

class HealthMetricsUpdate(BaseModel):
    weight: Optional[float] = None
    bmi: Optional[float] = None
    heart_rate: Optional[int] = None
    blood_pressure_systolic: Optional[int] = None
    blood_pressure_diastolic: Optional[int] = None
    steps: Optional[int] = None
    sleep_hours: Optional[float] = None
    water_intake: Optional[int] = None
    mood: Optional[str] = None
    stress_level: Optional[int] = Field(None, ge=1, le=10)
    recorded_at: Optional[datetime] = None

class HealthMetricsInDBBase(HealthMetricsBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True

class HealthMetricsInDB(HealthMetricsInDBBase):
    pass

class HealthMetrics(HealthMetricsInDBBase):
    pass

# Dashboard schemas
class DailyStats(BaseModel):
    date: str
    calories_burned: int
    calories_consumed: int
    workout_minutes: int
    sleep_hours: float
    steps: int

    class Config:
        populate_by_name = True

class AIInsights(BaseModel):
    summary: str
    recommendations: List[str]
    alerts: List[str]

    class Config:
        populate_by_name = True

class DashboardKPIs(BaseModel):
    total_workouts: int
    total_calories_burned: int
    total_workout_minutes: int
    average_heart_rate: Optional[float] = None
    current_weight: Optional[float] = None
    bmi: Optional[float] = None
    total_steps: int
    total_sleep_hours: float
    water_intake: int
    total_calories_consumed: float
    total_protein: float
    streak_days: int
    weekly_stats: List[DailyStats]
    ai_insights: AIInsights

    class Config:
        populate_by_name = True
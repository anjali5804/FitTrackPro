from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.base import get_db
from app.services.user_service import get_user
from app.services.workout_service import get_workouts_by_user
from app.services.meal_service import get_meals_by_user
from app.services.health_metrics_service import get_health_metrics_by_user, get_latest_health_metric
from app.services.ai_insights_service import generate_insights
from app.schemas.user import DashboardKPIs

router = APIRouter()

@router.get("/user/{user_id}", response_model=DashboardKPIs)
def get_dashboard_kpis(
    user_id: int, 
    db: Session = Depends(get_db)
):
    # Get user
    user = get_user(db, user_id=user_id)
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Get data
    workouts = get_workouts_by_user(db, user_id=user_id)
    meals = get_meals_by_user(db, user_id=user_id)
    health_metrics = get_health_metrics_by_user(db, user_id=user_id)
    latest_health = get_latest_health_metric(db, user_id=user_id)
    
    # Calculate KPIs
    total_workouts = len(workouts)
    total_calories_burned = sum(w.calories_burned or 0 for w in workouts)
    total_workout_minutes = sum(w.duration for w in workouts)
    
    # Average heart rate from latest health metrics or all
    heart_rates = [hm.heart_rate for hm in health_metrics if hm.heart_rate is not None]
    average_heart_rate = sum(heart_rates) / len(heart_rates) if heart_rates else None
    
    current_weight = latest_health.weight if latest_health and latest_health.weight else None
    bmi = latest_health.bmi if latest_health and latest_health.bmi else None
    
    total_steps = sum(hm.steps or 0 for hm in health_metrics)
    total_sleep_hours = sum(hm.sleep_hours or 0 for hm in health_metrics)
    water_intake = sum(hm.water_intake or 0 for hm in health_metrics)
    
    total_calories_consumed = sum(m.calories for m in meals)
    total_protein = sum(m.protein for m in meals)
    
    # Calculate streak (simplified - consecutive days with activity)
    streak_days = 0  # This would need more complex logic in production
    
    # Weekly stats (last 7 days)
    from datetime import datetime, timedelta
    week_ago = datetime.now() - timedelta(days=7)
    
    weekly_workouts = [w for w in workouts if w.workout_date >= week_ago]
    weekly_meals = [m for m in meals if m.meal_date >= week_ago]
    weekly_health = [hm for hm in health_metrics if hm.recorded_at >= week_ago]
    
    # Group by date
    from collections import defaultdict
    daily_stats_dict = defaultdict(lambda: {
        "calories_burned": 0,
        "calories_consumed": 0,
        "workout_minutes": 0,
        "sleep_hours": 0.0,
        "steps": 0
    })
    
    for w in weekly_workouts:
        date_key = w.workout_date.strftime("%Y-%m-%d")
        daily_stats_dict[date_key]["calories_burned"] += w.calories_burned or 0
        daily_stats_dict[date_key]["workout_minutes"] += w.duration
    
    for m in weekly_meals:
        date_key = m.meal_date.strftime("%Y-%m-%d")
        daily_stats_dict[date_key]["calories_consumed"] += m.calories
    
    for hm in weekly_health:
        date_key = hm.recorded_at.strftime("%Y-%m-%d")
        daily_stats_dict[date_key]["sleep_hours"] += hm.sleep_hours or 0
        daily_stats_dict[date_key]["steps"] += hm.steps or 0
    
    weekly_stats = [
        {
            "date": date,
            "calories_burned": stats["calories_burned"],
            "calories_consumed": stats["calories_consumed"],
            "workout_minutes": stats["workout_minutes"],
            "sleep_hours": stats["sleep_hours"],
            "steps": stats["steps"]
        }
        for date, stats in sorted(daily_stats_dict.items())
    ]
    
    # Generate AI insights
    ai_insights = generate_insights(
        user_id=user_id,
        total_workouts=total_workouts,
        total_calories_burned=total_calories_burned,
        total_calories_consumed=total_calories_consumed,
        total_protein=total_protein
    )
    
    return DashboardKPIs(
        total_workouts=total_workouts,
        total_calories_burned=total_calories_burned,
        total_workout_minutes=total_workout_minutes,
        average_heart_rate=average_heart_rate,
        current_weight=current_weight,
        bmi=bmi,
        total_steps=total_steps,
        total_sleep_hours=total_sleep_hours,
        water_intake=water_intake,
        total_calories_consumed=total_calories_consumed,
        total_protein=total_protein,
        streak_days=streak_days,
        weekly_stats=weekly_stats,
        ai_insights=ai_insights
    )
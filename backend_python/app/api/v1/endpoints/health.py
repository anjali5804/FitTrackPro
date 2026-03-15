from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.db.base import get_db
from app.services.health_metrics_service import (
    create_health_metric, 
    get_health_metrics_by_user, 
    delete_health_metric,
    get_latest_health_metric
)
from app.schemas.user import HealthMetrics, HealthMetricsCreate

router = APIRouter()

@router.post("/user/{user_id}", response_model=HealthMetrics)
def add_health_metrics(
    user_id: int, 
    health_metric: HealthMetricsCreate, 
    db: Session = Depends(get_db)
):
    return create_health_metric(db=db, health_metric=health_metric, user_id=user_id)

@router.get("/user/{user_id}", response_model=List[HealthMetrics])
def get_user_health_metrics(
    user_id: int, 
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db)
):
    health_metrics = get_health_metrics_by_user(db, user_id=user_id, skip=skip, limit=limit)
    return health_metrics

@router.get("/user/{user_id}/latest", response_model=HealthMetrics)
def get_latest_health_metrics(
    user_id: int, 
    db: Session = Depends(get_db)
):
    health_metric = get_latest_health_metric(db, user_id=user_id)
    if health_metric is None:
        raise HTTPException(status_code=404, detail="No health metrics found")
    return health_metric

@router.delete("/{health_metric_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_health_metric_endpoint(
    health_metric_id: int, 
    db: Session = Depends(get_db)
):
    db_health_metric = delete_health_metric(db, health_metric_id=health_metric_id)
    if db_health_metric is None:
        raise HTTPException(status_code=404, detail="Health metric not found")
    return None
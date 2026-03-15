from sqlalchemy.orm import Session
from app.models.user import HealthMetrics
from app.schemas.user import HealthMetricsCreate

def get_health_metric(db: Session, health_metric_id: int):
    return db.query(HealthMetrics).filter(HealthMetrics.id == health_metric_id).first()

def get_health_metrics_by_user(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(HealthMetrics).filter(HealthMetrics.user_id == user_id).offset(skip).limit(limit).all()

def create_health_metric(db: Session, health_metric: HealthMetricsCreate, user_id: int):
    db_health_metric = HealthMetrics(
        **health_metric.dict(),
        user_id=user_id
    )
    db.add(db_health_metric)
    db.commit()
    db.refresh(db_health_metric)
    return db_health_metric

def delete_health_metric(db: Session, health_metric_id: int):
    db_health_metric = db.query(HealthMetrics).filter(HealthMetrics.id == health_metric_id).first()
    if db_health_metric:
        db.delete(db_health_metric)
        db.commit()
    return db_health_metric

def get_latest_health_metric(db: Session, user_id: int):
    return db.query(HealthMetrics).filter(HealthMetrics.user_id == user_id).order_by(HealthMetrics.recorded_at.desc()).first()
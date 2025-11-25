from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.db.session import get_db
from app.models import schemas
from app.services.analytics_service import AnalyticsService
# from app.tasks import analytics_tasks

router = APIRouter()


@router.post("/sales", response_model=List[schemas.SalesAnalytics])
async def get_sales_analytics(
    analytics_request: schemas.AnalyticsRequest,
    db: Session = Depends(get_db),
):
    analytics = AnalyticsService.get_sales_analytics(
        db, analytics_request.product_ids, analytics_request.date_range
    )
    return analytics


@router.post("/sales/async")
async def trigger_async_analytics(analytics_request: schemas.AnalyticsRequest):
    return
    # Trigger async Celery task
    # task = analytics_tasks.generate_sales_report.delay(
    #     product_ids=analytics_request.product_ids,
    #     date_range=analytics_request.date_range,
    # )
    # return {"task_id": task.id, "status": "Processing"}

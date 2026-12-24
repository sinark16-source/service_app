"""
مسارات إدارة طلبات الخدمة: إنشاء طلب، تقديم عرض من الحرفي، عرض الطلبات.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
import models
import schemas

router = APIRouter(prefix="/requests", tags=["Service Requests"])


@router.post("/", response_model=schemas.ServiceRequestOut)
def create_request(payload: schemas.ServiceRequestCreate, db: Session = Depends(get_db)):
    """العميل ينشئ طلب خدمة جديد (سباكة/كهرباء/تدفئة/تكييف/ستلايت...)"""
    new_request = models.ServiceRequest(
        customer_id=payload.customer_id,
        specialty=payload.specialty,
        description=payload.description,
        address=payload.address,
        latitude=payload.latitude,
        longitude=payload.longitude,
        status=models.RequestStatus.PENDING,
    )
    db.add(new_request)
    db.commit()
    db.refresh(new_request)
    return new_request


@router.post("/offer", response_model=schemas.ServiceRequestOut)
def submit_offer(payload: schemas.TechnicianOffer, technician_id: str, db: Session = Depends(get_db)):
    """الحرفي يدخل تكلفة المواد والأجرة ويقدّم عرضًا على الطلب"""
    req = db.query(models.ServiceRequest).filter(
        models.ServiceRequest.id == payload.request_id
    ).first()
    if not req:
        raise HTTPException(status_code=404, detail="Request not found")

    req.technician_id = technician_id
    req.materials_cost = payload.materials_cost
    req.labor_cost = payload.labor_cost
    req.extra_fees = payload.extra_fees
    req.status = models.RequestStatus.OFFER_SENT

    db.commit()
    db.refresh(req)
    return req


@router.get("/{request_id}", response_model=schemas.ServiceRequestOut)
def get_request(request_id: str, db: Session = Depends(get_db)):
    req = db.query(models.ServiceRequest).filter(models.ServiceRequest.id == request_id).first()
    if not req:
        raise HTTPException(status_code=404, detail="Request not found")
    return req

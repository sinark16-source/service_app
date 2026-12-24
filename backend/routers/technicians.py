"""
مسارات تسجيل الحرفيين واختيار الاختصاص.
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
import models
import schemas

router = APIRouter(prefix="/technicians", tags=["Technicians"])


@router.post("/register")
def register_technician(payload: schemas.TechnicianRegister, db: Session = Depends(get_db)):
    """
    تسجيل حرفي جديد مع اختيار اختصاص واحد من:
    plumbing / sewage / electrical / heating / ac / satellite
    """
    user = db.query(models.User).filter(models.User.id == payload.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    existing = db.query(models.TechnicianProfile).filter(
        models.TechnicianProfile.user_id == payload.user_id
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Technician profile already exists")

    # في بعض الدول (requires_license=True) يجب رفض التسجيل بدون رقم ترخيص
    if user.country and user.country.requires_license and not payload.license_number:
        raise HTTPException(
            status_code=422,
            detail="License number is required in this country"
        )

    profile = models.TechnicianProfile(
        user_id=payload.user_id,
        specialty=payload.specialty,
        license_number=payload.license_number,
        service_area=payload.service_area,
        is_verified=False,  # يحتاج موافقة الإدارة
    )
    user.is_technician = True

    db.add(profile)
    db.commit()
    db.refresh(profile)
    return {"message": "Technician registered, pending verification", "profile_id": profile.id}


@router.get("/by-specialty/{specialty}")
def list_by_specialty(specialty: models.Specialty, db: Session = Depends(get_db)):
    techs = db.query(models.TechnicianProfile).filter(
        models.TechnicianProfile.specialty == specialty,
        models.TechnicianProfile.is_verified == True,  # noqa: E712
    ).all()
    return techs

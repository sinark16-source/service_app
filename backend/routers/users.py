
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from passlib.context import CryptContext

from database import get_db
import models
import schemas

router = APIRouter(prefix="/users", tags=["Users"])

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


@router.post("/register")
def register_user(payload: schemas.UserCreate, db: Session = Depends(get_db)):
    # التحقق من وجود البريد الإلكتروني
    existing_user = db.query(models.User).filter(
        models.User.email == payload.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    # التحقق من وجود الدولة
    country = db.query(models.Country).filter(
        models.Country.id == payload.country_id
    ).first()

    if not country:
        raise HTTPException(
            status_code=404,
            detail="Country not found"
        )

    # تشفير كلمة المرور
    hashed_password = pwd_context.hash(payload.password)

    user = models.User(
        full_name=payload.full_name,
        email=payload.email,
        phone=payload.phone,
        hashed_password=hashed_password,
        country_id=payload.country_id,
        preferred_language=payload.preferred_language,
        is_technician=payload.is_technician,
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return {
        "message": "User registered successfully",
        "user_id": user.id,
        "full_name": user.full_name,
        "is_technician": user.is_technician,
    }

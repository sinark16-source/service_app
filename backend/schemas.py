"""
مخططات Pydantic (التحقق من صحة البيانات الداخلة والخارجة عبر الـ API)
"""
from typing import Optional
from datetime import datetime
from pydantic import BaseModel, EmailStr

from models import Specialty, RequestStatus, PaymentMethod


class UserCreate(BaseModel):
    full_name: str
    email: EmailStr
    phone: Optional[str] = None
    password: str
    country_id: str
    preferred_language: str = "ar"
    is_technician: bool = False


class TechnicianRegister(BaseModel):
    user_id: str
    specialty: Specialty
    license_number: Optional[str] = None
    service_area: Optional[str] = None


class ServiceRequestCreate(BaseModel):
    customer_id: str
    specialty: Specialty
    description: Optional[str] = None
    address: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None


class TechnicianOffer(BaseModel):
    """العرض الذي يقدّمه الحرفي: يدخل تكلفة المواد والأجرة"""
    request_id: str
    materials_cost: float
    labor_cost: float
    extra_fees: float = 0.0


class PaymentRequest(BaseModel):
    request_id: str
    payment_method: PaymentMethod


class ServiceRequestOut(BaseModel):
    id: str
    specialty: Specialty
    status: RequestStatus
    address: str
    materials_cost: float
    labor_cost: float
    extra_fees: float
    created_at: datetime

    class Config:
        from_attributes = True

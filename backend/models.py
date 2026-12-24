"""
نماذج قاعدة البيانات الأساسية للمشروع.
"""
import enum
import uuid
from datetime import datetime

from sqlalchemy import (
    Column, String, Float, Boolean, DateTime, ForeignKey, Enum, Text
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from database import Base


def gen_uuid():
    return str(uuid.uuid4())


class Specialty(str, enum.Enum):
    PLUMBING = "plumbing"          # أنابيب المياه
    SEWAGE = "sewage"              # الصرف الصحي
    ELECTRICAL = "electrical"      # كهرباء
    CENTRAL_HEATING = "heating"    # تدفئة مركزية
    AC = "ac"                      # مكيفات
    SATELLITE = "satellite"        # توليف ستلايت


class RequestStatus(str, enum.Enum):
    PENDING = "pending"
    OFFER_SENT = "offer_sent"
    ACCEPTED = "accepted"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class PaymentMethod(str, enum.Enum):
    BANK_TRANSFER = "bank_transfer"
    PAYPAL = "paypal"
    APPLE_PAY = "apple_pay"
    GOOGLE_PAY = "google_pay"
    CARD = "card"


class Country(Base):
    __tablename__ = "countries"

    id = Column(UUID(as_uuid=False), primary_key=True, default=gen_uuid)
    name = Column(String, nullable=False)          # اسم الدولة
    iso_code = Column(String(2), unique=True)       # مثال: SA, EG, US
    currency = Column(String(3), nullable=False)    # مثال: SAR, EGP, USD
    default_language = Column(String(5), nullable=False)  # مثال: ar, en
    vat_rate = Column(Float, default=0.0)            # نسبة الضريبة المحلية
    requires_license = Column(Boolean, default=True) # هل يلزم ترخيص مهني


class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=False), primary_key=True, default=gen_uuid)
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    phone = Column(String, nullable=True)
    hashed_password = Column(String, nullable=False)
    is_technician = Column(Boolean, default=False)
    country_id = Column(UUID(as_uuid=False), ForeignKey("countries.id"))
    preferred_language = Column(String(5), default="ar")
    created_at = Column(DateTime, default=datetime.utcnow)

    country = relationship("Country")
    technician_profile = relationship(
        "TechnicianProfile", back_populates="user", uselist=False
    )


class TechnicianProfile(Base):
    __tablename__ = "technician_profiles"

    id = Column(UUID(as_uuid=False), primary_key=True, default=gen_uuid)
    user_id = Column(UUID(as_uuid=False), ForeignKey("users.id"), unique=True)
    specialty = Column(Enum(Specialty), nullable=False)
    license_number = Column(String, nullable=True)   # رقم الترخيص المهني
    is_verified = Column(Boolean, default=False)      # موثّق من الإدارة
    rating_avg = Column(Float, default=0.0)
    service_area = Column(String, nullable=True)      # منطقة العمل

    user = relationship("User", back_populates="technician_profile")


class ServiceRequest(Base):
    __tablename__ = "service_requests"

    id = Column(UUID(as_uuid=False), primary_key=True, default=gen_uuid)
    customer_id = Column(UUID(as_uuid=False), ForeignKey("users.id"))
    technician_id = Column(UUID(as_uuid=False), ForeignKey("users.id"), nullable=True)
    specialty = Column(Enum(Specialty), nullable=False)
    description = Column(Text, nullable=True)
    address = Column(String, nullable=False)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    status = Column(Enum(RequestStatus), default=RequestStatus.PENDING)

    # التكلفة يُدخلها الحرفي عند تقديم العرض
    materials_cost = Column(Float, default=0.0)
    labor_cost = Column(Float, default=0.0)
    extra_fees = Column(Float, default=0.0)

    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime, nullable=True)

    @property
    def subtotal(self) -> float:
        """إجمالي التكلفة قبل الضريبة والعمولة"""
        return (self.materials_cost or 0) + (self.labor_cost or 0) + (self.extra_fees or 0)


class Invoice(Base):
    __tablename__ = "invoices"

    id = Column(UUID(as_uuid=False), primary_key=True, default=gen_uuid)
    request_id = Column(UUID(as_uuid=False), ForeignKey("service_requests.id"), unique=True)
    invoice_number = Column(String, unique=True, nullable=False)
    subtotal = Column(Float, nullable=False)
    vat_amount = Column(Float, default=0.0)
    platform_commission = Column(Float, nullable=False)  # 1% من قيمة الطلب
    technician_payout = Column(Float, nullable=False)
    total_amount = Column(Float, nullable=False)          # المبلغ المستحق على العميل
    payment_method = Column(Enum(PaymentMethod), nullable=False)
    pdf_path = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

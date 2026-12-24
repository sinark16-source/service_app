"""
إعداد بيئة الاختبار: قاعدة بيانات SQLite مؤقتة في الذاكرة بدلاً من PostgreSQL،
حتى تعمل الاختبارات بسرعة وبدون الحاجة لتشغيل خادم قاعدة بيانات حقيقي.
"""
import sys
import os
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database import Base, get_db
from main import app
import models

SQLALCHEMY_TEST_URL = "sqlite:///:memory:"

engine = create_engine(
    SQLALCHEMY_TEST_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(scope="function", autouse=True)
def setup_database():
    """ينشئ الجداول قبل كل اختبار ويحذفها بعده لعزل كامل بين الاختبارات"""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def db_session():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def sample_country(db_session):
    country = models.Country(
        name="Saudi Arabia", iso_code="SA", currency="SAR",
        default_language="ar", vat_rate=0.15, requires_license=True,
    )
    db_session.add(country)
    db_session.commit()
    db_session.refresh(country)
    return country


@pytest.fixture
def sample_customer(db_session, sample_country):
    user = models.User(
        full_name="Ahmed Ali", email="customer@test.com",
        hashed_password="hashed", country_id=sample_country.id,
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user


@pytest.fixture
def sample_technician(db_session, sample_country):
    user = models.User(
        full_name="Sami Tech", email="tech@test.com",
        hashed_password="hashed", country_id=sample_country.id,
        is_technician=True,
    )
    db_session.add(user)
    db_session.commit()
    db_session.refresh(user)
    return user

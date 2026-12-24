"""
إعداد الاتصال بقاعدة البيانات (PostgreSQL) باستخدام SQLAlchemy.
غيّر DATABASE_URL حسب بيئتك (محلي / سحابي) ولكل دولة تشغيلية يمكن استخدام
قاعدة بيانات منفصلة أو schema منفصل داخل نفس القاعدة.
"""
import os
from dotenv import load_dotenv

load_dotenv()
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is not configured")

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    """Dependency لحقن جلسة قاعدة البيانات في مسارات FastAPI"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

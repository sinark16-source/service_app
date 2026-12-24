"""
نقطة الدخول الرئيسية لتطبيق FastAPI.
تشغيل محلي: uvicorn main:app --reload
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine
import models
from routers import requests as requests_router
from routers import technicians as technicians_router
from routers import users as users_router
from routers import payments as payments_router

# إنشاء الجداول (في الإنتاج يُفضّل استخدام Alembic للـ migrations)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Service Marketplace API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # في الإنتاج: حدد النطاقات المسموحة فقط
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(requests_router.router)
app.include_router(technicians_router.router)
app.include_router(users_router.router)
app.include_router(payments_router.router)


@app.get("/")
def health_check():
    return {"status": "ok", "service": "service-marketplace-api"}

-- ============================================
-- مخطط قاعدة بيانات تطبيق خدمات الصيانة المنزلية
-- PostgreSQL
-- ============================================

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- جدول الدول: كل دولة لها ضريبتها، عملتها، ولغتها الافتراضية
CREATE TABLE countries (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(100) NOT NULL,
    iso_code CHAR(2) UNIQUE NOT NULL,
    currency CHAR(3) NOT NULL,
    default_language VARCHAR(5) NOT NULL,
    vat_rate NUMERIC(5,4) DEFAULT 0.0,
    requires_license BOOLEAN DEFAULT TRUE
);

-- جدول المستخدمين (عملاء وحرفيون)
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    full_name VARCHAR(150) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    phone VARCHAR(30),
    hashed_password TEXT NOT NULL,
    is_technician BOOLEAN DEFAULT FALSE,
    country_id UUID REFERENCES countries(id),
    preferred_language VARCHAR(5) DEFAULT 'ar',
    created_at TIMESTAMP DEFAULT NOW()
);

-- الاختصاصات المتاحة
CREATE TYPE specialty_enum AS ENUM (
    'plumbing', 'sewage', 'electrical', 'heating', 'ac', 'satellite'
);

-- ملف الحرفي المهني
CREATE TABLE technician_profiles (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID UNIQUE REFERENCES users(id) ON DELETE CASCADE,
    specialty specialty_enum NOT NULL,
    license_number VARCHAR(100),
    is_verified BOOLEAN DEFAULT FALSE,
    rating_avg NUMERIC(3,2) DEFAULT 0.0,
    service_area VARCHAR(150)
);

CREATE TYPE request_status_enum AS ENUM (
    'pending', 'offer_sent', 'accepted', 'in_progress', 'completed', 'cancelled'
);

-- طلبات الخدمة
CREATE TABLE service_requests (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    customer_id UUID REFERENCES users(id),
    technician_id UUID REFERENCES users(id),
    specialty specialty_enum NOT NULL,
    description TEXT,
    address VARCHAR(255) NOT NULL,
    latitude DOUBLE PRECISION,
    longitude DOUBLE PRECISION,
    status request_status_enum DEFAULT 'pending',
    materials_cost NUMERIC(12,2) DEFAULT 0.0,
    labor_cost NUMERIC(12,2) DEFAULT 0.0,
    extra_fees NUMERIC(12,2) DEFAULT 0.0,
    created_at TIMESTAMP DEFAULT NOW(),
    completed_at TIMESTAMP
);

CREATE TYPE payment_method_enum AS ENUM (
    'bank_transfer', 'paypal', 'apple_pay', 'google_pay', 'card'
);

-- الفواتير (تُصدر تلقائيًا بعد إتمام كل طلب)
CREATE TABLE invoices (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    request_id UUID UNIQUE REFERENCES service_requests(id),
    invoice_number VARCHAR(50) UNIQUE NOT NULL,
    subtotal NUMERIC(12,2) NOT NULL,
    vat_amount NUMERIC(12,2) DEFAULT 0.0,
    platform_commission NUMERIC(12,2) NOT NULL,  -- 1% من قيمة الطلب
    technician_payout NUMERIC(12,2) NOT NULL,
    total_amount NUMERIC(12,2) NOT NULL,
    payment_method payment_method_enum NOT NULL,
    pdf_path TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- فهارس لتسريع البحث الشائع
CREATE INDEX idx_requests_status ON service_requests(status);
CREATE INDEX idx_requests_specialty ON service_requests(specialty);
CREATE INDEX idx_technician_specialty ON technician_profiles(specialty);
CREATE INDEX idx_users_country ON users(country_id);

-- بيانات أولية تجريبية لبعض الدول
INSERT INTO countries (name, iso_code, currency, default_language, vat_rate, requires_license)
VALUES
  ('Saudi Arabia', 'SA', 'SAR', 'ar', 0.15, TRUE),
  ('Egypt', 'EG', 'EGP', 'ar', 0.14, TRUE),
  ('United States', 'US', 'USD', 'en', 0.00, TRUE),
  ('United Arab Emirates', 'AE', 'AED', 'ar', 0.05, TRUE);

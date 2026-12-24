// طبقة موحّدة للاتصال بالـ Backend (FastAPI)
import axios from "axios";

const API_BASE_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: { "Content-Type": "application/json" },
});

// إنشاء طلب خدمة جديد (عميل)
export const createServiceRequest = (data) => api.post("/requests/", data);

// تسجيل حرفي جديد باختصاص محدد
export const registerTechnician = (data) => api.post("/technicians/register", data);

// جلب الحرفيين حسب الاختصاص
export const getTechniciansBySpecialty = (specialty) =>
  api.get(`/technicians/by-specialty/${specialty}`);

// تقديم عرض سعر من الحرفي (تكلفة مواد + أجرة)
export const submitOffer = (technicianId, data) =>
  api.post(`/requests/offer?technician_id=${technicianId}`, data);

// إتمام الدفع وإصدار الفاتورة
export const checkout = (data) => api.post("/payments/checkout", data);

export default api;

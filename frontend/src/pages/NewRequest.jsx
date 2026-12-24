import React from "react";
import { useState } from "react";
import { createServiceRequest } from "../api";

const SPECIALTIES = [
  { value: "plumbing", label: "أنابيب المياه" },
  { value: "sewage", label: "الصرف الصحي" },
  { value: "electrical", label: "كهرباء" },
  { value: "heating", label: "تدفئة مركزية" },
  { value: "ac", label: "مكيفات" },
  { value: "satellite", label: "توليف ستلايت" },
];

export default function NewRequest() {
  const [form, setForm] = useState({
  customer_id: "706a2502-b63f-4258-b8e7-f436c36a4750",
    specialty: "plumbing",
    description: "",
    address: "",
  });
  const [status, setStatus] = useState(null);

  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const res = await createServiceRequest(form);
      setStatus({ ok: true, message: `تم إنشاء الطلب برقم: ${res.data.id}` });
    } catch (err) {
      setStatus({ ok: false, message: "حدث خطأ أثناء إنشاء الطلب" });
    }
  };

  return (
    <div style={{ maxWidth: 480, margin: "0 auto", padding: 16 }} dir="rtl">
      <h2>طلب خدمة جديد</h2>
      <form onSubmit={handleSubmit}>
        <label>نوع الخدمة</label>
        <select name="specialty" value={form.specialty} onChange={handleChange}>
          {SPECIALTIES.map((s) => (
            <option key={s.value} value={s.value}>{s.label}</option>
          ))}
        </select>

        <label>العنوان</label>
        <input name="address" value={form.address} onChange={handleChange} required />

        <label>وصف المشكلة</label>
        <textarea name="description" value={form.description} onChange={handleChange} />

        <button type="submit">إرسال الطلب</button>
      </form>

      {status && (
        <p style={{ color: status.ok ? "green" : "red" }}>{status.message}</p>
      )}
    </div>
  );
}

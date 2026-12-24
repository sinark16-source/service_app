import React from "react";
import { useState } from "react";
import { registerTechnician } from "../api";

const SPECIALTIES = [
  "plumbing", "sewage", "electrical", "heating", "ac", "satellite",
];

export default function TechnicianRegister() {
  const [form, setForm] = useState({
    user_id: "",
    specialty: "plumbing",
    license_number: "",
    service_area: "",
  });
  const [status, setStatus] = useState(null);

  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      const res = await registerTechnician(form);
      setStatus({ ok: true, message: res.data.message });
    } catch (err) {
      setStatus({
        ok: false,
        message: err.response?.data?.detail || "حدث خطأ أثناء التسجيل",
      });
    }
  };

  return (
    <div style={{ maxWidth: 480, margin: "0 auto", padding: 16 }} dir="rtl">
      <h2>التسجيل كحرفي</h2>
      <form onSubmit={handleSubmit}>
        <label>الاختصاص</label>
        <select name="specialty" value={form.specialty} onChange={handleChange}>
          {SPECIALTIES.map((s) => (
            <option key={s} value={s}>{s}</option>
          ))}
        </select>

        <label>رقم الترخيص المهني (إن وُجد إلزاميًا في دولتك)</label>
        <input name="license_number" value={form.license_number} onChange={handleChange} />

        <label>منطقة العمل</label>
        <input name="service_area" value={form.service_area} onChange={handleChange} />

        <button type="submit">تسجيل</button>
      </form>

      {status && (
        <p style={{ color: status.ok ? "green" : "red" }}>{status.message}</p>
      )}
    </div>
  );
}

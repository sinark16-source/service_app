import React from "react";
import { useState } from "react";
import { submitOffer, checkout } from "../api";

export default function TechnicianDashboard() {
  const [technicianId, setTechnicianId] = useState("");
  const [offer, setOffer] = useState({
    request_id: "",
    materials_cost: 0,
    labor_cost: 0,
    extra_fees: 0,
  });
  const [result, setResult] = useState(null);

  const handleOfferChange = (e) => {
    const { name, value } = e.target;
    setOffer({ ...offer, [name]: name === "request_id" ? value : Number(value) });
  };

  const handleSubmitOffer = async (e) => {
    e.preventDefault();
    const res = await submitOffer(technicianId, offer);
    setResult(res.data);
  };

  const handleCheckout = async () => {
    const res = await checkout({
      request_id: offer.request_id,
      payment_method: "card",
    });
    setResult(res.data);
  };

  return (
    <div style={{ maxWidth: 480, margin: "0 auto", padding: 16 }} dir="rtl">
      <h2>لوحة الحرفي</h2>

      <label>معرّف الحرفي (Technician ID)</label>
      <input value={technicianId} onChange={(e) => setTechnicianId(e.target.value)} />

      <form onSubmit={handleSubmitOffer}>
        <label>رقم الطلب</label>
        <input name="request_id" value={offer.request_id} onChange={handleOfferChange} />

        <label>تكلفة المواد</label>
        <input type="number" name="materials_cost" value={offer.materials_cost} onChange={handleOfferChange} />

        <label>تكلفة الأجرة</label>
        <input type="number" name="labor_cost" value={offer.labor_cost} onChange={handleOfferChange} />

        <label>رسوم إضافية</label>
        <input type="number" name="extra_fees" value={offer.extra_fees} onChange={handleOfferChange} />

        <button type="submit">إرسال العرض</button>
      </form>

      <button onClick={handleCheckout} style={{ marginTop: 12 }}>
        إتمام الدفع وإصدار الفاتورة
      </button>

      {result && (
        <pre style={{ background: "#f4f4f4", padding: 12, marginTop: 12 }}>
          {JSON.stringify(result, null, 2)}
        </pre>
      )}
    </div>
  );
}

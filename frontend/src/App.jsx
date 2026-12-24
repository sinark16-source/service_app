import React from "react";
import { BrowserRouter, Routes, Route, Link } from "react-router-dom";
import NewRequest from "./pages/NewRequest";
import TechnicianRegister from "./pages/TechnicianRegister";
import TechnicianDashboard from "./pages/TechnicianDashboard";

export default function App() {
  return (
    <BrowserRouter>
      <nav style={{ display: "flex", gap: "16px", padding: "16px" }}>
        <Link to="/">طلب خدمة جديد</Link>
        <Link to="/technician/register">تسجيل كحرفي</Link>
        <Link to="/technician/dashboard">لوحة الحرفي</Link>
      </nav>

      <Routes>
        <Route path="/" element={<NewRequest />} />
        <Route path="/technician/register" element={<TechnicianRegister />} />
        <Route path="/technician/dashboard" element={<TechnicianDashboard />} />
      </Routes>
    </BrowserRouter>
  );
}

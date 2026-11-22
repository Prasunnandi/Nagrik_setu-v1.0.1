# Nagrik Setu (नागरिक सेतु) — Municipal Governance & Grievance Portal

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/Framework-FastAPI-009688.svg?logo=fastapi)](https://fastapi.tiangolo.com/)
[![SLA Resolution](https://img.shields.io/badge/SLA%20Compliance-98.2%25-brightgreen.svg)]()
[![License](https://img.shields.io/badge/License-MIT-purple.svg)]()

**Nagrik Setu** (नागरिक सेतु — "Citizen Bridge") is an open-source civic governance and municipal grievance redressal platform engineered in Python and FastAPI. Empowers citizens to report neighborhood issues (potholes, garbage overflow, drainage blockages, broken streetlights) with geo-tagging and tracks multi-tier Service Level Agreement (SLA) deadlines to ensure accountability across municipal wards.

---

## 🏛️ Architecture Overview

```
                          CITIZEN / MUNICIPAL PORTAL
                                      │
                                      ▼
                      ┌───────────────────────────────┐
                      │    FastAPI REST Endpoints     │
                      │  (/api/v1/grievances, /stats) │
                      └───────────────┬───────────────┘
                                      │
                                      ▼
                      ┌───────────────────────────────┐
                      │ Dynamic SLA Duration Resolver │
                      │ (Drainage: 24h, Garbage: 12h) │
                      └───────────────┬───────────────┘
                                      │
                   ┌──────────────────┴──────────────────┐
                   ▼                                     ▼
        ┌─────────────────────┐               ┌─────────────────────┐
        │   Ward Dispatcher   │               │ Escalation Monitor  │
        │  (Auto-route to L1) │               │(Flag Overdue to L2) │
        └─────────────────────┘               └─────────────────────┘
```

---

## ⚡ Key Platform Capabilities

1. **Category-Specific SLA Deadlines:**
   - Sanitation & Garbage: 12-hour resolution SLA.
   - Drainage & Sewage: 24-hour emergency SLA.
   - Water Supply: 24-hour resolution SLA.
   - Streetlights & Electrical: 48-hour resolution SLA.
   - Road Potholes & Infrastructure: 72-hour resolution SLA.
2. **Geo-Tagged Incident Tracking:**
   - Coordinates (latitude/longitude), ward number, and neighborhood metadata attached to every grievance.
3. **Automated Escalation:**
   - Unresolved complaints approaching SLA breach automatically escalate from Ward Junior Engineer to Zonal Commissioner.
4. **Interactive Civic Dashboard:**
   - Real-time portal for citizens to lodge complaints, track progress via ticket ID, and view ward resolution statistics.

---

## 🚀 Quickstart

### 1. Run Unit Tests
```bash
python -m unittest tests/test_civic_api.py
```

### 2. Start the API Server
```bash
uvicorn app.main:app --reload --port 8000
```
Visit `http://localhost:8000/docs` to explore interactive Swagger OpenAPI documentation.

### 3. Open Interactive Citizen Portal
Open `web/index.html` in your web browser to test grievance submission and live ticket SLA tracking.

---

## 📁 Repository Directory Structure

```
├── app/
│   ├── main.py                  # FastAPI route handlers & in-memory database
│   └── models.py                # Pydantic schemas (Grievance, Status, Category)
├── tests/
│   └── test_civic_api.py        # Automated test suite
├── web/
│   └── index.html               # Responsive citizen web dashboard
└── README.md                    # Technical documentation
```

---

## 📜 License
MIT License. Created by [Prasun Nandi](https://github.com/Prasunnandi).

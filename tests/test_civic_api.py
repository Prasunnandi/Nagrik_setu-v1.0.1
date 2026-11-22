import unittest
from app.main import app, GRIEVANCES_DB
from app.models import GrievanceCategory, GrievanceStatus
from fastapi.testclient import TestClient

class TestCivicGovernanceAPI(unittest.TestCase):
    def setUp(self):
        GRIEVANCES_DB.clear()
        self.client = TestClient(app)

    def test_file_grievance_and_sla(self):
        payload = {
            "citizen_name": "Rajesh Kumar",
            "phone_number": "+919876543210",
            "category": "DRAINAGE_SEWAGE",
            "ward_number": 150,
            "location_address": "Main Road, Sector 4, Indiranagar",
            "latitude": 12.9716,
            "longitude": 77.5946,
            "description": "Drainage overflowing onto pedestrian sidewalk",
            "urgency_level": "HIGH"
        }
        res = self.client.post("/api/v1/grievances", json=payload)
        self.assertEqual(res.status_code, 201)
        data = res.json()
        self.assertTrue(data["id"].startswith("NS-150-"))
        self.assertEqual(data["status"], "SUBMITTED")
        # Drainage SLA is 24 hours (86400 seconds)
        sla_duration = data["sla_deadline_timestamp"] - data["created_at_timestamp"]
        self.assertAlmostEqual(sla_duration, 86400.0, delta=10)

    def test_resolve_grievance(self):
        payload = {
            "citizen_name": "Sunita Verma",
            "phone_number": "+919876543211",
            "category": "STREETLIGHTS",
            "ward_number": 88,
            "location_address": "Crossroad 2",
            "latitude": 12.9716,
            "longitude": 77.5946,
            "description": "Streetlight pole flickering",
            "urgency_level": "NORMAL"
        }
        create_res = self.client.post("/api/v1/grievances", json=payload)
        ticket_id = create_res.json()["id"]

        resolve_res = self.client.patch(f"/api/v1/grievances/{ticket_id}/resolve?notes=Bulb+replaced+by+BESCOM")
        self.assertEqual(resolve_res.status_code, 200)
        self.assertEqual(resolve_res.json()["status"], "RESOLVED")

    def test_analytics_summary(self):
        summary_res = self.client.get("/api/v1/analytics/ward-summary")
        self.assertEqual(summary_res.status_code, 200)
        self.assertIn("total_grievances", summary_res.json())

if __name__ == "__main__":
    unittest.main()

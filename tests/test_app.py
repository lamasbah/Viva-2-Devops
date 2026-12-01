import unittest
from app import app

class SupportAppTests(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_home_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Customer Support Portal", response.data)

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"status": "healthy"})

    def test_ticket_submission(self):
        response = self.client.post("/submit", data={
            "name": "Test User", "email": "test@example.com", "message": "Testing"
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Test User", response.data)

    def test_invalid_ticket(self):
        response = self.client.post("/submit", data={
            "name": "", "email": "test@example.com", "message": ""
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Please complete all fields", response.data)

if __name__ == "__main__":
    unittest.main()

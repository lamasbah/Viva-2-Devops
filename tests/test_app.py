
import unittest
from app import app, tickets


class SupportAppTests(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        tickets.clear()
        self.client = app.test_client()

    def create_ticket(self, name, email, message):
        return self.client.post("/submit", data={
            "name": name,
            "email": email,
            "message": message
        }, follow_redirects=True)

    def test_home_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Customer Support Portal", response.data)

    def test_health_endpoint(self):
        response = self.client.get("/health")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json, {"status": "healthy"})

    def test_ticket_submission(self):
        response = self.create_ticket(
            "Test User", "test@example.com", "Testing"
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Test User", response.data)

    def test_invalid_ticket(self):
        response = self.client.post("/submit", data={
            "name": "",
            "email": "test@example.com",
            "message": ""
        })
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Please complete all fields", response.data)

    def test_search_ticket_by_name(self):
        self.create_ticket(
            "Alice Smith", "alice@example.com", "Login problem"
        )
        response = self.client.get("/?search=Alice")
        self.assertIn(b"Alice Smith", response.data)

    def test_search_no_matching_ticket(self):
        self.create_ticket(
            "Alice Smith", "alice@example.com", "Login problem"
        )
        response = self.client.get("/?search=Unknown")
        self.assertIn(b"No matching tickets found", response.data)
        self.assertNotIn(b"Alice Smith", response.data)

    def test_view_all_tickets(self):
        self.create_ticket(
            "Alice Smith", "alice@example.com", "Login problem"
        )
        self.create_ticket(
            "Bob Jones", "bob@example.com", "Payment problem"
        )
        response = self.client.get("/")
        self.assertIn(b"Alice Smith", response.data)
        self.assertIn(b"Bob Jones", response.data)

    def test_mark_ticket_as_resolved(self):
        self.create_ticket(
            "Alice Smith", "alice@example.com", "Login problem"
        )
        response = self.client.post(
            "/resolve/1", follow_redirects=True
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(tickets[0]["status"], "Resolved")
        self.assertIn(b"Resolved", response.data)


if __name__ == "__main__":
    unittest.main()



import unittest
from project.ticket_normalizer import TicketNormalizer


class TestTicketNormalizer(unittest.TestCase):

    # Create a fresh TicketNormalizer object before every test
    def setUp(self):
        self.normalizer = TicketNormalizer()

    # Test whether email and status are normalized correctly
    def test_normalize_ticket(self):
        ticket = {
            "id": 101,
            "email": " CUSTOMER@GMAIL.COM ",
            "status": " OPEN "
        }

        result = self.normalizer.normalize_ticket(ticket)

        expected = {
            "id": 101,
            "email": "customer@gmail.com",
            "status": "open"
        }

        self.assertEqual(result, expected)

    # Test whether an invalid email is detected
    def test_invalid_email(self):
        ticket = {
            "id": 103,
            "email": "invalid-email",
            "status": "open"
        }

        normalized = self.normalizer.normalize_ticket(ticket)
        errors = self.normalizer.validate_ticket(normalized)

        self.assertIn("Invalid email", errors)

    # Test whether an unsupported ticket status is detected
    def test_invalid_status(self):
        ticket = {
            "id": 105,
            "email": "test@gmail.com",
            "status": "unknown"
        }

        normalized = self.normalizer.normalize_ticket(ticket)
        errors = self.normalizer.validate_ticket(normalized)

        self.assertIn("Invalid status", errors)

    # Test whether a missing email is detected
    def test_missing_email(self):
        ticket = {
            "id": 106,
            "email": None,
            "status": "open"
        }

        normalized = self.normalizer.normalize_ticket(ticket)
        errors = self.normalizer.validate_ticket(normalized)

        self.assertIn("Missing email", errors)

    # Test whether a non-string email is rejected
    def test_invalid_email_type(self):
        ticket = {
            "id": 107,
            "email": 12345,
            "status": "open"
        }

        normalized = self.normalizer.normalize_ticket(ticket)
        errors = self.normalizer.validate_ticket(normalized)

        self.assertIn("Email must be a string", errors)


# Run all tests when this file is executed directly
if __name__ == "__main__":
    unittest.main()

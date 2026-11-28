
import json


class TicketNormalizer:

    def __init__(self):
        self.valid_tickets = []
        self.invalid_tickets = []

    # STEP 1: Read JSON data safely
    def read_tickets(self):
        try:
            with open("project/tickets.json", "r") as file:
                tickets = json.load(file)

            if not isinstance(tickets, list):
                raise ValueError("JSON data must be a list")

            return tickets

        except FileNotFoundError:
            print("Error: tickets.json file not found")

        except json.JSONDecodeError:
            print("Error: Invalid JSON format")

        except OSError as error:
            print("File error:", error)

        except ValueError as error:
            print("Data error:", error)

        return None

    # STEP 2: Normalize ticket
    def normalize_ticket(self, ticket):

        normalized = {
            "id": ticket.get("id"),
            "email": ticket.get("email"),
            "status": ticket.get("status")
        }

        if isinstance(normalized["email"], str):
            normalized["email"] = normalized["email"].strip().lower()

        if isinstance(normalized["status"], str):
            normalized["status"] = normalized["status"].strip().lower()

        return normalized

    # STEP 3: Validate ticket
    def validate_ticket(self, ticket):

        errors = []

        if ticket["id"] is None:
            errors.append("Missing ticket ID")

        elif isinstance(ticket["id"], bool) or not isinstance(ticket["id"], int):
            errors.append("Ticket ID must be an integer")

        if ticket["email"] is None:
            errors.append("Missing email")

        elif not isinstance(ticket["email"], str):
            errors.append("Email must be a string")

        elif "@" not in ticket["email"] or "." not in ticket["email"]:
            errors.append("Invalid email")

        if ticket["status"] is None:
            errors.append("Missing status")

        elif not isinstance(ticket["status"], str):
            errors.append("Status must be a string")

        elif ticket["status"] not in ["open", "closed", "pending"]:
            errors.append("Invalid status")

        return errors

    # STEP 4: Export tickets
    def export_tickets(self):

        with open("project/valid_tickets.json", "w") as file:
            json.dump(self.valid_tickets, file, indent=4)

        with open("project/dead_letter_tickets.json", "w") as file:
            json.dump(self.invalid_tickets, file, indent=4)

        print("Tickets exported successfully!")

    # STEP 5: Process all tickets
    def process_tickets(self):

        tickets = self.read_tickets()

        if tickets is None:
            return

        for ticket in tickets:

            if not isinstance(ticket, dict):
                self.invalid_tickets.append({
                    "original_data": ticket,
                    "errors": ["Ticket must be a dictionary"]
                })
                continue

            normalized = self.normalize_ticket(ticket)
            errors = self.validate_ticket(normalized)

            if len(errors) == 0:
                self.valid_tickets.append(normalized)

            else:
                normalized["errors"] = errors
                self.invalid_tickets.append(normalized)

        print("Total tickets:", len(tickets))
        print("Valid tickets:", self.valid_tickets)
        print("Invalid tickets:", self.invalid_tickets)
        print("Valid count:", len(self.valid_tickets))
        print("Invalid count:", len(self.invalid_tickets))

        self.export_tickets()

    # STEP 6: Run application
    def run(self):
        self.process_tickets()


if __name__ == "__main__":
    normalizer = TicketNormalizer()
    normalizer.run()

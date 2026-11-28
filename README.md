# FDE Code to Cloud

A practical learning repository documenting my journey toward becoming a Forward Deployed Engineer (FDE).

## Project 1: Ticket Normalizer

A Python application that reads ticket data from a JSON file, normalizes and validates records, separates valid and invalid tickets, and exports the results.

### Features

- Read ticket data from JSON files
- Normalize email addresses and ticket statuses
- Validate ticket ID, email, and status
- Handle invalid records and exceptions
- Separate valid and invalid tickets
- Export processed data into JSON files
- Object-Oriented Programming using Python classes
- Unit testing using Python `unittest`

### Project Structure

```text
fde-code-to-cloud/
│
├── project/
│   ├── tickets.json
│   ├── ticket_normalizer.py
│   ├── valid_tickets.json
│   └── dead_letter_tickets.json
│
├── tests/
│   └── test_ticket_normalizer.py
│
├── drills/
│   ├── oop_demo.py
│   └── day2_api_client.py
│
├── README.md
└── .gitignore
```

### Requirements

- Python 3
- No external packages required for Project 1

### Run the Project

```bash
python project/ticket_normalizer.py
```

### Run Unit Tests

```bash
python -m unittest discover -s tests -v
```

### Expected Results

- Total tickets: 5
- Valid tickets: 3
- Invalid tickets: 2
- Exported JSON files successfully

### Concepts Practiced

- Python fundamentals
- Functions and OOP
- Lists and dictionaries
- JSON handling
- Exception handling
- Data validation
- Unit testing

## Learning Goals

Build practical software engineering skills through hands-on projects involving Python, APIs, backend development, databases, AI, Docker, and cloud deployment.
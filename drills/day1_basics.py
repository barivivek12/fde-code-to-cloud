
import json

with open("project/tickets.json", "r") as file:
    tickets = json.load(file)

print(tickets)
print(tickets[0]["email"])

import json
def read_tickets():
    with open("project/tickets.json", "r") as file:
        tickets = json.load(file)   
     
    return tickets

tickets = read_tickets()
print("Total tickets:", len(tickets))


ticket = {
    "id" : 101,
    "email" : "customer@gmail.com",
    # "status" : "open",
    "priority" : 2,
}

print(ticket["email"])
# print(ticket["status"])
print(ticket["id"])

ticket = {
    "id" : 102,
    "email" : "USER@GMAIL.COM",
    # "status" : "open"

}
print(ticket["id"])
# ticket["status"] = "closed"
ticket["priority"] = "high"
ticket["email"] = ticket["email"].strip().lower()
print(ticket)

ticket = {
    "id" : 103,
    "email" : "user@gmail.com",
}
print(ticket["status"])
status = ticket.get("status", "pending")
print(status)

ticket = {

    "id" : 104,
    "email" : "admin@gmail.com",
    "status" : "open"
}
print(ticket.get("id", 0))
# print(ticket.get("status", "pending"))
print(ticket.get("priority", "normal"))
print(ticket.get("customer", "unknown"))

tickets = [101, 102, 103, 104]
print(tickets)
print(tickets[0])
print(tickets[1])

tickets = [201, 202, 203, 204, 205]

tickets.append(206)

tickets.remove(202)
print(tickets)
print(tickets[0])
print(len(tickets))
for ticket in  tickets:
    print(ticket)
#  normal approach
result = []
for ticket in tickets:
    if ticket > 202:
        result.append(ticket)
print(result)

#  list compreshion approach
result = [ticket for ticket in tickets if ticket  >  202]
print(result)

ticket_ids = [101, 102, 103, 104, 105, 106]
result  = [ticket for ticket in ticket_ids if ticket % 2 ==0]
print(result)

ticket_ids = [101, 102, 102, 103, 103, 104]
unique_tickets = set(ticket_ids)
print(unique_tickets)

emails = {
    "a@gmail.com",
    "b@gmail.com",
    "a@gmail.com",
    "c@gmail.com",
    "b@gmail.com"
}
unique_emails = set(emails)
print(unique_emails)
print(len(emails))

status = "pending"
if status == "open":
    print("Ticket is active")
elif status == "closed":
    print("Ticket is completed")
else:
    print("Unknown ticket status")


def check_ticket(status):
    if status == "open":
        print("Ticket is active")
    elif status == "closed":
        print("Ticket is completed")
    else:
        print("Unknown ticket status")


check_ticket("open")
check_ticket("closed")
check_ticket("pending")

def clean_email(email):
    print(email.strip().lower())
 
clean_email(" USER@GMAIL.COM ")

def clean_ticket_status(status):
 cleaned_status = status.strip().lower()
 return cleaned_status

status = clean_ticket_status(" OPEN ")
print(status)

def clean_customer_email(email):
   cleaned_email = email.strip().lower()
   return cleaned_email
email = clean_customer_email(" ADMIN@GMAIL.COM ")
print(email)
email = clean_customer_email(" USER@YAHOO.COM  ")

print(email)
#  type hints
def calculate_total(price: float, quantity: int) -> float:
    total = price * quantity
    return total
print(calculate_total(100,3))
print(calculate_total(250,2))

ticket_id = "ABC123"
try:
    ticket_id = int(ticket_id)
    print("valid tickets ID:", ticket_id)
except ValueError:
    print("Invalid ticket ID")    

def safe_divide(a : float, b : float) -> float | str:
    try:
        result = a / b
        return result
    except ZeroDivisionError:
        return "Cannot divide by zero"
print(safe_divide(10,2))
print(safe_divide(10,0))    
        

    

 

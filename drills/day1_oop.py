class Customer:
    pass
customer1 = Customer()
customer2 = Customer()

print(type(customer1))
print(type(customer2))

class Customer:
    def __init__(self,name,email):
        self.name = name
        self.email = email

customer1 = Customer("Vivek", "vivek@gmail.com")
customer2 = Customer("Ranaveer", "ranaveer@gmail.com")
print(customer1.name)
print(customer1.email)

print(customer2.name)
print(customer2.email)
#  methos inside class
class Ticket:
    def __init__(self,ticket_id, email, status):
        self.ticket_id = ticket_id
        self.email = email
        self.status = status

    def display_ticket(self):
        print(f"Ticket ID: {self.ticket_id}")
        print(f"email: {self.email}")
        print(f"Status: {self.status}")

    def update_status(self, new_status):
     self.status = new_status   

    def is_open(self):
        return self.status == "open"
ticket1 = Ticket("ticket101", "user@gmail.com", "open")
ticket2 = Ticket("ticket102", "admin@gmail.com", "closed")

print(ticket1.is_open())
print(ticket2.is_open())

ticket1.update_status("closed")


# # Call methods
ticket1.display_ticket()

print("----------------")

ticket2.display_ticket()
print(ticket1.ticket_id)
print(ticket1.email)    
print(ticket1.status)

print(ticket2.ticket_id)
print(ticket2.email)
print(ticket2.status)



ticket1.display_ticket()
ticket2.display_ticket()

#  encasulation
class Ticket:
    def __init__(self, ticket_id, status):
        self.ticket_id = ticket_id
        self.__status = status  # private attribue
    def get_status(self):
        return self.__status
    def set_status(self, new_status):
        self.__status = new_status
ticket1 = Ticket(101, "open")
print(ticket1.get_status())
ticket1.set_status("closed")
print(ticket1.get_status())               
# inhjeratance
class User:
    def __init__(self, name):
        self.name = name
    def display_name(self):
        print(self.name)  
class Customer(User):
    def buy_product(self):
        print("Customer purchased a product")
customer = Customer("Vivek")

customer.display_name()
customer.buy_product()      
# polymorphsim
class EmailNotification:
    def send(self):
        print("sending email notifications")
class SMSNotification:
    def send(self):
        print("sending SMS notifications")
notifications = [EmailNotification(), SMSNotification()]       
for notification in notifications:
    notification.senf()

 # abstarction  
from abc import ABC, absractmethod
class Notification(ABC):
     @abstractmethod
    def send(self):
        pass
class EmailNotification(Notification):
    def send(self):
        print("sending email notifications")
email = EmailNotification()
email.send()            
# classs method

class Ticket:
    company = "Xebia"

    @classmethod
    def get_company(cls):
        return cls.company


print(Ticket.get_company())
#  static method

class Ticket:
    @staticmethod
    def validate_email(email):
        return "@" in email


print(Ticket.validate_email("user@gmail.com"))
print(Ticket.validate_email("invalid-email"))

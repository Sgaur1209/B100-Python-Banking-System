# Handles customer registration and management.
from customer import Customer


class Bank:
    def __init__(self, name):
        self.name = name
        self.customers = {}

    def add_customer(self, name):
        if name in self.customers:
            return False

        self.customers[name] = Customer(name)
        return True

    def get_customer(self, name):
        return self.customers.get(name)

    def display_customers(self):
        if not self.customers:
            print("No customers found")
        else:
            for name in self.customers:
                print(name)

    def count_customers(self):
        return len(self.customers)
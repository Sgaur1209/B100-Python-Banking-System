# Manages customer information and associated accounts.
from account import Account


class Customer:
    def __init__(self, name):
        self.name = name
        self.account = Account()

    def get_name(self):
        return self.name

    def update_name(self, new_name):
        self.name = new_name

    def get_account(self):
        return self.account

    def display_details(self):
        print("Customer name:", self.name)
        print("Balance:", self.account.check_balance())
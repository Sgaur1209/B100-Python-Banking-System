# Defines banking transactions and their attributes.
class Transaction:
    """Represents a banking transaction."""

    def __init__(self, transaction_type, amount):
        self.transaction_type = transaction_type
        self.amount = amount

    def get_type(self):
        return self.transaction_type

    def get_amount(self):
        return self.amount

    def display_transaction(self):
        print(self.transaction_type, self.amount)

    def update_amount(self, new_amount):
        if new_amount > 0:
            self.amount = new_amount
            return True
        return False
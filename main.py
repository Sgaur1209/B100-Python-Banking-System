# Provides the main banking menu and user interaction.
from bank import Bank
from transaction import Transaction
from storage import save_transaction, view_transactions
from decimal import Decimal, InvalidOperation

bank = Bank("Global Bank")

while True:
    print("\n===== BANKING MANAGEMENT SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. View Customers")
    print("6. View Transactions")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter customer name: ").strip()

        if name and bank.add_customer(name):
            print("Account created successfully")
        else:
            print("Invalid name or customer already exists")

    elif choice in ["2", "3", "4"]:
        name = input("Enter customer name: ").strip()
        customer = bank.get_customer(name)

        if customer is None:
            print("Customer not found")
            continue

        if choice == "4":
            print("Current balance:", customer.account.check_balance())
            continue

        try:
            amount = Decimal(input("Enter amount: "))

            if not amount.is_finite() or amount <= 0:
                print("Invalid amount")
                continue

            if choice == "2":
                if customer.account.deposit(amount):
                    transaction = Transaction("Deposit", amount)
                    save_transaction(name, "Deposit", amount)
                    transaction.display_transaction()
                    print("Deposit successful")

            elif choice == "3":
                if customer.account.withdraw(amount):
                    transaction = Transaction("Withdrawal", amount)
                    save_transaction(name, "Withdrawal", amount)
                    transaction.display_transaction()
                    print("Withdrawal successful")
                else:
                    print("Insufficient balance")

        except InvalidOperation:
            print("Please enter a valid amount")

    elif choice == "5":
        bank.display_customers()

    elif choice == "6":
        view_transactions()

    elif choice == "7":
        print("Thank you for using our banking system")
        break

    else:
        print("Invalid choice")

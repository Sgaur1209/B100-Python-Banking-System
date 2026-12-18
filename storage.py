# Saves and retrieves transaction records using CSV.
import csv

FILE = "transactions.csv"


def save_transaction(name, transaction_type, amount):
    with open(FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, transaction_type, amount])


def view_transactions():
    try:
        with open(FILE, "r") as file:
            reader = csv.reader(file)
            for row in reader:
                print(" | ".join(row))
    except FileNotFoundError:
        print("No transactions found")
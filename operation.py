import data

def check_balance():
    print(f"Current Balance: ₹{data.balance}")

def deposit(amount):
    data.balance += amount
    data.transactions.append(f"Deposited ₹{amount}")
    print("Amount Deposited Successfully")

def withdraw(amount):
    if amount > data.balance:
        print("Insufficient Balance")
    else:
        data.balance -= amount
        data.transactions.append(f"Withdrew ₹{amount}")
        print("Please collect your cash")

def show_statement():
    print("\nTransaction History:")
    if not data.transactions:
        print("No transactions yet")
    else:
        for t in data.transactions:
            print("-", t)
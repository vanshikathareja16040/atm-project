import operation

while True:
    print("\n===== ATM MENU =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Statement")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        operation.check_balance()

    elif choice == "2":
        amt = int(input("Enter amount: "))
        operation.deposit(amt)

    elif choice == "3":
        amt = int(input("Enter amount: "))
        operation.withdraw(amt)

    elif choice == "4":
        operation.show_statement()

    elif choice == "5":
        print("Thank you for using ATM")
        break

    else:
        print("Invalid choice")
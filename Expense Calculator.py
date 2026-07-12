Expense = []
expense_amount = []
while True:

    print("-"*22)
    print("""
    1. Add Expense
    2. Show Expenses
    3. Show Total Expense
    4. Exit""")
    print("-"*22)
    try:

        user = int(input("Chose your option: "))
        if user == 1:
            ex = input("Enter Your Expense name: ")
            ex1 = int(input("Enter Amount: "))
            ex3 = f"Expense name: {ex}\nAmount: {ex1} USD"
            print("-"*22)
            print(ex3)
            Expense.append(ex3)
            expense_amount.append(ex1)
            print("Your Expense Added Succesfully")
        elif user == 2:
            if Expense == []:
                print("You don't have any Expense")
            else:
                for i in Expense:
                    print(i)
        elif user == 3:
            if expense_amount == []:
                print("You don't have any Expense")
            else:
                print(f"Your Total Expenses is {sum(expense_amount)} USD")
        elif user == 4:
            print("Thank you Sir/Madam..")
            break
        else:
            print("Please chose right option..")
            continue
    except ValueError:
        print("Please chose right option..")
        continue


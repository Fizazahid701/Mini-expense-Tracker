

# Expense Tracker Mini project

expense = [] #list of all expenes
print("Welcome to the expense tracker")

while True:
    print("=========Menu==========")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Expense")
    print("4. Exit")

    choice = int(input("Enter Your Choice: "))

    if(choice == 1):
        date = input("Enter date: ")
        category =input("Enter category (ex: food,shopping,travel etc): ")
        discription = input("Enter a short discription: ")
        amount = float(input("Enter amount: "))
    
        expenses = {
            "date" : date,
            "category" : category,
            "description" : discription,
            "amount" : amount
        }

        expense.append(expenses)
        print(" \n expense is added successfully...!")

    
    if(choice ==2):
        if(len(expense) == 0):
            print("No expense added")
        else:
            print("Your expense are: ")
            count = 1
            for eachitem in expense:
                print(f"Expense No {count} -> {eachitem["date"]} , {eachitem["category"]}, {eachitem["description"]}, {eachitem["amount"]} " )
                count = count + 1

    if(choice == 3):
        total = 0
        for eachitem in expense:
            total = total + eachitem["amount"]
            print("\n Total Amount : ", total)

    if(choice == 4):
        print("Thanks for using Expense Tracker ")
        break

    else:
        print("Invalid choice! Enter a valid number")
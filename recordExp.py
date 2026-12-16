import json

def collect_expenses():

    while True:
        try:
            ex = int(input("How many expenses do you want to enter?\n"))
        except ValueError:
            print("Invalid amount. Try again")
            continue
        
        if(ex<0):
            print("Amount must be positive. Try again.")
        else:
            break  
    
    expenses = []
    
    for i in range(ex):
        name = input("Expense name: ")

        while True:
            try:
                amount = float(input("Enter amount: "))
            except ValueError:
                print("Invalid amount. Try again")
                continue
            
            if(amount<0):
                print("Amount must be positive. Try again.")
            elif(amount>0):
                break
            else:
                print("Amount cannot be zero")

        category = input("Enter Category type: ")


        data = {
            "Name": name,
            "Amount": amount,
            "Category": category,
        }
        print()
        expenses.append(data)
      
    return expenses

def display_expenses(expenses):
    print()
    print("----Expense Recorded----")
    print()

    for i in range(len(expenses)):
        for key, value in expenses[i].items():
            print(f"{key}: {value}")
        print()
 
def save_expenses(expenses):
    with open("expenses.json","w") as file:
        json.dump(expenses, file, indent=4)

def load_expenses():
    try:
        with open("expenses.json","r") as file:
            app = json.load(file)
        return app
    except FileNotFoundError:
        print("The file doesnt exist.")
        return []
    except json.JSONDecodeError:
        print("Error: The expense file contains invalid JSON.")
        print("Please repair the file before continuing.")
        raise SystemExit(1)


def expense_summary(expenses):
    print("----Expense Summary----")
    print()

    total = 0

    if not expenses:
        print("The list is empty.")
    
    else:
        max_amount = expenses[0]["Amount"]
        cat = expenses[0]["Category"]

        for expense in expenses:
            total += expense["Amount"]
            if max_amount<expense["Amount"]:
                max_amount=expense["Amount"]
                cat=expense["Category"]
        average = total/len(expenses)
    
        print(f"Total spent: {total:.2f}")
        print(f"Average: {average:.2f}")
        print(f"Most Expensive: {cat} ${max_amount:.2f}")




old_expenses = load_expenses()
new_expenses = collect_expenses()

expenses = old_expenses + new_expenses
display_expenses(expenses)
expense_summary(expenses)
save_expenses(expenses)


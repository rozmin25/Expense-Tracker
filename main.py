from datetime import date
class ExpenseTracker:
    def __init__(self,expenses,budget):
        self.expenses=expenses
        self.budget=budget
    def show_expense(self):
        print("YOUR EXPENSES :")
        print("-----------------------")
        for expense in self.expenses:
            print(f'EXPENSE\n{expense["date"]} {expense["category"]} : {expense["amount"]}')
        print("-----------------------")
    def delete_expense(self):
        self.show_expense()
        found=False
        try:
            exp=int(input("Which category index you want to delete?(number) :"))
            for index,expense in enumerate(self.expenses,start=1):
                if index==exp:
                    found=True
                    self.expenses.pop(index-1)
                    print("Expense deleted")
                    break
            self.show_expense()
            if found==False:
                print("Category not found!")
        except ValueError:
            print("ERROR! Please add expense number")
    def change_budget(self):
        print("1.change my budget")
        print("2.Keep existing budget")
        try:
            choice=int(input("Enter choice:"))
            if choice==1:
                new_budget = int(input("Enter new budget:"))
                if new_budget > 0:
                    self.budget = new_budget
                    print("New budget:", self.budget)
                else:
                    print("Budget must be greater than 0!")
            elif choice==2:
                print("Your existing budget :",self.budget)
            else:
                print("Please enter choice 1 or 2!")
        except ValueError:
            print("ERROR! Please enter correct number of choice")
    def total(self):
        return sum(expense['amount']for expense in self.expenses)
    def budget_status(self):
        remaining=self.budget-self.total()
        if remaining>=0:
            print("You are within your buget!")
            print("Remaining : ",remaining)
        else:
            print("You have exceeded your budget by : ",abs(remaining))
    def edit_expenses(self):
        self.show_expense()
        found=False
        try:
            edit_exp=int(input("Which expense number you want to edit? :"))
            for index,expense in enumerate(self.expenses,start=1):
                if index==edit_exp:
                    found=True
                    new_amount=int(input("Enter new amount :"))
                    if new_amount>0:
                        expense["amount"]=new_amount
                        print("--Edited Expense List--")
                        self.show_expense()
                        break
                    else:
                        print("Enter positive amount!")
            if found==False:
                print("Enter valid category!")
        except ValueError:
            print("ERROR! Please enter number in expense number or new amount")     
    def monthly_summary(self):
        try:
            month=int(input("Enter month(1-12) : "))
            if 1<=month<=12:
                monthly_total=0
                for expense in self.expenses:
                    if expense['date'].month==month:
                        monthly_total+=expense["amount"]

                print("MONTHLY SUMMARY :",monthly_total)
            else:
                print("Enter month between 1-12")
        except ValueError:
            print("ERROR! please valid input")
expenses=[]
budget=5000
v1=ExpenseTracker(expenses,budget)
while True:
    print("----WELCOME TO EXPENSE TRACKER----")
    print("1.Add Expense")
    print("2.View Expense")
    print("3.Delete Expense")
    print("4.View total Spending")
    print("5.Change Budget")
    print("6.Check budget status")
    print("7.Edit Expenses")
    print("8.Monthly Summary")
    print("9.Exit")
    try:
        choice=int(input("Enter your choice : "))
        match choice:
            case 1:
                today=date.today()
                category=input("Enter expense category:")
                try:
                    amount=int(input("Enter yout expense:"))
                    if amount>0:
                        v1.expenses.append({"category":category,"amount":amount,"date":today})
                    else:
                        print("Amount must be greater than 0!")
                except ValueError:
                    print("Enter valid amount!")
            case 2:
                v1.show_expense()
            case 3:
                v1.delete_expense()
            case 4:
                print("TOTAL :",v1.total())
            case 5:
                v1.change_budget()
            case 6:
                v1.budget_status()
            case 7:
                v1.edit_expenses()
            case 8:
                v1.monthly_summary()
            case 9:
                print("Thank you for using Expense Tracker")
                break
            case _:
                print("Please enter valid choice!")
    except ValueError:
        print("ERROR! add valid number of choice")

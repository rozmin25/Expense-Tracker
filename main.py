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
        exp=int(input("Which category index you want to delete?(number) :"))
        for index,expense in enumerate(self.expenses,start=1):
            if index==exp:
                found=True
                self.expenses.pop(index-1)
                print("Expense deleted")
        if found==False:
            print("Category not found!")
    def change_budget(self):
        print("1.change my budget")
        print("2.Keep existing budget")
        choice=input("Enter choice:")
        if choice=='1':
            self.budget=int(input("Enter new budget:"))
            print("New budget :",self.budget)
        elif choice=='2':
            print("Your existing budget :",self.budget)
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
        edit_exp=int(input("Which expense number you want to edit? :"))
        for index,expense in enumerate(self.expenses,start=1):
            if index==edit_exp:
                new_amount=int(input("Enter new amount :"))
                if new_amount>0:
                    expense["amount"]=new_amount
                    print("--Edited Expense List--")
                    self.show_expense()
                    found=True
                    break
                else:
                    print("Enter positive amount!")
        if found==False:
            print("Enter valid category!")     
    def monthly_summary(self):
        month=int(input("Enter month(1-12) : "))
        monthly_total=0
        for expense in self.expenses:
            if expense['date'].month==month:
                monthly_total+=expense["amount"]

        print("MONTHLY SUMMARY :",monthly_total)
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
    choice=input("Enter your choice : ")
    if choice=='1':
        today=date.today()
        category=input("Enter expense category:")
        amount=int(input("Enter yout expense:"))
        if amount>0:
            v1.expenses.append({"category":category,"amount":amount,"date":today})
        else:
            print("Enter valid amount!")
    elif choice=='2':
        v1.show_expense()
    elif choice=='3':
        v1.delete_expense()
        v1.show_expense()
    elif choice=='4':
        print("TOTAL :",v1.total())
    elif choice=='5':
        v1.change_budget()
    elif choice=='6':
        v1.budget_status()
    elif choice=='7':
        v1.edit_expenses()
    elif choice=='8':
        v1.monthly_summary()
    elif choice=='9':
        print("Thank you for using Expense Tracker")
        break
    else:
        print("Please enter valid choice!")

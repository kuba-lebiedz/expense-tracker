import json
from datetime import datetime

class Expense:
    def __init__(self, amount, category, description, date=None):
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date or datetime.today().strftime("%Y-%m-%d")
    
    def to_dict(self):
        data = {'amount': self.amount,
                'category': self.category,
                'description': self.description,
                'date': self.date
                }
        return data
    
    @classmethod
    def from_dict(cls, data):
        return cls(data['amount'], data['category'], data['description'], data['date'])
    
class ExpenseTracker:
    def __init__(self, filepath="expenses.json"):
        self.filepath = filepath
        self.expenses = []
    
    def load(self):
        try:
            with open(self.filepath, "r", encoding='utf-8') as f:
                self.expenses = [Expense.from_dict(dictionary) for dictionary in json.load(f)]
        except FileNotFoundError:
            self.expenses = []
        except UnicodeDecodeError as e:
            print(f'Error: {e}')
            self.expenses = []
    
    def save(self):
        try:
            with open(self.filepath, "w", encoding='utf-8') as f:
                data = [expense.to_dict() for expense in self.expenses]
                json.dump(data,f)
        except (PermissionError, OSError) as e:
            print(f'Error: {e}')

    def add_expense(self, amount, category, description):
        if amount <0:
            raise ValueError('Amount must be positive!')
        self.expenses.append(Expense(amount, category, description))
        self.save()
    
    def remove_expense(self, index):
        try:
            self.expenses.pop(index - 1)
            self.save()
        except IndexError:
            print('Error: expense with this index does not exist!')

    def filter_by_category(self, category):
        return [expense for expense in self.expenses if expense.category == category]
         
    def filter_by_month(self, year, month):
        return [expense for expense in self.expenses if expense.date[:7] == f'{year}-{str(month).zfill(2)}']

    def expense_by_category(self):
        exp_by_cat = {}
        for expense in self.expenses:
            if expense.category in exp_by_cat.keys():
                exp_by_cat[expense.category] += expense.amount
            else:
                exp_by_cat[expense.category] = expense.amount
        top = sorted(exp_by_cat, key=lambda category: exp_by_cat[category], reverse=True)
        return {category: exp_by_cat[category] for category in top}

    def generate_report(self):
        if not self.expenses:
            raise ValueError('No expenses!')
        sum_of_expenses = sum(expense.amount for expense in self.expenses)
        number_of_expenses = len(self.expenses)
        expenses_by_category = self.expense_by_category()
        title = '==============================' + '\n' + 'EXPENSE REPORT'.center(30) + '\n' + '=============================='
        body1 = '\n' + f'Total expenses:{sum_of_expenses:>10.2f} zł' + '\n' + f'Number of expenses:{number_of_expenses:>9}' + '\n' + f'Average expense:{(sum_of_expenses / number_of_expenses):>10.2f} zł' + '\n'
        body2 = '\n' + '--- By category ---' + '\n' + '\n'.join(f'  {category.ljust(15)}:{expenses_by_category[category]:>8.2f} zł' for category in expenses_by_category) + '\n'
        body3 = '\n' + '--- Top 3 expenses ---' + '\n' + '\n'.join(f'  {index + 1}. {expense.category[:12].ljust(12)}- {expense.description[:23].ljust(23)}{expense.amount:>.2f} zł  ({expense.date})'for index, expense in enumerate(sorted(self.expenses, key=lambda expense: expense.amount, reverse=True)[:3]))
        bottom_line = '\n' + '=============================='
        print(title + body1 + body2 + body3 + bottom_line)

tracker = ExpenseTracker()
tracker.load()

while True:
    print("\n1. Add expense")
    print("2. Remove expense")
    print("3. Filter by category")
    print("4. Filter by month")
    print("5. Report")
    print("6. Exit")

    choice = input('\nChoose option: ')
    if choice == '1':
        print('Choosen: Add expense')
        try:    
            amount = float(input('Enter the amount: '))
        except ValueError:
            print('Amount should be a number!')
        else:
            category = str(input('Enter name of category: '))
            description = str(input('Enter description: '))
            tracker.add_expense(amount,category, description)
            print('Added expense succesfully!')
    elif choice == '2':
        print('Choosen: Remove expense')
        for index, expense in enumerate(tracker.expenses, 1):
            print(f'{index}. {expense.category} - {expense.description} - {expense.amount:.2f} zł')
        try:
            index = int(input('Which expense you want to delete?'))
        except ValueError:
            print('Index should be a number!')
        else:
            tracker.remove_expense(index)
            print('Removed expense succesfully!')
    elif choice == '3':
        print('Choosen: Filter by category')
        categories = list(tracker.expense_by_category().keys())
        print(f'Available categories: {', '.join(categories)}')
        category = input('Choose category:')
        result = tracker.filter_by_category(category)
        if not result:
            print('No expenses in this category!')
        else:
            for expense in result:
                print(f'  {expense.category} - {expense.description} - {expense.amount:.2f} zł  ({expense.date})')
    elif choice == '4':
        print('Choosen: Filter by month')
        try:    
            year = int(input('Enter year in format yyyy: '))
            month = int(input('Enter number of month: '))
        except ValueError:
            print('Year and month should be a number!')
        else:
            result = tracker.filter_by_month(year, month)
            if not result:
                print('No expenses in this month!')
            else:
                for expense in result:
                    print(f'  {expense.category} - {expense.description} - {expense.amount:.2f} zł  ({expense.date})')
    elif choice == '5':
        print('Choosen: Report')
        try:    
            tracker.generate_report()
        except ValueError as e:
            print(e)
    elif choice == '6':
        break
    else:
        try:
            int(choice)
        except ValueError:
            print('Option should be a number!')
        else:
            print(f'No option under {choice} number')
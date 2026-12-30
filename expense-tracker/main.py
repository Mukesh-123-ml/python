# my expense tracker
Categories = ('Food', 'Fun', 'Travel', 'Other')
total = 0
expense = []
spent = {}
budget = 800
while True:
    item = input('Enter the item Name: ').strip().title()
    if item == 'Done':
        break   
    if item == '':
        continue
    price = float(input('Enter the price: '))
    total += price
    category = input('Enter the category: ').strip().title()
    if category not in Categories:
        category = 'Other'
    spent[category] = spent.get(category, 0) + price
    expenses = {"item": item, "amount": price, "category": category}
    expense.append(expenses)
    print(f'\n{item} {price:.2f} {category}')
    if total > budget:
        print('\nover budget\n')
    elif total >= budget * 0.8:
        print('\nclose to budget\n')
    else:
        print('\nwithin budget\n')
print(f'\n{"-"*20} Expense Tracker {"-"*20}')
for expense in expense:
    print(f'{expense["item"]:<9} {expense["amount"]:.2f} {expense["category"]}')
print(f'Total     : {total:.2f}')
if expense:
    print(f"Average   : {(total/len(expense)):.2f}")
    print("---category wise expense---")
    for category, amount in spent.items():
        print(f'{category:<10} : {amount:.2f}')




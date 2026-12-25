total = 0
amount = []
budget = 800

while True:
    item = input('Enter the item Name: ').strip().title()
    if item == 'Done':
        break

    if item == '':
        continue

    price = float(input('Enter the price: '))

    total += price
    amount.append(price)
    print(f'{item:<10} {price}')

    if total > budget:
        print('over budget')
    elif total >= budget * 0.8:
        print('close to budget')

print(f'Total     : {total:.2f}')
if amount:
    print(f"Biggest   : {max(amount):.2f}")
    print(f"Average   : {(total/len(amount)):.2f}")

    





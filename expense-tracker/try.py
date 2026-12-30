# pairs = [("Lunch", 150), ("Dinner", 200), ("Snacks", 50), ("Coffee", 30)]

# total = 0
# for item,price in pairs:
#     print(f"{item:<10} : {price:.2f}",end = " ")
#     total += price
# print(f"Total     : {total:.2f}")

# SETs in Python unordered collection of unique elements.Methods of SETs are union, intersection, difference, 
# symmetric_difference, issubset, issuperset, isdisjoint, add, remove, discard, pop, clear.

# last_month = {"Lunch", "Dinner", "Snacks", "Coffee"}
# this_month = {"Lunch", "Dinner", "Snacks", "Coffee", "Drinks"}

# print(sorted(this_month | last_month))  # union
# print(sorted(this_month & last_month))  # intersection
# print(sorted(this_month - last_month))  # difference

# Dicitionary
# expense = {"item": "Lunch", "amount" : 1500}
# # print(expense)
# # print(type(expense))
# expense["category"] = "Food"
# expense["amount"] = 2000
# print(expense)
# print(len(expense))

expense = [{"item": "Lunch", "amount": 150, "category": "Food"},{"item": "Movie", "amount": 1500, "category": "Fun"},{"item": "Groceries", "amount": 350, "category": "Food"}]
total = 0
for exp in expense:
    if exp["category"] == "Food":
        total += exp["amount"]
print(f"Total Food Expense : {total:.2f}")

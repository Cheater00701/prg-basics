categories = ["Food", "Transport", "Rent","Entertainment"]
expenses = [500, 150, 1000, 200]
most_exp = max(expenses)
most_cat = categories[most_exp.index(expenses)]
print(most_cat)
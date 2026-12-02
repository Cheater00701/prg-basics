monthly_expenses = [
    [200, 50, 100],  # Week 1
    [180, 60, 110],  # Week 2
    [220, 55, 105],  # Week 3
    [210, 65, 95]    # Week 4
]
total = 0
week1 = sum(monthly_expenses[0])
week2 = sum(monthly_expenses[1])
week3 = sum(monthly_expenses[2])
week4 = sum(monthly_expenses[3])
food = 0
transport = 0
utility = 0
# Calculates expenses
# Use loop statements
for r in monthly_expenses:
    food += r[0]
    transport += r[1]
    utility += r[2]
    total += r[0] + r[1] + r[2]
# Print expenses
print('MONTHLY EXPENSES')
print('----------------')
print('Food:', food)
print('Transport:', transport)
print('Utilities:', utility)
print('Week 1:',week1)
print('Week 2:',week2)
print('Week 3:',week3)
print('Week 4:',week4)
print('---------------')
print('TOTAL:', total)
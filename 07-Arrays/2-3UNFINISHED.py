monthly_expenses = [
    [200, 50, 100],  # Week 1
    [180, 60, 110],  # Week 2
    [220, 55, 105],  # Week 3
    [210, 65, 95]    # Week 4
]
total = 0
week1 = 0
week2 = 0
week3 = 0
week4 = 0
food = 0
transport = 0
utility = 0
index_c = 0
index_r = 0
# Calculates expenses
# Use loop statements
for r in monthly_expenses:
    for c in r:
        total += c
        if index_c == 0:
            week1 += c
        elif index_c == 1:
            week2 += c
        elif index_c == 2:
            week3 += c
        else:
            week4 += c
    if index_r == 0:
        food += c
    elif index_r == 1:
        transport += c
    elif index_r == 2:
        utility += c
    index_c += 1
    index_r += 1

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
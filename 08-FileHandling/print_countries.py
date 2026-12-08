###
# Reads from file, line by line
#
with open('countries.txt', 'r') as file:
    k = file.read()
    for line in k:
        print(line, end="")
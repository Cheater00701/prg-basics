test = open("it_company.csv")
while True:
    for i in range(5):
        line = test.readline()
        if line == '':
            break
        print(line)
        if line == '':
            break
    input('Press any key...')
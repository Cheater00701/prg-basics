countries = [
{"name":"Poland", "population":38000000},
{"name":"Germany", "population":111111111},
{"name":"Spain", "population":654321},
{"name":"Denmark", "population":123456},
{"name":"USA", "population":99999999999}
]
print('COUNTRY    POPULATION')
for i in countries:
    n = i['name']
    l = i['population']
    print(n,'   ', l)
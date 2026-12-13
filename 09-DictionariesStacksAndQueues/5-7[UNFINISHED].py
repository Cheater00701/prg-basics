hotels_in_Krakow = [
   {"name":"Sky","price":320.00},
   {"name":"Metropol","price":480.00},
   {"name":"New Port","price":420.00},
   {"name":"Aparthotel","price":390.00}
]

hotels_in_Sopot = [
   {"name":"Focus","price":510.00},
   {"name":"Aqua","price":345.00},
   {"name":"La Boutique","price":390.00},
   {"name":"Marina","price":410.00}
]
total1 = 0
total2 = 0
for i in hotels_in_Krakow:
    total1 += i['price']
srednia1 = total1 / len(hotels_in_Krakow)
for j in hotels_in_Sopot:
    total2 += j['price']
srednia2 = total2 / len(hotels_in_Sopot)
print(f'Hotels in Krakow: ')
print(f'Average hotel price in Krakow: {round(srednia1)}')
print(f'Hotels in Sopot: ')
print(f'Average hotel price in Sopot: {round(srednia2)}')
print('Cheaper hotels in:', end=' ')
if srednia1 > srednia2:
    print('Sopot')
else:
    print('Krakow')
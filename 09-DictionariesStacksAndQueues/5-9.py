vehicles = open('vehicle.txt')
province = open('province.csv')
pojazdy = vehicles.read().splitlines()
prowincje = province.read().splitlines()
print(prowincje)
prowincje_dict = {}
for i in prowincje:
    code, name = i.split(',')
    prowincje_dict[code] = name
licznik = {}
for prowincje in prowincje_dict.values():
    licznik[prowincje] = 0
for j in pojazdy:
    kod = j[0]
    if kod in prowincje_dict:
        prowincje = prowincje_dict[kod]
        licznik[prowincje] += 1
for prowincje, k in licznik.items():
    print(prowincje, k)

person = {
"name": "Marek",
"surname": "Banach",
"age": 25,
"hobby": ["swimming","excursions"],
"married": True,
"phone":{"landline":"123444321","mobile":"777888999"}
}
person["gender"] = "male"
print(person["name"])
print(person["hobby"])
print(person.items())
person["surname"] = 'Nowak'
print(person["surname"])
person["married"] = False
person["hobby"].append("bicycle")
print(person["hobby"])
person["phone"]['work'] = '313131444'
print(person["phone"])
for i,j in person.items():
    print(i, ":", j)
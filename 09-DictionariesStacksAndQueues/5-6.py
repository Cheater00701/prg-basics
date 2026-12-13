basic_data = {
   "name":"Barbara",
   "age":21
}

advanced_data = {
   "status":"student",
   "married":False,
   "interest":["reading","swimming"]
}
person = {**basic_data, **advanced_data}
for i,j in person.items():
    print(i,':',j)
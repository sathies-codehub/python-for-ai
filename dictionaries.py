empty_dict = {}

person = {
    "name": "sathies",
    "age": 25,
    "is_student": True
}

print(person)
print(person["name"])
print(person["age"])
print(person["is_student"])

person["age"] = 40
del person["is_student"]
print(person)
print(person.get("name"))
print(person.get("is_student"))
print(len(person))
print(person.keys())
print(person.values())
print(person.items())

if "name" in person:
    print("NAME IS " + person["name"])
else:
    print("Key 'name' not found in the dictionary.")
    

for key in person:
    print("KEY: " + key + ", VALUE: " + str(person[key]))

person.clear()
print(person)

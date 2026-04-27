empty = set()
print(empty)

names = ["Alice", "Bob", "Charlie", "Alice"]
print(names)
unique_names = set(names)
print(unique_names)

unique_names.add("David")
print(unique_names)
print(len(unique_names))

for item in unique_names:
    print(item)


numbers = {1, 2, 3, 4, 5, 1,1}
print(numbers)
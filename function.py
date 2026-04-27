# No arg, No Return
def greet():
    print("Hi Sathies")

greet()

def greet(name):
    print(f"Welcome {name}")

greet("sathies")

def greet(first_name, last_name):
    print(f"Welcome {first_name} {last_name}")

greet("Sathies", "Marimuthu")
greet(first_name="Gowthami", last_name="Gunalan")
greet(last_name="Marimuthu", first_name="Sathieswaran")


def sum(a,b):
    return a+b

result = sum(10, 5)
print(result)

def name_in_cap_and_small(name):
    return name.upper(), name.lower()

u, l = name_in_cap_and_small("Sathies")
print(u,l)

def calculate_discounted_price(price, discount=10): # defaults at the end
    dp = price - discount;
    return dp
print(calculate_discounted_price(100))
print(calculate_discounted_price(100, 20))
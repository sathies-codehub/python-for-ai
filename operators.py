# Math operators
print(10+2)
print(10-2)
print(10*2)
print(10/2) # Division always returns a float 5.0   
print(10//2) # Floor division returns an integer 5
print(10%3) # Modulo operator returns the remainder 1
print(2**3) # Exponentiation operator returns 8

# comparison operators
age = 18
print(age == 18) # True
print(age != 18) # False
print(age > 18)  # False
print(age < 18)  # False
print(age >= 18) # True
print(age <= 18) # True 

# Logical operators
has_license = True
can_drive = age >= 16 and has_license
print(can_drive) # True

day = "Monday"
is_weekend = day == "Saturday" or day == "Sunday"
print(is_weekend) # False

# Truth tables
# AND: Both must be True
print(True and True)    # True
print(True and False)   # False
print(False and False)  # False

# OR: At least one must be True  
print(True or False)    # True
print(False or False)   # False

# NOT: Flips the value
print(not True)         # False
print(not False)        # True

# Assignment shortcuts
score = 10
score += 5  # score = score + 5
score *= 2  # score = score * 2
print(score) # 30


age = 18
if age >= 18:
    print("You are Major")
else:
    print("You are Minor")

mark = 15
if mark >= 90:
    print("Grade A")
elif mark >= 80:
    print("Grade B")
elif mark >=70:
    print("Grade C")
elif mark >= 60:
    print("Grade D")
elif mark >= 50:
    print("Grade E")
else:
    print("FAILED")

day = "sunday"
if day.casefold =="Saturday".casefold or day.casefold == "Sunday".casefold:
    print("It's a weekend!")
else:
    print("It's a weekday.")

age -= 5
print(age)
hasLicense = True
if age >= 18:
    if hasLicense:
        print("You can drive.")
    else:
        print("You need a license to drive.")
else:
    print("You are too young to drive.")

age = int(input("\nEnter person age: "))
weight = int(input("\nEnter person weight in kg: "))

if age >= 18 and age <= 65 and weight <= 50:
    print("The person is eligible for blood donation.")
else:
    print("The person is not eligible for blood donation.")

if weight <= 50:
    print("The person is eligible to donate.")
else:
    print("The  person is not eligible to donate.")
age = int(input("Enter the age: "))

if age < 15:
    print("The patient can't use the medicine")

elif age >= 15 and age <= 18:
    weight = int(input("Enter the weight of the patient: "))
    if weight >= 55:
        print("The patient can use the medicine")
    else:
        print("The patient can't use the medicine")
else:
    print("The patient can use the medicine")






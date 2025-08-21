age = input("Enter your age: ")
new_age = int(age)

citizenship = input("Enter your citizen (Y/N): ")


if new_age > 18 and citizenship == 'Y':
    print("You have the right to vote")

elif new_age < 18 and citizenship == 'Y':
     print("You don't have the right", new_age)

elif new_age > 18 and citizenship == 'N':
    print("You have the right to vote")


try:
    age= int(input("Enter your age: "))

    if age <= 0:
        print("Age cannot be 0 or negative")

    elif age > 130:
        print("Error! Age seems to be too high")

    else:
        print("Your age is", age)

        if age %2==0:
            print("Your age is even")

        else:
            print("Your age is odd")

except ValueError:
    print("Please enter a valid number")
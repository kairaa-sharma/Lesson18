def check_age(age):
    
        age = int(age)
        if age < 0:
            raise ValueError("Age cannot be negative")
        elif age % 2 == 0:
            print("The age", age,"is even")
        elif age % 2 != 0:
            print("The age ", age," is odd")
        else:
            raise ValueError("Invalid age entered")

user_input = input("Enter your age : ")
check_age(user_input)
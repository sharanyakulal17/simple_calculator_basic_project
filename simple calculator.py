def valid_name():
    while True:
        name = input("Enter your name: ").strip()
        if name.lower().replace(" ", "").isalpha():
            return name
        else:
            print("Please enter valid name")
        
def valid_choice(name):
    while True:
        choice = input(f"{name} Enter a choice(1-6): ")
        try:
            choice = int(choice)
        except ValueError:
            print("Please Enter valid number")
            continue

        if choice >= 1 and choice <= 6:
            return choice
        else:
            print("Please Enter valid choice")

def valid_input(position,name):
    while True:
        user_num = input(f"{name} Enter a {position} number: ")
        try:
            user_num = float(user_num)
            return user_num
        except ValueError:
            print("Please Enter valid number")
            continue

def calculator(name, History):
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Exponent")
    choice = valid_choice(name)
    user_num1 = valid_input("first", name)
    user_num2 = valid_input("second", name)
    if choice == 1:
        total = user_num1 + user_num2
        print("Sum:",total)
        History.append(f"{user_num1} + {user_num2} = {total}")

    elif choice == 2:
        diff = user_num1 - user_num2
        print("Difference:", diff)
        History.append(f"{user_num1} - {user_num2} = {diff}")

    elif choice == 3:
        mul = user_num1  * user_num2
        print("Product:", mul)
        History.append(f"{user_num1} * {user_num2} = {mul}")

    elif choice == 4:
        try:
            quotient = user_num1 / user_num2
            print("Quotient:", quotient)
            History.append(f"{user_num1} / {user_num2} = {quotient}")
        except ZeroDivisionError:
            print("cannot divide by zero")
            
    elif choice == 5:
        try:
            rem = user_num1 % user_num2
            print("Remainder:", rem)
            History.append(f"{user_num1} % {user_num2} = {rem}")
        except ZeroDivisionError:
            print("cannot divide by zero")
        
    elif choice == 6:
        expo = user_num1 ** user_num2
        print("Exponent:", expo)
        History.append(f"{user_num1} ** {user_num2} = {expo}")

History = []
name = valid_name()
while True:
    calculator(name, History)
    again = input(f"{name} Do you want to calculate again? (y/n):")
    if again.strip().lower() != 'y':
        print(f"Thankyou {name}")
        if len(History) == 0:
            print("No Calculation yet")
        else:
            print("Calculation History")
            for i in History:
                print(i)
        break
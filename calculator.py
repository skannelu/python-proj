def calculator():
    print("Welcome!")
    try:
        firstNo = float(input("enter first number: "))
        secondNo = float(input("enter second number: "))
    except ValueError:
        return "Please enter valid numbers."

    operation = input(" What type of operation do you want to run on these numbers? ")

    if operation == "+":
        return firstNo + secondNo
    elif operation == "-":
        return firstNo - secondNo
    elif operation == "*":
        return firstNo * secondNo
    elif operation == "/":
        try:
            return firstNo / secondNo
        except ZeroDivisionError:
            return "cannot divide by zero"
    else:
        return "Incorrect operator entered. Please try again! "

while True:
    result = calculator()
    print(result)

    choice = input("do you want to calculate again? (Enter yes/no): ")
    if choice.lower() != "yes":
        print("Goodbye")
        break
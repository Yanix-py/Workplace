print("This is a Menu Driven Calculator")
print("This will accept 2 Numbers to (+, -, /, *)\n")


while True:
   

    num1 = int(input("Enter the First Number: "))
    num2 = int(input("Enter the Second Number: "))

    print("\nChoose an Operator: \n")
    print("1. Addition\n")
    print("2. Subtraction\n")
    print("3. Division\n")
    print("4. Multiplication\n")

    operator = input("Choose: ")

    if operator == "1":
        sum1 = num1 + num2
        print("The total Value is: ", sum1)

    elif operator == "2":
        sum2 = num1 - num2
        print("The total Value is: ", sum2)


    elif operator == "3":
        sum3 = num1 / num2
        print("The total Value is: ", sum3)

    elif operator == "4":
        sum4 = num1 * num2
        print("The total Value is: ", sum4)
    
    else:
        print("Not a valid Operator\n")
        print("Exiting the Menu")
        exit()

    i = input("Would you like to Continue?(Y/N)")

    if i == "Y" or "y":
        continue

    elif i == "N" or "n":
        print("The Menu is Terminating")
        exit()
    else:
        print("Not a Valis Answer.\n")
        print("The program is terminating.")
        exit()


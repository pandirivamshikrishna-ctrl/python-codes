# program for Addition,Subration,Multiplication,and Division

#Taking input from the user
num1 = float(input("Enter first number: "))
num2 = float(input("enter first number "))

#Performing operations
addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2

#checking for division by zero
if num2 !=0:
    division = num1 / num2
else:
    division = "undefined (cannot divide by zero)"

    #Displying results
    print("/nresults:")
    print("Addition: ", addition)
    print("Subration: ", subtraction)
    print("MUltiplication: ", multiplication)
    print("Division: ", division)
    
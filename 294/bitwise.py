#
# bitwise AND
#bitwise_and = num1 & num2

#bitwise OR
#bitwise_or = num1 | num2

#bitwise xor
#bitwise_xor = num1 ^ num2

#bitwise NOT
#bitwise_not_num1 = ~num1
#bitwise_not_num2 = ~num2

#bitwise left shift
#left_shift = num1 << 1

#bitwise right shift
#right_shift = num2 >> 2

#print(f"\n Bitwise AND of {num1} & {num2} = {bitwise_and}")
#print(f"\n Bitwise OR of {num1} | {num2} = {bitwise_or}")
#print(f"\n Bitwise XOR of {num1} ^ {num2} = {bitwise_xor}")
#print(f"\n Bitwise NOT of ~{num1} = {bitwise_not_num1}")
#print(f"\n Bitwise NOT of ~{num2} = {bitwise_not_num2}")
#print(f"\n Bitwise Left Shift of {num1} << 1 = {left_shift}")
#print(f"\n Bitwise Right Shift of {num2} >> 2 = {right_shift}")









marks = (input("enter your marks:"))
if marks > 90:
    print("A grade")
elif marks > 80:
    print("B grade")
elif marks > 70:
    print("C grade")
elif marks > 60:
    print("D grade")
else:
    marks < 60
    print("F grade")
    


def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

print("please select operation : \n1 . add\n2 . subtract\n3 . multiply\n4 . divide")

sel = int(input("select operation 1/2/3/4:"))
n1 = float(input("enter first number:"))
n2 = float(input("enter second number:"))
if sel == 1:
    print(f"{n1} + {n2} = {add(n1, n2)}")
add(n1, n2)
elif sel == 2:
print(f"{n1} - {n2} = {subtract(n1, n2)}")





num=int(input("enter a number:"))
if num % 2 == 0:
    print("even number")
else:
    print("odd number")
num=int(input("enter a number:"))
multiple_of_3_and_5 = num % 3 == 0 and num % 5 == 0
if multiple_of_3_and_5:
    print(f"{num} is a multiple of both 3 and 5")
elif num % 3 == 0:
    print(f"{num} is a multiple of 3")
elif num % 5 == 0:
    print(f"{num} is a multiple of 5")
else:
    print(f"{num} is not a multiple of 3 or 5")

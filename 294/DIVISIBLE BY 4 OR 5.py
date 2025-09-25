num=(input("enter a number:"))
if num%4==0 and num%5==0:
    print("number is divisible by both 4 and 5")
elif num%4==0:
    print("number is divisible by 4")
elif num%5==0:
    print("number is divisible by 5")
else:
    print("number is not divisible by both 4 and 5")

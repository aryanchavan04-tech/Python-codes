def ChkGreater(a, b):
    if a > b:
        print(a, "is greater")
    elif b > a:
        print(b, "is greater")
    else:
        print("Both numbers are equal")

x = int(input("Enter first number: "))
y = int(input("Enter second number: "))
ChkGreater(x, y)


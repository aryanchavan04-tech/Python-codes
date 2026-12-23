def check_divisible(n):
    if n % 3 == 0 and n % 5 == 0:
        print("Divisible by 3 and 5")
    else:
        print("Not divisible by both 3 and 5")

num = int(input("Enter a number: "))
check_divisible(num)


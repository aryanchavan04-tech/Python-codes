def print_odd(n):
    for i in range(1, n + 1, 2):
        print(i, end=" ")

num = int(input("Enter a number: "))
print_odd(num)
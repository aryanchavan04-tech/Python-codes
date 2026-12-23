def print_even(n):
    for i in range(2, n + 1, 2):
        print(i, end=" ")

num = int(input("Enter a number: "))
print_even(num)
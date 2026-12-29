result = lambda data: list(filter(lambda x: x % 3 == 0 and x % 5 == 0, data))

data = list(map(int, input("Enter numbers separated by space: ").split()))
print("Divisible by 3 and 5:", result(data))
result = lambda data: list(filter(lambda x: x % 2 == 0, data))

data = list(map(int, input("Enter numbers separated by space: ").split()))
print("Even numbers:", result(data))
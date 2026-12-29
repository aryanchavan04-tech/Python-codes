result = lambda data: list(map(lambda x: x * x, data))

data = list(map(int, input("Enter numbers separated by space: ").split()))
print("Squares:", result(data))
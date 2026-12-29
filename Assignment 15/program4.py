from functools import reduce

result = lambda data: reduce(lambda a, b: a + b, data)

data = list(map(int, input("Enter numbers separated by space: ").split()))
print("Addition:", result(data))
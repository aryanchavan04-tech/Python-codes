from functools import reduce

result = lambda data: reduce(lambda a, b: a if a > b else b, data)

data = list(map(int, input("Enter numbers separated by space: ").split()))
print("Maximum:", result(data))
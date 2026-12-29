result = lambda data: list(filter(lambda s: len(s) > 5, data))

data = input("Enter strings separated by space: ").split()
print("Strings longer than 5:", result(data))
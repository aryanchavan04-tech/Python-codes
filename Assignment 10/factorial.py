def factorial(no):
    result = 1
    for i in range(1, no + 1):
        result = result * i
    return result

def main():
    value = int(input("enter number :"))

    ans = factorial(value)
    print("factorial is :", ans)

if __name__ == "__main__":
    main()
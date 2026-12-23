def sum_natural(no):
    result = 0
    for i in range(1, no + 1):
        result = result + i
    return result

def main():
    value = int(input("enter number :"))

    ans = sum_natural(value)
    print("sum is :", ans)

if __name__ == "__main__":
    main()
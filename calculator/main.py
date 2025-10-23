def calculate(expression):
    parts = expression.split()
    if len(parts) != 5:
        return "Invalid expression format"
    num1 = int(parts[0])
    op1 = parts[1]
    num2 = int(parts[2])
    op2 = parts[3]
    num3 = int(parts[4])

    if op2 == "*":
        num2 = num2 * num3
        op2 = "+"
        num3 = 0

    result = num1
    if op1 == "+":
        result += num2
    elif op1 == "-":
        result -= num2

    if op2 == "+":
        result += num3
    elif op2 == "-":
        result -= num3

    return result

if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        expression = sys.argv[1]
        print(calculate(expression))
    else:
        print("No expression provided")
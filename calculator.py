#python program for a calculator having user input
#print("Enter two operands ")
a = input("Enter an operand ")
b = input("Enter an operand ")
op = input("Enter an operator ")
#print(type(a))

a1 = float(a)
b1 = float(b)
#print(type(a1))

match op:
    case '+':
        print("Addition is: ", a1+b1)
    case '-':
        print("Subtraction is: ", a1-b1)
    case '*':
        print("Multiplication is: ", a1*b1)
    case '/':
        print("Division is: ", a1/b1)
    case '%':
        print("Remainder is: ", a1%b1)
    case '//':
        print("Floor is: ", a1//b1)
    case '**':
        print("Exponential is: ", a1**b1)
    case _:
        print("Please enter valid operator!")
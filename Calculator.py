num1 = float( input('Enter your first number: '))
operator = input('Enter an operator (+, -, *, /): ')
num2 = float( input('Enter your second number: '))
if operator == '+':
    print('The sum of ' + str(num1) + ' and ' + str(num2) + ' is equal to ' + str(num1 + num2))
elif operator == '-':
    print('The difference between ' + str(num1) + ' and ' + str(num2) + ' is equal to ' + str(num1 - num2))
elif operator == '*':
    print('The product of ' + str(num1) + ' and ' + str(num2) + ' is equal to ' + str(num1 * num2))
elif operator == '/':
    print('The quotient of ' + str(num1) + ' and ' + str(num2) + ' is equal to ' + str(num1 / num2))
else :
    print('Invalid operator. Please use +, -, *, or /.')
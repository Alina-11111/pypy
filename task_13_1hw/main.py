from func import summ, subtraction, multip, division

def main():
    while True:
        num1 = input('Число 1: ')
        
        if num1.lower() == 'стоп':
            break

        try:
            num1 = float(num1)
        except ValueError:
            print('Введите число!')
            continue   
                
        
        operator = input('Оператор: ')

        if operator not in '+-*/':
            print('Неизвестный оператор')
            continue
        
        try:
            num2 = float(input('Число 2: '))
        except ValueError as err:
            print('Введите число!')
            continue

        if operator == '+':
            print(summ(num1, num2))

        elif operator == '-':
            print(subtraction(num1, num2))

        elif operator == '*':
            print(multip(num1, num2))

        elif operator == '/':
            try:
                print(division(num1, num2))
            except ZeroDivisionError as err:
                print(err)

if __name__ == '__main__':
    main()
from classes import Math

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

        math1 = Math(num1, num2)


        if operator == '+':
            print(math1.summ())

        elif operator == '-':
            print(math1.subtraction())

        elif operator == '*':
            print(math1.multip())

        elif operator == '/':
            try:
                print(math1.division())
            except ZeroDivisionError as err:
                print(err)

if __name__ == '__main__':
    main()
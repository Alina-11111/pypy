
def summ(a, b):
    return a + b

def subtraction(a, b):
    return a - b

def multip(a, b):
    return a * b

def division(a, b):
    if b == 0:
        raise ZeroDivisionError('Нельзя делить на ноль!')
    return a / b



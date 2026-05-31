class Math:
    
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def summ(self):
        return self.a + self.b

    def subtraction(self):
        return self.a - self.b

    def multip(self):
        return self.a * self.b

    def division(self):
        if self.b == 0:
            raise ZeroDivisionError('Нельзя делить на ноль!')
        return self.a / self.b
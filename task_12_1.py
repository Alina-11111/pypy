class MyTime:
 
    def __init__(self, hours, minutes, seconds):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds
    
    def all_seconds(self):
        return self.hours * 3600 + self.minutes * 60 + self.seconds
    
    def __eq__(self,other):
        if self.hours == other.hours and self.minutes == other.minutes and self.seconds == other.seconds:
            return True
        else:
            return False 
 
    def __ne__(self, other):
        if self.all_seconds() != other.all_seconds():
            return True
        else:
            return False
    
    def __ge__(self, other):
        if self.all_seconds() >= other.all_seconds(): 
            return True
        else:
            return False
    
    def __le__(self, other):
        if self.all_seconds() <= other.all_seconds(): 
            return True
        else:
            return False
    
    def __gt__(self, other):
        if self.all_seconds() > other.all_seconds(): 
            return True
        else:
            return False
    
    def __lt__(self, other):
        if self.all_seconds() < other.all_seconds():  
            return True
        else:
            return False
    
    def __add__(self, other):
        total = self.all_seconds() + other.all_seconds()
        print(f'{(total // 3600):02}:{(total % 3600) // 60:02}:{total % 60:02}')
    
    def __sub__(self, other):
        total = self.all_seconds() - other.all_seconds()
        if total < 0:
            total = abs(total)
        print(f'{(total // 3600):02}:{(total % 3600) // 60:02}:{total % 60:02}')
    
    def __mul__(self, other):
        total = self.all_seconds() * other
        print(f'{(total // 3600):02}:{(total % 3600) // 60:02}:{total % 60:02}')
    
    def __str__(self):
            return f'{self.hours:02}:{self.minutes:02}:{self.seconds:02}'
 
time1 = MyTime(4, 24, 45)
time2 = MyTime(2, 25, 15)
 
print(time1 == time2)
print(time1 != time2)
print(time1 >= time2)
print(time1 <= time2)
print(time1 > time2)
print(time1 < time2)
 
time1 + time2
time1 - time2
 
time1*2
time2*2
 
print(time1)
print(time2)
class Car:
    def __init__(self, brand, model, year_of_release, speed = 0):
        self.__brand = brand
        self.__model = model
        self.__year_of_release = year_of_release
        self.__speed = speed
    
    @property    
    def speed(self):
        return self.__speed
         
    def up_speed (self):
        self.__speed +=5
        
        
    def down_speed(self):
        self.__speed -=5
        
 
    def stop_speed(self):
        self.__speed = 0
        
   
    def print_speed(self):
        print(self.__speed)
   
    def turn_speed(self):
        self.__speed *=-1
        
car = Car('asd', 'sdf', 1980)
car.up_speed()
print(car.speed)

car.up_speed()
print(car.speed)

car.down_speed()
print(car.speed)

car.print_speed()
print(car.speed)

car.turn_speed()
print(car.speed)

car.stop_speed()
print(car.speed)

from math import pi
 
def point_in_side(p1, p2):
        return ((p1.x - p2.x) **2 + (p1.y - p2.y)**2) ** 0.5


class Point:
 
    def __init__(self, x, y):
        self.x = x
        self.y = y
       

class Figure:
    
    def perimetr(self):
        pass
    
    def area(self):
        pass
 
 
class Circle(Figure):
    
    def __init__(self, cor_center, radius):
        self.cor_center = cor_center
        self.radius = radius
        
    def perimetr(self):
        p = 2 * pi * self.radius
        return p
        
    def area(self):  
        return pi * (self.radius ** 2)
        
 
class Triangle(Figure):
    
    def __init__(self, p1, p2, p3):
        self.p1 = p1
        self.p2 = p2
        self.p3 = p3
    
    def side_tri(self):
        side1 = point_in_side(self.p1,  self.p2)
        side2 = point_in_side(self.p2, self.p3) 
        side3 = point_in_side(self.p3, self.p1)
        return side1, side2, side3
    
    def perimetr(self):
        p1, p2, p3 = self.side_tri()
        return  p1 + p2 + p3
    
    
    def area(self):
        p1, p2, p3 = self.side_tri()
        half_p = self.perimetr() / 2
        return (half_p * (half_p - p1) * (half_p - p2) * (half_p - p3)) ** 0.5
 

class Square(Figure):
    
    def __init__(self, point1, point2):
        self.point1 = point1
        self.point2 = point2
 
    def side_sq(self):
        return point_in_side(self.point1,  self.point2)
         
           
    def perimetr(self):
        return self.side_sq() * 4
        
    def area(self):
        return self.side_sq()**2
    
        
lst_fig = [Circle(Point(5,2),8), Triangle(Point(5,4), Point(5,8), Point(2,5)), Square(Point(1,8), Point(6,4))]
 
for i in lst_fig:
    print (i.area())


#point = Point(5,2)        
#circle = Circle(point, 8)
#p1 = Point(5,4)
#p2 = Point(5,8)
#p3 = Point(2,5)
#print(circle.area())
#triangle = Triangle(p1, p2, p3)
 
#print(triangle.area()
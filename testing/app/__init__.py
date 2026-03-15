class Point:
    def __init__(self , x,y):
        self.__x = x
        self.__y = y
    
    def __str__(self):
        return f"({self.__x}, {self.__y})"
    
    def __add__(self, other):
        if isinstance(self , other):
            return Point(self.__x + other.__x ,  self.__y + self.__y)
        elif isinstance(other , (int , float)):
            return Point(self.__x + other , self.__y + other)
        
    def __radd__(self, other):
        return self.__add__(other)
    
    @property
    def x(self):
        return self.__x
    
    @x.setter
    def x(self , value):
        self.__x = value
    
    @property
    def y(self):
        return self.__y
    
    @y.setter
    def y(self , value):
        self.__y = value
        
def add_point(point1 , point2):
    return point1 + point2
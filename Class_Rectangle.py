class Rectangle:
    def __init__(self,width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2*(self.width + self.height)

    def is_square(self):
        if self.width == self.height:
            return True
        else:
            return False

rec1 = Rectangle(3,4)
rec2 = Rectangle(5,5)

print(rec1.area())
print(rec1.is_square())
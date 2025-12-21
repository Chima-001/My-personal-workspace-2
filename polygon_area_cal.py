import math

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def __str__(self):
        return f'Rectangle(width={self.width}, height={self.height})'

    def set_width(self, new_width):
        self.width = new_width

    def set_height(self, new_height):
        self.height = new_height

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * (self.width + self.height)

    def get_diagonal(self):
        return math.sqrt(self.width**2 + self.height**2)

    def get_picture(self):
        if self.width > 50 or self.height > 50:
            return 'Too big for picture.'
        picture = ''
        for i in range(self.height):
            picture += '*' * self.width + '\n'
        return picture

    def get_amount_inside(self, shape):
        return (self.width // shape.width) * (self.height // shape.height)


class Square(Rectangle):
    
    def __init__(self, side):
        super().__init__(side, side)
    
    def set_width(self, new_width):
        self.width = new_width
        self.height = new_width

    def set_height(self, new_height):
        self.height = new_height
        self.width = new_height
    
    def set_side(self, side):
        self.height = side
        self.width = side

    def __str__(self):
        return f'Square(side={self.height})'
    
rec = Rectangle(10, 5)
print(rec)
print(f'The area of the rectangle is {rec.get_area()}')
print(f'The perimeter of the rectangle is {rec.get_perimeter()}')
print(f'The diagonal of the rectangle is {rec.get_diagonal()}\n')
print(f'{rec.get_picture()}')
rec.set_height(11)
rec.set_width(6)
print(f'{rec.get_amount_inside(rec)}\n')

sq = Square(7)
print(sq)
print(f'The area of the square is {sq.get_area()}')
print(f'The perimeter of the square {sq.get_perimeter()}')
print(f'The diagonal of the square is {rec.get_diagonal()}\n')
print(f'{sq.get_picture()}')
sq.set_height(3)
print(f'{rec.get_amount_inside(sq)}')
# LiveCode Classroom - Solution
# Batch: I.O.T 3 Sem Python Lab  2025-29
# Category: Live Lab Problems
# Question: Problem 2 (Shape Area & Color (Combining Independent Features))
# Score: 1/1 (5/5 Test Cases Passed)
# Synced: Friday, December 11, 2026 at 9:53 AM

# Write your Python solution below
class Shape:
    name="preeti"
    def describe(self):    
        return self.name

class Rectangle(Shape):
    width=3
    height=4
    def area(self):
        self.width=Rectangle.width
        self.height=Rectangle.height
        area=self.width * self.height
        self.area=area
        return area
class Color:
    color="pink"

    def get_color(self):
        return self.color
class ColoredRectangle(Rectangle,Color):
    def display(self,name,width,height,color):
        print(self.describe())
        print(self.area())
        print(self.get_color())
c1=ColoredRectangle()
c1.display("preeti",3,2,"pink")

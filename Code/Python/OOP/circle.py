class circle:
    def __init__(self, radius):
        self.radius = radius
    def calculate_circle_area(self):
        return f"Area Circle = {3.14 * self.radius ** 2:.2f}"
    def calculate_circle_perimeter(self):
        return f"Perimeter Circle = {2 * 3.14 * self.radius:.2f}"
    
mycircle = circle(float(input("Enter the radius of the circle: ")))
print(mycircle.calculate_circle_area())
print(mycircle.calculate_circle_perimeter())
""""
# Declare your age as integer variable
age = 22

# Declare your height as a float variable
height_in_cm = 182

# Declare a variable that store a complex number
complex_num = 1j

# Write a script that promptd the user to enter base and height of the triangle and calculate an area of this triangle (area = 0.5 x b x h)
print("Enter base:")
base = int(input())
print("Enter height:")
height = int(input())

area = 0.5 * base * height
print("Area of the triangle is", area)

# Write the script that prompts the user to enter side a, side b, and side c of the triangle. Calculate the perimeter of the triagle (perimeter = a + b + c)


def calculate_triangle_perimeter(a, b, c):
    print("The perimeter of the triangle is", a + b + c)


print("Enter side A:")
side_a = int(input())
print("Enter side B:")
side_b = int(input())
print("Enter side C:")
side_c = int(input())

calculate_triangle_perimeter(side_a, side_b, side_c)

# Get length and width of a rectangle using prompt. Calculate its area (area = length x width) and perimeter (perimeter = 2 x (length + width))


def get_area_and_perimeter(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    print(f"The rectangle's area is {area} and perimeter is {perimeter}")


print("Enter length:")
length = int(input())
print("Enter width:")
width = int(input())

get_area_and_perimeter(length, width)
"""

# Get radius of a circle using prompt. Calculate the area (area = pi x r x r) and circumference (c = 2 x pi x r) where pi = 3.14.


def get_area_and_circumference(r):
    area = 3.14 * r * r
    circumference = 2 * 3.14 * r
    print(f"The circle's area is {area} and circumference is {circumference}")


print("Enter radius:")
radius = int(input())

get_area_and_circumference(radius)

# Calculate the slope, x-intercept and y-intercept of y = 2x - 2

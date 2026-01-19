# Day 2: 30 days of python programming

first_name = "Seajan"
last_name = "Sajili"
full_name = first_name + " " + last_name
country = "Philippines"
city = "Batangas City"
age = 22
year = 2026
is_married = False
is_true = None
is_light_on = True
fav_color, fav_hobby, fav_food, fav_number = "Blue", "Badminton", "Sinigang", 30


def check_type(var_name):
    return print(f"{var_name} type is {type(var_name)}")


print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_light_on))
print(type(fav_color))
print(type(fav_food))
print(type(fav_hobby))
print(type(fav_number))

print("first name is", len(first_name), "characters long")
print("last name is", len(last_name), "characters long")

num_one = 5
num_two = 4
total = num_one + num_two
diff = num_one - num_two
product = num_one * num_two
division = num_one / num_two
remainder = num_two % num_one
exp = num_one ** num_two
floor_division = num_one // num_two

radius_in_meters = 30
circum_of_circle = 2 * 3.14 * radius_in_meters


def get_area_of_circle(radius):
    area = 3.14 * radius * radius
    print(area)


input_radius = int(input())
get_area_of_circle(input_radius)

first_name, last_name, country, age = input(), input(), input(), input()

print(first_name, last_name, country, age)

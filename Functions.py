def say_hello():
    print("Hello, World!")

say_hello()

def add_numbers(a, b):
    return a + b

result = add_numbers(5, 3)
print(f"The sum is: {result}")

#Parameters and Arguments
def greet_person(name):
    print(f"Hello, {name}!")
greet_person("Alice")
greet_person("Bob")

def say_hello(name, greeting="Hello"):
    print(f"{greeting}, {name}!")
say_hello("Alice")  # Uses default greeting
say_hello("Bob", "Hi")  # Uses custom greeting

#Arguments and Keyword Arguments
def display_info(name, age):
    print(f"Name: {name}, Age: {age}")

display_info("Alice", 30)
display_info("Bob", 25)

def super_function(*args):
        print(args)
        return sum(args)
print(super_function(1, 2, 3, 4, 5))  # Output: 15

def highest_even_number(*args):
    even_numbers = [num for num in args if num % 2 == 0]
    if even_numbers:
        return max(even_numbers)
    else:
        return None

print(highest_even_number(1, 2, 3, 4, 5))  
print(highest_even_number(1, 3, 5)) 

#global and Local Variables
total = 0  # Global variable
def count():
    global total  # Declare total as global to modify it
    total += 1
    print(f"Current total: {total}")

#clean code
def is_even(num):
    """Check if a number is even."""
    if num % 2 == 0:
        return True
    elif num % 2 != 0:
        return False
print(is_even(4))  # Output: True
print(is_even(5))  # Output: False

#cleaning up the code
def is_even(num):
  if num % 2 == 0:
    return True
  else:
    return False    
print(is_even(4)) 

#Non local keyword
def outer_function():
    x = "local"
    def inner_function():
        nonlocal x
        x = "nonlocal"
        print("Inner:", x)
    inner_function()
    print("Outer:", x)

def multiply_by_two(list_of_numbers):
    new_list = []
    for num in list_of_numbers:
        new_list.append(num * 2)
    return new_list
print(multiply_by_two([1, 2, 3, 4, 5]))

def multiply_by_two(list_of_numbers):
    return [num * 2 for num in list_of_numbers]
new_list = multiply_by_two([1, 2, 3, 4, 5])
print(new_list)

#map, filter, zip, and reduce functions
numbers = [1, 2, 3, 4, 5]
map_result = list(map(lambda x: x * 2, numbers))
filter_result = list(filter(lambda x: x % 2 == 0, numbers))
print("Map result:", map_result)
print("Filter result:", filter_result)

#zip function
list1 = [1, 2, 3]
list2 = ['a', 'b', 'c']
zipped = list(zip(list1, list2))
print("Zipped result:", zipped)

#reduce function
from functools import reduce
numbers = [1, 2, 3, 4, 5]
def accaumulator(x, y):
    print(x,y)
    return x + y
reduce_result = reduce(accaumulator, numbers, 0)
print("Reduce result:", reduce_result)

#list comprehension
my_list = [char for char in 'hello']
print(my_list)

my_list2 = [num for num in range(10) if num % 2 == 0]
print(my_list2)

#set comprehension
my_set = {num for num in range(10) if num % 2 == 0}
print(my_set)

my_dict = {num: num ** 2 for num in range(5)}
print(my_dict)

simple_dict = {'a': 1, 'b': 2, 'c': 3}
my_dict2 = {key: value**2 for key, value in simple_dict.items()}
print(my_dict2)

#duplicates
some_list = [1, 2, 2, 3, 4, 4, 5]
# Using set to remove duplicates    
unique_list = list(set(some_list))
print(unique_list)  # Output: [1, 2, 3, 4, 5]

duplicatas = [x for x in some_list if some_list.count(x) > 1]
print(duplicatas)  # Output: [2, 4]

# Scope of Variables
def myfunc():
  global x
  x = 300

myfunc()

print(x)

#ANOTHER EXAMPLE
x = 300

def myfunc():
  global x
  x = 200

myfunc()

print(x)

#Non local Keyword
def myfunc1():
  x = "Jane"
  def myfunc2():
    nonlocal x
    x = "hello"
  myfunc2()
  return x

print(myfunc1())

#another example
x = "global"

def outer():
  x = "enclosing"
  def inner():
    x = "local"
    print("Inner:", x)
  inner()
  print("Outer:", x)

outer()
print("Global:", x)

#Lambda Functions
square = lambda x: x ** 2
print(square(5)) 

# Using lambda with map
numbers = [1, 2, 3, 4, 5]
squared_numbers = list(map(lambda x: x ** 2, numbers))
print(squared_numbers)  # Output: [1, 4, 9, 16, 25]

# Using lambda with filter
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  # Output: [2, 4]

def myfunc(n):
  return lambda a : a * n

mytripler = myfunc(3)

print(mytripler(11))

#more examples
def myfunc(n):
  return lambda a : a * n

mydoubler = myfunc(2)
mytripler = myfunc(3)

print(mydoubler(11))
print(mytripler(11))

#python recursion
def countdown(n):
  if n <= 0:
    print("Done!")
  else:
    print(n)
    countdown(n - 1)

countdown(5)

# finding maximum using recursion
def find_max(numbers):
  if len(numbers) == 1:
    return numbers[0]
  else:
    max_of_rest = find_max(numbers[1:])
    return numbers[0] if numbers[0] > max_of_rest else max_of_rest

my_list = [3, 7, 2, 9, 1]
print(find_max(my_list))

#range function
for n in range(0, 100):
    print(n) # Output: 0 to 99

r = range(0, 10, 2) 
print(len(r))  # Output: 5


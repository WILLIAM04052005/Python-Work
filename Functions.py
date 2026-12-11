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
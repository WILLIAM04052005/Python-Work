x = 15
y = 4

print(x + y)
print(x - y)
print(x * y)
print(round(x / y))
print(x % y)
print(x ** y)
print(x // y)

#Assignment Operators
numbers = [1, 2, 3, 4, 5]

if (count := len(numbers)) > 3:
    print(f"List has {count} elements")

#Ternary Operator
num = 6
x = "WEEKEND!" if num > 5 else "Workday"
print(x)

#comparison Operators
x = 5
y = 3

print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)

#logical Operators
x = 5

print(x > 0 and x < 10)

x = 5

print(not(x > 3 and x < 10))

#identity Operators
x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(x is z)
print(x is y)
print(x == y)

#membership Operators
fruits = ["apple", "banana", "cherry"]
print("banana" in fruits)

text = "Hello World"

print("H" in text)
print("hello" in text)
print("z" not in text)


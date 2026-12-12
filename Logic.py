#Conditional logic statements
is_raining = True
is_sunny = False
if is_raining:
    print("It's raining. Take an umbrella.")
else:
    print("It's not raining. Enjoy your day!")
print("Is it sunny? ", is_sunny)

#Loops
for i in range(5):
    print(f"Iteration {i + 1}")

for item in ['apple', 'banana', 'cherry']:
    print(f"Fruit: {item}")

User = {"name": "Alice", "age": 30, "city": "New York"}
for item in User:
    print(f"{item}: {User[item]}")

my_list = [1, 2, 3, 4, 5]
counter = 0
for item in my_list:
    counter += item
    print(counter)
    print(f"Current sum: {counter}")

#loops list
thislist = ["apple", "banana", "cherry"]
for x in thislist:
  print(x)

thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
  print(thislist[i])

#Range Function
for n in range(0, 100):
    print(n) # Output: 0 to 99

#Enumeerate Function
for i, item in enumerate('hello'):
    print(i, item)  # Output: (0, 'h'), (1, 'e'), (2, 'l'), (3, 'l'), (4, 'o')

#While Loop
i=0
while i < 5:
    print(f"While loop iteration {i + 1}")
    i += 1
else:
    print("While loop has ended.")

#Break and Continue Statements
for i in range(6):
    if i == 5:
        print("Breaking the loop at i =", i)
        break
    print(i)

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

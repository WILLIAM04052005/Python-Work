def greeting(name):
  print("Hello, " + name)

import mymodule
mymodule.greeting("Jonathan")

person1 = {
  "name": "John",
  "age": 36,
  "country": "Norway"
}

import mymodule

a = mymodule.person1["age"]
print(a)

#Rename the module to mx
import mymodule as mx

a = mx.person1["country"]
print(a)

#date and time
import datetime

x = datetime.datetime.now()
print(x)

print(x.year)
print(x.strftime("%A"))

#JSON to Python
import json

# some JSON:
x = '{ "name":"John", "age":30, "city":"New York"}'

# parse x:
y = json.loads(x)

# the result is a Python dictionary:
print(y["age"])
print(y["name"])
print(y["city"])

#Convert from Python to JSON
import json

# a Python object (dict):
x = {
  "name": "John",
  "age": 30,
  "city": "New York"
}

# convert into JSON:
y = json.dumps(x)

# the result is a JSON string:
print(y)


import camelcase

c = camelcase.CamelCase()

txt = "hello world"

print(c.hump(txt))

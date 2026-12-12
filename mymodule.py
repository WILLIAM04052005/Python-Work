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
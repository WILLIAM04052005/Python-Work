#Lists in Python
thislist = ["apple", "banana", "cherry", "apple", "cherry"]
print(thislist)

#length of the list
print(len(thislist)) 
print(thislist[1]) # gives the value at index 1
print(thislist[-1]) # gives the value at the last index
print(thislist[:4]) # the value index 4 is not included in the output
print(thislist[2:]) 

# changing values in a list
thislist = ["apple", "banana", "cherry"]
thislist[1] = "blackcurrant"
print(thislist)

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
thislist[1:3] = ["blackcurrant", "watermelon"]
print(thislist)

#extending a list
thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(thislist)

# Append to the end of the list
thislist = ["apple", "banana", "cherry"]
thislist.append("orange")
print(thislist)

# removing items from a list
thislist.remove("banana")
print(thislist)
# OR
thislist.pop(1) # removes the item at index 1 and just pop rmoves the last item if no index is specified
print(thislist)

#Deleting an item from a list
thislist = ["apple", "banana", "cherry"]
del thislist[0]
print(thislist)

#copying a list
thislist = ["apple", "banana", "cherry"]
mylist = thislist.copy()
print(mylist)

# tuples
thistuple = ("apple", "banana", "cherry")
print(thistuple[1])

thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[2:5])

thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[:4])

#sets
thisset = {"apple", "banana", "cherry"}
print(thisset)
print(len(thisset))

#dictionaries
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(thisdict)
print(thisdict["brand"])

for x in thisdict.values():
  print(x)

my_list = [1, 2, 3]
my_list.append(4)
print(my_list)  # Output: [1, 2, 3, 4]

New_list = my_list
print(New_list)  # Output: [1, 2, 3, 4]

my_list.insert(1, 7)  # Insert 7 at index 1
print(my_list)  # Output: [1, 7, 2, 3, 4]

##removing methods
my_list.remove(4)  # Remove the first occurrence of 4
print(my_list)  # Output: [1, 7, 2, 3]

#sorting a list
basket = ['a', 'b', 'c', 'd', 'e', 'd']
basket.sort()
print(basket)  # Output: ['a', 'b', 'c', 'd', 'd', 'e']
print(basket.count('d'))  # Output: 2
basket.reverse()
print(basket)  # Output: ['e', 'd', 'd', 'c', 'b', 'a']
print("x" in basket)  # Output: False
print("d" in basket)  # Output: True
print(set(basket))  # Output: {'e', 'd', 'c', 'b', 'a'}

#common list patterns
print(list(range(10)))  # Output: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(list(range(0, 10 , 2)))  # Output: [0, 2, 4, 6, 8]

#sets
my_set = {1, 2, 3, 4, 5}
your_set = {4, 5, 6, 7, 8, 9, 10}
print(my_set.intersection(your_set))  # Output: {4, 5}
print(my_set.difference(your_set))  # Output: {1, 2, 3}
print(my_set.union(your_set))  # Output: {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
print(my_set.discard(3))  # Removes 3 from my_set
print(my_set)  # Output: {1, 2, 4, 5}
print(my_set.difference_update(your_set))  # Removes elements in your_set from my_set
print(my_set)  # Output: {1, 2}
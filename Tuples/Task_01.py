# Given the tuple:
fruits = ("apple", "banana", "cherry", "mango", "banana")

# Determine the length of the fruits tuple.

print(len(fruits))

# Identify the index of the initial occurrence of "banana".

index_value = fruits.index("banana")
print(index_value)

# Attempt to modify "cherry" to "grape" within the tuple. Explain the outcome and the reason behind it.

fruit_list = list(fruits)
fruit_list[2]= "grapes"
fruits = tuple(fruit_list)
print(fruits)

# Transform the tuple into a list, make a modification, and then convert it back to a tuple.

new_list = list(fruits)
new_list[4]= "tuple changed"
fruits = tuple(new_list)
print(fruits)


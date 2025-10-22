# Given the following tuples:
colors = ("red", "green", "blue")
shapes = ("circle", "square", "triangle")

# Combine colors and shapes to create a new tuple called art.
art = colors+shapes
print(art)

# Demonstrate how to repeat a tuple, specifically colors three times.

# repeat = colors*3

# print(repeat)

# Extract and print the middle element from the art tuple using slicing.

cal = len(art)
a = cal//2
print(art[a])

# Verify if the string "square" exists within the art tuple.

if "square"in art:
    print("yes")
else:
    print("No")


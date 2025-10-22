# Given the following list of student marks:

marks = (78, 85, 69, 90, 85)
highest = marks[0]
lowest = marks[0]


# Determine the highest and lowest marks.
for i in marks:
    if i >= highest:
        highest = i
    if i < lowest:
        lowest = i

print(" the highest mark :",highest)
print(" the lowest mark :",lowest)

 


# Count the occurrences of the mark 85.
count = 0
for i in marks:
    if i == 85:
        count = count+1
print(count)

# Calculate the average marks using the sum() and len() functions.

total_mark = sum(marks)
average = total_mark//len(marks)
print(average)
# The monthly_rainfall tuple provides the rainfall in millimeters for each month from January to December:

monthly_rainfall = (120, 150, 120, 180, 120, 90, 110, 130, 100, 140, 120, 160)

# Calculate the total annual rainfall.

annual_rainfall = sum(monthly_rainfall)
print(annual_rainfall)

# Determine the average monthly rainfall.
average = annual_rainfall//len(monthly_rainfall)
print(average)

# Identify the month(s) with exactly 120 mm of rainfall. (Hint: Consider using enumerate() or .count().)

total_rainfall = monthly_rainfall.count(120)
print(total_rainfall)


# Find the highest and lowest rainfall values recorded.
high = monthly_rainfall[0]
low = monthly_rainfall[0]

for i in monthly_rainfall:
    if i >high:
        high = i
    if i < low:
        low = i
print("highest value = ",high)
print("lowest value = ",low)

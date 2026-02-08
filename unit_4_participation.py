"""
Unit 4 Participation Activity
Nia Speer
02/08/26
Use list comprehension to create a list of 100 random integers ranging 1-10. Print sum and average of list.
"""

import random

# Create list to store numbers
hundred_nums = []

# Append 100 random number from the range 1-10 to list hundred_nums
hundred_nums = [random.randint(1,10) for index in range(100)]

# Print the sum of hundred_nums list
print(sum(hundred_nums))

# Print the average of hundred_nums
print(sum(hundred_nums)/100)
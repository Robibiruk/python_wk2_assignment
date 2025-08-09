#This demonstrates basic list operations in Python

my_list = []
print(f"Initial my_list (empty): {my_list}")

#new admission

my_list.append("10")
my_list.append("20")
my_list.append("30")
my_list.append("40")
print(f"my_list after new admissions: {my_list}")

#insertion

my_list.insert(1, "15")
print(f"my_list after insertion: {my_list}")

#Extension, adding multiple items

my_list.extend(["50", "60", "70"])
print(f"my_list after extension: {my_list}")

#deletion

my_list.pop(-1)
print(f"my_list after deletion of the last number (using pop): {my_list}")

#Sorting ascending

my_list.sort()
print(f"my_list after sorting in ascending order: {my_list}")

#Finding the index of an item

print(f"Index of '30': {my_list.index('30')}")
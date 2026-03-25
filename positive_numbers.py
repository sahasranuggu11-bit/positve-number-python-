# Program to print all positive numbers from a list

def print_positive_numbers(lst):
    positive_numbers = [num for num in lst if num > 0]
    return positive_numbers

# Example inputs
list1 = [12, -7, 5, 64, -14]
list2 = [12, 14, -95, 3]

# Outputs
print("Output for list1:", print_positive_numbers(list1))
print("Output for list2:", print_positive_numbers(list2))

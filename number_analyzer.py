numbers = []

# Ask the user how many numbers they want to enter
# insures numbers can't be smaller or equal to 0
# prevent program from crashing if input is a string
while True:
    try:
        number_amount = int(input("How many numbers would you like to enter? "))
        if number_amount > 0:
            break
        else:
            print("Please enter a number greater than 0.")
    except ValueError:
        print("Please enter a valid number.")

# Collect the numbers by looping as many times as the total amount of numbers entered
# Insures that a string won't break the program
for i in range(number_amount):
    while True:
        try:
            n = int(input(f"Enter number {i + 1}: "))
            numbers.append(n)
            break
        except ValueError:
            print("Please enter a valid integer.")

# Calculate the sum
def new_sum(numbers):
    total = 0
    for num in numbers: 
        total = total + num
    return total

# Calculate the average
def average(numbers):
    total = new_sum(numbers)
    average = total / len(numbers)
    return average

# Find the largest number
def largest(numbers):
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest

# Find the smallest number
def smallest(numbers):
    smallest = numbers[0]
    for num in numbers:
        if num < smallest:
            smallest = num
    return smallest

# Find even numbers
def even(numbers):
    even_numbers = []
    for num in numbers:
        if num % 2 == 0:
            even_numbers.append(num)
    return even_numbers
    
# Find odd numbers
def odd(numbers):
    odd_numbers = []
    for num in numbers:
        if num % 2 != 0:
            odd_numbers.append(num)
    return odd_numbers

# Find the second-largest number
def second_largest(numbers):
    largest_num = float('-inf')
    second_largest_num = float('-inf')
    for num in numbers:
        if num > largest_num:
            second_largest_num = largest_num
            largest_num = num
        elif num > second_largest_num and num != largest_num:
            second_largest_num = num
    return second_largest_num


print(f"Sum: {new_sum(numbers)}")
print(f"Average: {average(numbers)}")
print(f"Even: {even(numbers)}")
print(f"Odd: {odd(numbers)}")
print(f"Smallest: {smallest(numbers)}")
print(f"Largest: {largest(numbers)}")
print(f"Second Largest: {second_largest(numbers)}")

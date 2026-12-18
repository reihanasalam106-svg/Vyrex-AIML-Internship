
def find_average(numbers):
    total = 0

    for num in numbers:
        total = total + num

    average = total / len(numbers)

    return average


my_numbers = [10, 20, 30, 40, 50]

result = find_average(my_numbers)

print("Numbers:", my_numbers)
print("Average:", result)

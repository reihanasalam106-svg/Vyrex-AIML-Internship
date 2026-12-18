
def find_largest(numbers):
    largest = numbers[0]

    for num in numbers:
        if num > largest:
            largest = num

    return largest


my_numbers = [10, 50, 30, 90, 20]

result = find_largest(my_numbers)

print("Numbers:", my_numbers)
print("Largest Number:", result)

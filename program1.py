
def find_sum(numbers):
    total = 0

    for num in numbers:
        total = total + num

    return total


my_numbers = [10, 20, 30, 40, 50]

result = find_sum(my_numbers)

print("Numbers:", my_numbers)
print("Sum:", result)

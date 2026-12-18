
def find_even_odd(numbers):

    for num in numbers:
        if num % 2 == 0:
            print(num, "is Even")
        else:
            print(num, "is Odd")


my_numbers = [10, 15, 20, 25, 30, 35]

find_even_odd(my_numbers)

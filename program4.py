
def factorial(number):
    result = 1

    for i in range(1, number + 1):
        result = result * i

    return result


num = 5

answer = factorial(num)

print("Number:", num)
print("Factorial:", answer)

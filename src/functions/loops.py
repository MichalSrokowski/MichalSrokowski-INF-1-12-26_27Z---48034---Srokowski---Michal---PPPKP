def sum_to_10():
    # Add the numbers from 1 to 10.
    total = 0
    for number in range(1, 11):
        total += number
    return total


def factorial_12():
    # Multiply the numbers from 1 to 12.
    result = 1
    for number in range(1, 13):
        result *= number
    return result


def count_down_3():
    # Return the numbers from 3 down to 1.
    numbers = []
    for number in range(3, 0, -1):
        numbers.append(number)
    return numbers


def count_digits(number):
    # Count the digits without the sign.
    pass


def multiplication_table(number, limit=10):
    # Return the first limit multiples of number.
    if limit < 1:
        return []
    return [number * index for index in range(1, limit + 1)]


def sum_even(number):
    # Add the even numbers from 1 to number.
    if number < 2:
        return 0

    total = 0
    for value in range(1, number + 1):
        if value % 2 == 0:
            total += value
    return total


def fibonacci(count):
    # Return the first count numbers in the Fibonacci sequence.
    if count < 1:
        return []

    sequence = []
    first, second = 0, 1
    for _ in range(count):
        sequence.append(first)
        first, second = second, first + second
    return sequence


def sum_until_zero(values):
    # Add the numbers in order and stop at the first 0 (use break).
    total = 0
    for value in values:
        if value == 0:
            break
        total += value
    return total


def sum_skipping_negatives(values):
    # Add the numbers, skipping every negative one (use continue).
    total = 0
    for value in values:
        if value < 0:
            continue
        total += value
    return total


def is_prime(number):
    # Return True if number is prime. Numbers below 2 are not prime.
    if number < 2:
        return False

    for divisor in range(2, int(number ** 0.5) + 1):
        if number % divisor == 0:
            break
    else:
        return True
    return False


def positions_of(values, target):
    # Return the indexes where target appears in values.
    positions = []
    for index, value in enumerate(values):
        if value == target:
            positions.append(index)
    return positions


def add_pairwise(left, right):
    # Return the sums of elements at the same position.
    return [left_value + right_value for left_value, right_value in zip(left, right)]


def keys_above(scores, threshold):
    # Return the keys whose value is greater than threshold.
    keys = []
    for key, value in scores.items():
        if value > threshold:
            keys.append(key)
    return keys

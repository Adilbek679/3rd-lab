def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def filter_prime(numbers):
    return [num for num in numbers if is_prime(num)]

raw_input = input("Enter numbers by using spaces: ")
nums = [int(x) for x in raw_input.split()]

print("Prime numbers:", filter_prime(nums))

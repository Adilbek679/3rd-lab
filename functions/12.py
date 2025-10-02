def histogram(numbers):
    for n in numbers:
        print("*" * n)


nums = []
count = int(input("How many numbers do you want to enter? "))
for i in range(count):
    num = int(input(f"Enter number {i+1}: "))
    nums.append(num)

histogram(nums)

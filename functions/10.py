def unique_list(lst):
    unique = []
    for item in lst:
        if item not in unique:
            unique.append(item)
    return unique

nums = input("Enter numbers separated by space: ")
nums = [int(x) for x in nums.split()]   

print("Unique numbers:", unique_list(nums))

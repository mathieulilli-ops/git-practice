# Create a function that finds the maximum in a list
def find_max(numbers):
    if not numbers:
        return None

    max_num = numbers[0]
    for num in numbers:
        if num > max_num:
            max_num = num
    return max_num

# Test
test_list = [3, 7, 2, 9, 1, 5]
print(find_max(test_list))  # Should print 9
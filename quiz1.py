def second_largest(numbers):
    # Remove duplicates to handle cases like [4, 4, 4]
    unique_numbers = list(set(numbers))
    
    # Check if there are at least two unique numbers
    if len(unique_numbers) < 2:
        return None  # No second largest number exists
    
    # Sort in descending order
    unique_numbers.sort(reverse=True)
    
    # Return the second largest
    return unique_numbers[1]


nums = [10, 20, 4, 45, 99]
print("Second largest number:", second_largest(nums))
# arr = [10, 20, 4, 45, 99, 99, 45, 30]

def second_largest(arr):
    first = float("-inf")
    second = float("-inf")
    
    for num in arr:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num
            
            
    return f"Second Largest Element: {second}"

print(second_largest([10, 20, 4, 45, 99, 99, 45, 30]))

# Linear search
def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


arr = [11, 32, 72, 54]

target = int(input("Enter a number to search for: "))

index = linear_search(arr, target)

if index != -1:
    print(f"The number {target} was found at position {index}")
else:
    print(f"The number {target} was not found")


# Binary search
def binary_search(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


arr = [11, 32, 72, 54]

arr.sort()

target = int(input("Enter a number to search for: "))

index = binary_search(arr, target)

if index != -1:
    print(f"The number {target} was found in the sorted array {arr} at position {index}")
else:
    print(f"The number {target} was not found")

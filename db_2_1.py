# Bubble Sort
arr = [11, 32, 72, 54]
n = len(arr)
count = 0

print("Initial array for Bubble Sort:", arr)

for i in range(n):
    for j in range(0, n - i - 1):
        count += 1  # comparison
        if arr[j] > arr[j + 1]:
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
            print(f"Intermediate result: {arr}, steps: {count}")

print(f"Sorted array: {arr}, total steps: {count}")

# Insertion Sort

arr = [11, 32, 72, 54]
count = 0

print("\nInitial array for Insertion Sort:", arr)

for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1
    while j >= 0 and arr[j] > key:
        count += 1  # comparison
        arr[j + 1] = arr[j]
        j -= 1
        print(f"Intermediate result: {arr}, steps: {count}")
    arr[j + 1] = key
    count += 1  # insertion

print(f"Sorted array: {arr}, total steps: {count}")

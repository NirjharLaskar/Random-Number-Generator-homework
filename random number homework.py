import time

m1 = 30269
m2 = 30307
m3 = 30323

seed = int(time.time())

X = seed % m1
Y = seed % m2
Z = seed % m3

def wh_random():
    global X, Y, Z
    X = (171 * X) % m1
    Y = (172 * Y) % m2
    Z = (170 * Z) % m3
    return (X/m1 + Y/m2 + Z/m3) % 1

# Generate 1000 random integers

numbers = [int(wh_random() * 10**6) for _ in range(1000)]


# Quicksort

def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr)//2]
    left  = [x for x in arr if x < pivot]
    mid   = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + mid + quicksort(right)

sorted_inc  = quicksort(numbers)
sorted_dec  = sorted_inc[::-1]

# -------------------------------
# PRINT EVERYTHING
# -------------------------------
print("\n=== RANDOM NUMBERS (1000 values) ===")
for n in numbers:
    print(n)

print("\n=== SORTED INCREASING (1000 values) ===")
for n in sorted_inc:
    print(n)

print("\n=== SORTED DECREASING (1000 values) ===")
for n in sorted_dec:
    print(n)


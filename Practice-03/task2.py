#2.1
def linear_search(a, target):
    checks = 0

    for i in range(len(a)):
        checks += 1

        if a[i] == target:
            return i, checks

    return -1, checks


# Тесттер
a = [10, 20, 30, 40, 50]

print(linear_search(a, 30))
print(linear_search(a, 60))
print(linear_search([], 10))

#2.2

def binary_search(a, target):
    left = 0
    right = len(a) - 1

    checks = 0

    while left <= right:
        mid = (left + right) // 2

        checks += 1

        if a[mid] == target:
            return mid, checks

        elif a[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return -1, checks


a = [2, 5, 8, 12, 16, 23, 38]

print(binary_search(a, 16))
print(binary_search(a, 9))

#2.3

a = [2, 5, 8, 12, 16, 23, 38]

for search in (linear_search, binary_search):
    assert search(a, 16)[0] == 4
    assert search(a, 9)[0] == -1
    assert search([], 2) == (-1, 0)

print("Барлық іздеу тесттері сәтті өтті!")


a = list(range(1, 101))

for target in [100, 101]:
    print(
        target,
        linear_search(a, target),
        binary_search(a, target)
    )

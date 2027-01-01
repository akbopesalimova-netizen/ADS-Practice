#3.1
def insertion_sort(a):
    a = a.copy()

    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1

        a[j + 1] = key

    return a


numbers = [4, 2, 3, 1]

print("Бастапқы тізім:", numbers)
print("Сұрыпталған тізім:", insertion_sort(numbers))

#3.2

def merge(left, right):
    result = []

    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort(a):
    if len(a) <= 1:
        return a.copy()

    mid = len(a) // 2

    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])

    return merge(left, right)


numbers = [4, 2, 3, 1]

print("Бастапқы тізім:", numbers)
print("Сұрыпталған тізім:", merge_sort(numbers))

print(merge([2, 5], [1, 4]))

#3.3

def quick_sort(a):
    if len(a) <= 1:
        return a.copy()

    pivot = a[len(a) // 2]

    smaller = [x for x in a if x < pivot]
    equal = [x for x in a if x == pivot]
    greater = [x for x in a if x > pivot]

    return quick_sort(smaller) + equal + quick_sort(greater)


numbers = [4, 1, 3, 3, 2]

print("Бастапқы тізім:", numbers)
print("Сұрыпталған тізім:", quick_sort(numbers))

#3.4

cases = [
    [],
    [7],
    [4, 2, 3, 1],
    [3, 1, 3, -2],
    [5, 5, 5]
]

for sort in (insertion_sort, merge_sort, quick_sort):

    for a in cases:
        original = a.copy()

        result = sort(a)

        assert result == sorted(original)
        assert result is not a
        assert a == original

print("Барлық сұрыптау тесттері сәтті өтті!")

#3.5

from random import Random
from timeit import repeat


def measure_time(func, a):
    times = repeat(
        lambda: func(a),
        repeat=3,
        number=5
    )

    return min(times) / 5 * 1_000_000


rng = Random(42)

for n in [100, 1000]:

    a = [rng.randint(-1000, 1000) for _ in range(n)]

    print("n =", n)

    for sort in (insertion_sort, merge_sort, quick_sort):
        print(sort.__name__, measure_time(sort, a))

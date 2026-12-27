def algorithm_a(n):
    return n + 1

def algorithm_b(n):
    count = 0
    i = 1
    while i < n:
        i *= 2
        count += 1
    return count
def algorithm_c(n):
    count = 0
    for i in range(n):
        count += 1
    return count

def algorithm_d(n):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count
print("A:", algorithm_a(12))
print("B:", algorithm_b(12))
print("C:", algorithm_c(12))
print("D:", algorithm_d(12))

print("B, n=100:", algorithm_b(100))        
from timeit import repeat

def measure_time(func, n, number):
    times = repeat(
        lambda: func(n),
        repeat=3,
        number=number
    )
    return min(times) / number * 1_000_000
for n in [100, 200, 400]:
    print("n =", n)
    print("A:", measure_time(algorithm_a, n, 1000))
    print("B:", measure_time(algorithm_b, n, 1000))
    print("C:", measure_time(algorithm_c, n, 100))
    print("D:", measure_time(algorithm_d, n, 5))
        
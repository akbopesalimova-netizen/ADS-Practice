
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


def recursive_sum(n):
    if n == 0:
        return 0
    return n + recursive_sum(n - 1)


# Тесттер
assert factorial(0) == 1
assert factorial(3) == 6

assert recursive_sum(0) == 0
assert recursive_sum(3) == 6

print("Барлық тест сәтті өтті!")
print("factorial(3) =", factorial(3))
print("recursive_sum(3) =", recursive_sum(3))

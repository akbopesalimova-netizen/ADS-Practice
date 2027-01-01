#4.1
def swap(s):
    if len(s) >= 2:
        s[-1], s[-2] = s[-2], s[-1]


def push(src, dst):
    if src:
        dst.append(src.pop())


def rotate(s):
    if len(s) >= 2:
        s.insert(0, s.pop())


def reverse_rotate(s):
    if len(s) >= 2:
        s.append(s.pop(0))


# Тесттер

a = [3, 1, 2]

swap(a)
assert a == [3, 2, 1]

a, b = [3, 1, 2], []

push(a, b)
assert a == [3, 1] and b == [2]

a = [3, 1, 2]

rotate(a)
assert a == [2, 3, 1]

reverse_rotate(a)
assert a == [3, 1, 2]

print("Барлық стек амалдары дұрыс орындалды!")

#4.2

A, B = [3, 2, 1], []

# 1-қадам: A-дан B-ға элемент ауыстыру
push(A, B)
print("1-қадам:", "A =", A, "B =", B)

# 2-қадам: A стегіндегі екі элементті ауыстыру
swap(A)
print("2-қадам:", "A =", A, "B =", B)

# 3-қадам: B-дан A-ға элемент қайтару
push(B, A)
print("3-қадам:", "A =", A, "B =", B)

# 4-қадам: A стегін айналдыру
rotate(A)
print("4-қадам:", "A =", A, "B =", B)

#4.3

def checker(original, a, b):
    return a == sorted(original) and b == []


# Соңғы стектер
A = [1, 2, 3]
B = []

# Тексеру
assert checker([3, 2, 1], A, B)

print("Swap Sort дұрыс орындалды!")
print("A =", A)
print("B =", B)

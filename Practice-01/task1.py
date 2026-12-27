def count_positive(a):
    count = 0
    for x in a:
        if x > 0:
            count += 1
    return count
print(count_positive([]))
print(count_positive([-5, -2, -8]))
print(count_positive([-4, 3, 0, 8, -1, 2]))
print(count_positive([-3, 5, 0, 7, -2, 4]))
     
a = map(int, input().split())
min_odd = 0

for x in a:
    if x % 2 != 0:
        if min_odd == 0 or x < min_odd:
            min_odd = x

print(min_odd)

a = map(int, input().split())
m = 1001

for x in a:
    if 0 < x < m:
        m = x

print(m)

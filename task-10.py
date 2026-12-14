a = list(map(int, input().split()))
x = int(input())

pos = 1
for height in a:
    if height >= x:
        pos += 1
    else:
        break

print(pos)

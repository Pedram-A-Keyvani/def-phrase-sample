import sys

size = int(sys.stdin.readline())
total = 0
for n in range(1, size + 1):
    total = total - n if total > n else total + n + 7
print(total)

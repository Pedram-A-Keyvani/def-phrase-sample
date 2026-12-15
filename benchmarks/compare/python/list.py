import sys

size = int(sys.stdin.readline())
items = []
for n in range(1, size + 1):
    items.append(n)
print(len(items))
print(sum(items))
print(max(items))

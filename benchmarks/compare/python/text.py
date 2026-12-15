import sys

data = sys.stdin.readline().rstrip('\n')
parts = [part.strip() for part in data.split(',')]
swapped = data.replace(',', '; ')
print(len(parts))
print(len(swapped))

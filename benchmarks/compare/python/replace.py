import sys

data = sys.stdin.readline().rstrip('\n')
swapped = data.replace(',', '; ')
print(len(swapped))

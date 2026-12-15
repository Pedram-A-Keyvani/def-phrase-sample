import sys

found = sys.stdin.readline().split()
letters = 0
for word in found:
    letters += len(word)
print(len(found))
print(letters)

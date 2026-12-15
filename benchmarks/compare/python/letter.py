import sys

found = 0
for word in sys.stdin.readline().split():
    found += ord(word[1])
    found += len(word.strip())
print(found)

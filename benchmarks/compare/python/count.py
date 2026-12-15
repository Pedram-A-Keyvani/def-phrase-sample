import sys

counts = {}
for word in sys.stdin.readline().split():
    counts[word] = counts.get(word, 0) + 1
print(len(counts))
print(counts['w7'])
print(counts['w500'])

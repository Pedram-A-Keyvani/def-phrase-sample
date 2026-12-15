import json
import sys

data = sys.stdin.readline().rstrip('\n')
rows = []
for word in data.split():
    rows.append({'word': word})
print(len(json.dumps(rows)))
print(len(json.dumps(data)))

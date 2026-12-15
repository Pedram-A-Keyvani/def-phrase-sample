const { readLine, wordsOf } = require('./line');

const counts = new Map();
for (const word of wordsOf(readLine())) counts.set(word, (counts.get(word) || 0) + 1);
console.log(counts.size);
console.log(counts.get('w7'));
console.log(counts.get('w500'));

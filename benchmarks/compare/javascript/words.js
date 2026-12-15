const { readLine, letters, wordsOf } = require('./line');

const found = wordsOf(readLine());
let total = 0;
for (const word of found) total += letters(word);
console.log(found.length);
console.log(total);

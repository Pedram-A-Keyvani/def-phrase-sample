const { readLine, letters, wordsOf } = require('./line');

let found = 0;
for (const word of wordsOf(readLine())) {
  const first = word.codePointAt(0) > 0xffff ? 2 : 1;
  found += word.codePointAt(first);
  found += letters(word.trim());
}
console.log(found);

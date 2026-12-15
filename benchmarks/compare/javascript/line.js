// What the benchmarks share: the line given, and how many letters a text has.
const fs = require('fs');

// the line given, without its newline
exports.readLine = () => {
  const all = fs.readFileSync(0, 'utf8');
  const end = all.indexOf('\n');
  return end < 0 ? all : all.slice(0, end);
};

// how many letters (Unicode characters) a text has: a pair of UTF-16 halves is one
exports.letters = text => {
  let n = 0;
  for (let i = 0; i < text.length; i++) {
    const unit = text.charCodeAt(i);
    if (unit < 0xdc00 || unit > 0xdfff) n++;
  }
  return n;
};

// the words of a text, split at spaces
exports.wordsOf = text => text.split(/\s+/).filter(word => word !== '');

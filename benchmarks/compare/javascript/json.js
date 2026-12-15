const { readLine, letters, wordsOf } = require('./line');

const named = { '"': '\\"', '\\': '\\\\', '\n': '\\n', '\r': '\\r', '\t': '\\t', '\b': '\\b', '\f': '\\f' };

// a text as JSON writes it, in quotes: letters outside ASCII as \uXXXX
function jsonText(text) {
  let out = '"';
  for (let i = 0; i < text.length; i++) {
    const c = text[i], unit = text.charCodeAt(i);
    if (named[c]) out += named[c];
    else if (unit >= 32 && unit < 127) out += c;
    else out += '\\u' + unit.toString(16).padStart(4, '0');
  }
  return out + '"';
}

const data = readLine();
const rows = [];
for (const word of wordsOf(data)) rows.push({ word });
const shown = rows.map(row => '{' + Object.entries(row).map(([name, value]) => jsonText(name) + ': ' + jsonText(value)).join(', ') + '}');
console.log(letters('[' + shown.join(', ') + ']'));
console.log(letters(jsonText(data)));

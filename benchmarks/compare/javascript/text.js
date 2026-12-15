const { readLine, letters } = require('./line');

const data = readLine();
const parts = data.split(',').map(part => part.trim());
const swapped = data.replaceAll(',', '; ');
console.log(parts.length);
console.log(letters(swapped));

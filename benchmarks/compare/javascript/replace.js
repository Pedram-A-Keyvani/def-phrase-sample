const { readLine, letters } = require('./line');

const swapped = readLine().replaceAll(',', '; ');
console.log(letters(swapped));

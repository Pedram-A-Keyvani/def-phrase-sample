const { readLine } = require('./line');

const size = Number(readLine());
const items = [];
for (let n = 1; n <= size; n++) items.push(n);
let sum = 0, largest = items[0];
for (const item of items) {
  sum += item;
  if (item > largest) largest = item;
}
console.log(items.length);
console.log(sum);
console.log(largest);

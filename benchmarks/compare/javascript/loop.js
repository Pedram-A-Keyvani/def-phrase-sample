const { readLine } = require('./line');

const size = Number(readLine());
let total = 0;
for (let n = 1; n <= size; n++) total = total > n ? total - n : total + n + 7;
console.log(total);

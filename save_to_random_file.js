const fs = require('fs');
const { filterEvenNumbers } = require('./filter_even.js');

// 示例输入数组
const inputArray = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];

// 过滤偶数
const evenNumbers = filterEvenNumbers(inputArray);

// 生成随机文件名
const randomFileName = `output_${Math.floor(Math.random() * 1000000)}.txt`;

// 将结果写入随机命名的文件
fs.writeFileSync(randomFileName, evenNumbers.join(', '));
console.log(`Filtered even numbers saved to ${randomFileName}`);

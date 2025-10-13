// 定义一个函数来过滤数组中的偶数
function filterEvenNumbers(inputArray) {
    // 使用 Array.filter() 方法和模运算符 (%) 来判断偶数
    return inputArray.filter(num => num % 2 === 0);
}

// 导出函数以便在其他地方使用
module.exports = { filterEvenNumbers };

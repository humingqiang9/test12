open System

// Пример обработки списка чисел: вычисление суммы
let numbers = [1; 2; 3; 4; 5]
let sum = List.sum numbers

[<EntryPoint>]
let main argv =
    printfn "Список чисел: %A" numbers
    printfn "Сумма чисел: %d" sum
    0
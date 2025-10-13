// Программа на F# для обработки списка чисел
// Вычисляет сумму квадратов четных чисел в списке

open System

// Определение списка чисел
let numbers = [1; 2; 3; 4; 5; 6; 7; 8; 9; 10]

// Функция для обработки списка
let processNumbers lst =
    lst
    |> List.filter (fun x -> x % 2 = 0)  // Фильтруем четные числа
    |> List.map (fun x -> x * x)         // Возводим в квадрат
    |> List.sum                          // Суммируем

[<EntryPoint>]
let main argv =
    let result = processNumbers numbers
    printfn "Сумма квадратов четных чисел: %d" result
    0
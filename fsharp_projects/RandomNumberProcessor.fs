open System
open System.IO

// Функция для генерации случайного имени файла
let getRandomFileName extension =
    Path.GetRandomFileName() + extension

// Функция для обработки списка чисел
let processNumbers numbers =
    numbers
    |> List.filter (fun x -> x % 2 = 0) // Фильтруем четные числа
    |> List.map (fun x -> x * x)         // Возводим в квадрат

// Входной список чисел
let inputNumbers = [1; 2; 3; 4; 5; 6; 7; 8; 9; 10]

// Обрабатываем список
let processedNumbers = processNumbers inputNumbers

// Генерируем случайное имя файла
let outputFileName = getRandomFileName ".txt"

// Сохраняем результат в файл
File.WriteAllLines(outputFileName, processedNumbers |> List.map string)

printfn "Обработанный список: %A" processedNumbers
printfn "Результат сохранен в файл: %s" outputFileName

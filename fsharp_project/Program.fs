open System

// Пример списка чисел
let numbers = [1; 2; 3; 4; 5; 6; 7; 8; 9; 10]

// Функция для обработки списка: например, возведение в квадрат и фильтрация четных
let processNumbers lst =
    lst
    |> List.map (fun x -> x * x)
    |> List.filter (fun x -> x % 2 = 0)

[<EntryPoint>]
let main argv =
    let processedNumbers = processNumbers numbers
    let resultString = String.concat ", " (List.map string processedNumbers)
    
    // Генерация случайного имени файла
    let random = Random()
    let fileName = sprintf "output_%d.txt" (random.Next(1000, 9999))
    
    // Сохранение результата в файл
    System.IO.File.WriteAllText(fileName, resultString)
    printfn "Результат обработки: %s" resultString
    printfn "Сохранено в файл: %s" fileName
    0
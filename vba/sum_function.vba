' Функция для вычисления суммы ячеек в заданном диапазоне
Function SumCells(rng As Range) As Double
    ' Используем встроенную функцию Application.WorksheetFunction.Sum для вычисления суммы
    SumCells = Application.WorksheetFunction.Sum(rng)
End Function
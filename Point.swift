import Foundation

/// Структура, представляющая точку в двумерном пространстве.
struct Point {
    var x: Double
    var y: Double
    
    /// Инициализирует точку с заданными координатами.
    /// - Parameters:
    ///   - x: Координата x.
    ///   - y: Координата y.
    init(x: Double, y: Double) {
        self.x = x
        self.y = y
    }
}

// Пример использования:
let origin = Point(x: 0.0, y: 0.0)
let pointA = Point(x: 3.5, y: 7.2)

print("Начало координат: (\(origin.x), \(origin.y))")
print("Точка A: (\(pointA.x), \(pointA.y))")

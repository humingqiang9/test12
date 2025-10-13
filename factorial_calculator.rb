# frozen_string_literal: true

# Модуль для вычисления факториала
module FactorialCalculator
  # Вычисляет факториал заданного неотрицательного целого числа.
  # @param n [Integer] неотрицательное целое число
  # @return [Integer] факториал числа n
  # @raise [ArgumentError] если n отрицательно или не является целым числом
  def self.factorial(n)
    raise ArgumentError, "Число должно быть неотрицательным целым числом" unless n.is_a?(Integer) && n >= 0

    # Базовые случаи
    return 1 if n <= 1

    # Рекурсивное вычисление
    n * factorial(n - 1)
  end
end

# Пример использования
if __FILE__ == $0
  puts FactorialCalculator.factorial(5) # Выводит: 120
  puts FactorialCalculator.factorial(0) # Выводит: 1
  puts FactorialCalculator.factorial(1) # Выводит: 1
end
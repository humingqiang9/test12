object RandomFunction {
  def sumList(numbers: List[Int]): Int = numbers match {
    case Nil => 0
    case head :: tail => head + sumList(tail)
  }

  // Пример использования
  def main(args: Array[String]): Unit = {
    val exampleList = List(1, 2, 3, 4, 5)
    println(s"Сумма $exampleList = ${sumList(exampleList)}")
  }
}
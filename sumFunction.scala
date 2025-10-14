object SumFunction {
  // Функция для суммирования списка чисел
  def sumList(numbers: List[Int]): Int = {
    numbers match {
      case Nil => 0
      case head :: tail => head + sumList(tail)
    }
  }

  def main(args: Array[String]): Unit = {
    val myList = List(1, 2, 3, 4, 5)
    val result = sumList(myList)
    println(s"Сумма элементов списка $myList равна $result")
  }
}
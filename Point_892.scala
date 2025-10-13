// 定义一个表示坐标点的样例类
case class Point(x: Double, y: Double)

object PointApp extends App {
  // 创建一个 Point 实例
  val point = Point(3.5, 7.2)
  println(s"Created point: $point")

  // 样例类自动生成了 copy 方法
  val pointShifted = point.copy(x = point.x + 1.0)
  println(s"Shifted point: $pointShifted")
}
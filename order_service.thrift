namespace java com.example.orderservice

// Определение типа данных для элемента заказа
struct OrderItem {
  1: i32 productId,
  2: string name,
  3: i32 quantity,
  4: double price
}

// Определение типа данных для заказа
struct Order {
  1: i32 orderId,
  2: string customerName,
  3: list<OrderItem> items,
  4: double totalAmount,
  5: string status
}

// Определение исключения для ошибок
exception OrderNotFoundException {
  1: string message
}

// Определение сервиса
service OrderService {
  // Метод для создания заказа
  Order createOrder(1: string customerName, 2: list<OrderItem> items) throws (1: OrderNotFoundException e),

  // Метод для получения заказа по ID
  Order getOrder(1: i32 orderId) throws (1: OrderNotFoundException e),

  // Метод для обновления статуса заказа
  bool updateOrderStatus(1: i32 orderId, 2: string newStatus) throws (1: OrderNotFoundException e),

  // Метод для получения всех заказов
  list<Order> getAllOrders()
}
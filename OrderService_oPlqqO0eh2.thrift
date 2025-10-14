// OrderService.thrift

// Структура для элемента заказа
struct OrderItem {
  1: required i64 productId,
  2: required i32 quantity,
  3: required double price,
}

// Структура для заказа
struct Order {
  1: required i64 orderId,
  2: required list<OrderItem> items,
  3: required string customerEmail,
  4: optional string shippingAddress,
  5: required string status = "PENDING", // Возможные статусы: PENDING, CONFIRMED, SHIPPED, DELIVERED, CANCELLED
}

// Исключение для ошибок
exception OrderException {
  1: string message,
}

// Сервис обработки заказов
service OrderService {

  // Создать новый заказ
  Order createOrder(1: Order order) throws (1: OrderException oex),

  // Получить информацию о заказе по ID
  Order getOrder(1: i64 orderId) throws (1: OrderException oex),

  // Обновить статус заказа
  void updateOrderStatus(1: i64 orderId, 2: string status) throws (1: OrderException oex),

  // Отменить заказ
  void cancelOrder(1: i64 orderId) throws (1: OrderException oex),
}
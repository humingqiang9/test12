namespace py order_service
namespace java order_service

// Типы ошибок
exception InvalidOrderException {
  1: string message
}

exception OrderNotFoundException {
  1: string message
}

// Структура заказа
struct Order {
  1: i64 id,
  2: string customer_name,
  3: list<string> items,
  4: double total_amount,
  5: string status
}

// Основной сервис
service OrderService {
  // Создать новый заказ
  Order createOrder(1: Order order) throws (1: InvalidOrderException e),

  // Получить заказ по ID
  Order getOrder(1: i64 id) throws (1: OrderNotFoundException e),

  // Обновить статус заказа
  void updateOrderStatus(1: i64 id, 2: string new_status) throws (1: OrderNotFoundException e, 2: InvalidOrderException e),

  // Удалить заказ
  void deleteOrder(1: i64 id) throws (1: OrderNotFoundException e)
}
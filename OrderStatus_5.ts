// 定义一个TypeScript枚举表示订单状态
export enum OrderStatus {
  Pending = 'PENDING',      // 待处理
  Confirmed = 'CONFIRMED',  // 已确认
  Shipped = 'SHIPPED',      // 已发货
  Delivered = 'DELIVERED',  // 已送达
  Cancelled = 'CANCELLED'   // 已取消
}

// 示例：如何使用该枚举
const currentOrderStatus: OrderStatus = OrderStatus.Pending;

console.log(`当前订单状态是: ${currentOrderStatus}`);
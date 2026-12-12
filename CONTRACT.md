# API Gateway contract

- `GET /health`: liveness check.
- `POST /checkout`: accepts customer_id, product_id, quantity, amount and optional coupon_code, then delegates to Orders.
- When coupon_code is supplied, the checkout feature is expected to apply the discount to the order total before payment and include the discount in the customer confirmation.
- Orders service base URL is configured with `ORDERS_URL` (default port 8002).

Cross-repository flow: Client -> API Gateway -> Orders -> Inventory + Payments -> Notifications.

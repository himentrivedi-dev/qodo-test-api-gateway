# API Gateway contract

- `GET /health`: liveness check.
- `POST /checkout`: accepts customer_id, product_id, quantity, amount and delegates to Orders.
- Orders service base URL is configured with `ORDERS_URL` (default port 8002).

Cross-repository flow: Client -> API Gateway -> Orders -> Inventory + Payments -> Notifications.

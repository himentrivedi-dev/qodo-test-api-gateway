# API Gateway contract

- `GET /health`: liveness check.
- `POST /checkout`: accepts customer_id, product_id, quantity, amount and delegates to Orders.
- If the Orders request times out while waiting for a response, the Gateway retries the POST once.
- If Orders responds with HTTP 502, 503 or 504, the Gateway retries the POST once.
- Orders service base URL is configured with `ORDERS_URL` (default port 8002).

Cross-repository flow: Client -> API Gateway -> Orders -> Inventory + Payments -> Notifications.

# API Gateway

Entry point for the Qodo multi-repository microservices exercise.

## Run
```bash
pip install -r requirements.txt
uvicorn app:app --port 8001
```

## Dependencies
- Calls `qodo-test-orders` at `POST /orders`.
- Exposes `POST /checkout` to clients.
- Configure `ORDERS_URL` to point to the Orders service.

System flow: Client -> API Gateway -> Orders -> Inventory -> Payments -> Notifications.

See [CONTRACT.md](CONTRACT.md).

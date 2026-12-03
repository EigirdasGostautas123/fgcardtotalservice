# Card Total Check Microservice

Independent stateless Flask service for the Task A batch-wide card-total rule.

- `GET /health` returns `{"status":"ok"}`.
- `POST /check` accepts `{"items":"amount-card-country,..."}`.
- `CARD_TOTAL_LIMIT` is read from the environment (default configured as `8400` in the container).
- If the sum for a card across the batch is greater than the limit, every transaction on that card returns `card total over limit`.
- Missing `items` returns HTTP 400.

Run locally with `CARD_TOTAL_LIMIT=8400 python app.py` after installing `requirements.txt`.

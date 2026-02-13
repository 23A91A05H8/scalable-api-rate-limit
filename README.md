🚀 Scalable API with Rate Limiting & Observability

This project is a production-grade backend API that demonstrates advanced backend engineering concepts including rate limiting, structured logging, metrics collection, and observability using Docker Compose, Redis, Prometheus, and Grafana.

It is designed to be scalable, testable, and observable, following industry best practices.

📌 Features

✅ RESTful API built with Flask

✅ Token Bucket rate limiting using Redis

✅ Per-IP rate limiting with proper HTTP headers

✅ Structured JSON logging

✅ Prometheus metrics exposed at /metrics

✅ Grafana dashboards for visualization

✅ Docker multi-stage build

✅ Docker Compose for local orchestration

✅ 94% test coverage using pytest

✅ Health checks for all services

🛠️ Tech Stack

Backend: Flask (Python)

Rate Limiting Store: Redis

Metrics: Prometheus

Dashboards: Grafana

Containerization: Docker & Docker Compose

Testing: pytest, pytest-cov

📂 Project Structure
scalable-api-rate-limit/
│
├── app/
│   ├── main.py
│   ├── routes/
│   │   ├── products.py
│   │   └── protected.py
│   ├── middleware/
│   │   └── rate_limiter.py
│   └── utils/
│       └── redis_client.py
│
├── tests/
│   └── test_api.py
│
├── docker-compose.yml
├── Dockerfile
├── prometheus.yml
├── .env.example
└── README.md

⚙️ Environment Variables

Create a .env file based on .env.example.

.env.example
REDIS_HOST=redis
REDIS_PORT=6379
RATE_LIMIT=5
RATE_LIMIT_WINDOW=60

▶️ Running the Project (Docker)
1️⃣ Start all services
docker compose up --build


This will start:

API → http://localhost:8080

Redis → 6379

Prometheus → http://localhost:9090

Grafana → http://localhost:3000

🔍 API Endpoints
🔹 Health Check
GET /api/status


Response

{
  "status": "ok",
  "service": "scalable-api"
}

🔹 Create Product
POST /api/products
Content-Type: application/json


Body

{
  "name": "Laptop",
  "price": 75000,
  "description": "Gaming laptop"
}


Response: 201 Created

🔹 Get Products
GET /api/products

🔹 Protected Action (Rate Limited)
POST /api/protected-action


Limit: 5 requests per 60 seconds per IP

On limit exceeded

HTTP/1.1 429 Too Many Requests
X-RateLimit-Limit: 5
X-RateLimit-Remaining: 0
X-RateLimit-Reset: 42

📊 Observability
🔹 Prometheus Metrics

Metrics endpoint:

GET /metrics


Example metrics:

api_requests_total

rate_limit_hits_total

Prometheus UI:

http://localhost:9090

🔹 Grafana Dashboards

Grafana UI:

http://localhost:3000


Login

Username: admin

Password: admin

Configure Prometheus as a data source:

http://prometheus:9090


Example query:

api_requests_total

🧪 Running Tests
Install dependencies (local run)
python -m pip install pytest pytest-cov

Run tests with coverage
python -m pytest --cov=app --cov-report=term-missing

✅ Test Result

All tests pass

94% coverage

🧠 Key Learnings

Designing resilient APIs

Implementing rate limiting algorithms

Using Redis for shared state

Observability with Prometheus & Grafana

Writing testable backend code

Dockerizing production services

🏁 Conclusion

This project demonstrates real-world backend engineering skills required for scalable systems and high-quality production APIs.
It is suitable for portfolio showcase, interviews, and advanced backend roles.
from flask import Flask, jsonify
import logging
from pythonjsonlogger import jsonlogger
from prometheus_client import Counter, generate_latest, CONTENT_TYPE_LATEST

from app.routes.products import products_bp
from app.routes.protected import protected_bp

# =======================
# PROMETHEUS METRICS
# (DEFINE ONCE ONLY)
# =======================

REQUEST_COUNT = Counter(
    "api_requests_total",
    "Total number of API requests",
    ["method", "endpoint"]
)

RATE_LIMIT_HITS = Counter(
    "rate_limit_hits_total",
    "Total number of rate limit hits"
)


def create_app():
    app = Flask(__name__)

    # Enable testing flag for pytest
    app.config["TESTING"] = True
    app.config["REQUEST_COUNT"] = REQUEST_COUNT
    app.config["RATE_LIMIT_HITS"] = RATE_LIMIT_HITS

    # ---------- Structured Logging ----------
    handler = logging.StreamHandler()
    formatter = jsonlogger.JsonFormatter(
        "%(asctime)s %(levelname)s %(message)s %(pathname)s"
    )
    handler.setFormatter(formatter)

    root_logger = logging.getLogger()
    root_logger.handlers = []
    root_logger.addHandler(handler)
    root_logger.setLevel(logging.INFO)

    # ---------- Blueprints ----------
    app.register_blueprint(products_bp)
    app.register_blueprint(protected_bp)

    # ---------- Health ----------
    @app.route("/api/status", methods=["GET"])
    def status():
        REQUEST_COUNT.labels("GET", "/api/status").inc()
        return jsonify({"status": "ok", "service": "scalable-api"}), 200

    # ---------- Metrics ----------
    @app.route("/metrics", methods=["GET"])
    def metrics():
        return generate_latest(), 200, {
            "Content-Type": CONTENT_TYPE_LATEST
        }

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)

import time
import os
from functools import wraps
from flask import request, jsonify, current_app
from app.utils.redis_client import redis_client

RATE_LIMIT = int(os.getenv("RATE_LIMIT", 5))
WINDOW = int(os.getenv("RATE_LIMIT_WINDOW", 60))

# 🔥 In-memory store for testing
_test_store = {}


def token_bucket_limit():
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            try:
                client_ip = request.remote_addr or "unknown"
                key = f"rate_limit:{client_ip}"
                now = int(time.time())

                # ✅ Use in-memory store during tests
                if current_app.config.get("TESTING"):
                    bucket = _test_store.get(key)

                    if not bucket:
                        _test_store[key] = {
                            "tokens": RATE_LIMIT - 1,
                            "last_refill": now
                        }
                        return func(*args, **kwargs)

                    tokens = bucket["tokens"]
                    last_refill = bucket["last_refill"]

                    elapsed = now - last_refill
                    refill = (elapsed * RATE_LIMIT) // WINDOW
                    tokens = min(RATE_LIMIT, tokens + refill)

                    if tokens <= 0:
                        reset = max(WINDOW - elapsed, 0)
                        return jsonify({
                            "error": "Rate limit exceeded"
                        }), 429, {
                            "X-RateLimit-Limit": str(RATE_LIMIT),
                            "X-RateLimit-Remaining": "0",
                            "X-RateLimit-Reset": str(reset)
                        }

                    tokens -= 1
                    _test_store[key] = {
                        "tokens": tokens,
                        "last_refill": now
                    }

                    return func(*args, **kwargs)

                # ✅ Production Redis logic
                bucket = redis_client.hgetall(key)

                if not bucket:
                    redis_client.hset(key, mapping={
                        "tokens": RATE_LIMIT - 1,
                        "last_refill": now
                    })
                    redis_client.expire(key, WINDOW)
                    return func(*args, **kwargs)

                tokens = int(bucket.get("tokens", 0))
                last_refill = int(bucket.get("last_refill", now))

                elapsed = now - last_refill
                refill = (elapsed * RATE_LIMIT) // WINDOW
                tokens = min(RATE_LIMIT, tokens + refill)

                if tokens <= 0:
                    reset = max(WINDOW - elapsed, 0)
                    current_app.config["RATE_LIMIT_HITS"].inc()

                    return jsonify({
                        "error": "Rate limit exceeded"
                    }), 429, {
                        "X-RateLimit-Limit": str(RATE_LIMIT),
                        "X-RateLimit-Remaining": "0",
                        "X-RateLimit-Reset": str(reset)
                    }

                tokens -= 1
                redis_client.hset(key, mapping={
                    "tokens": tokens,
                    "last_refill": now
                })

                return func(*args, **kwargs)

            except Exception as e:
                return jsonify({
                    "error": "Rate limiter failure",
                    "details": str(e)
                }), 500

        return wrapper
    return decorator

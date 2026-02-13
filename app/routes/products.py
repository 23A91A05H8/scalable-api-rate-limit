from flask import Blueprint, request, jsonify, current_app

products_bp = Blueprint("products", __name__)

# In-memory product store
PRODUCTS = []


def validate_product(data):
    errors = []

    if "name" not in data or not isinstance(data["name"], str):
        errors.append("Product name must be a string")

    if "price" not in data or not isinstance(data["price"], (int, float)):
        errors.append("Product price must be a number")
    elif data["price"] <= 0:
        errors.append("Product price must be greater than zero")

    return errors


@products_bp.route("/api/products", methods=["POST"])
def create_product():
    data = request.get_json(silent=True)

    if not data:
        return jsonify({"error": "Invalid JSON body"}), 400

    errors = validate_product(data)
    if errors:
        current_app.logger.warning("Product validation failed", extra={"errors": errors})
        return jsonify({"errors": errors}), 400

    product = {
        "name": data["name"],
        "description": data.get("description", ""),
        "price": data["price"],
    }

    PRODUCTS.append(product)
    current_app.logger.info("Product created", extra={"product": product})

    return jsonify(product), 201


@products_bp.route("/api/products", methods=["GET"])
def list_products():
    current_app.logger.info("Products fetched", extra={"count": len(PRODUCTS)})
    return jsonify(PRODUCTS), 200

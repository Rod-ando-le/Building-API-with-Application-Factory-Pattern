# app/blueprints/customer/routes.py
from flask import request, jsonify
from marshmallow import ValidationError
from sqlalchemy import select

from app.blueprints.customer import customer_bp
from app.blueprints.customer.schemas import customer_schema, customers_schema
from app.models import db, Customer


# CREATE a new customer
@customer_bp.route("/", methods=["POST"])
def create_customer():
    try:
        data = customer_schema.load(request.json)
    except ValidationError as err:
        return jsonify(err.messages), 400

    new_customer = Customer(
        name=data["name"],
        email=data["email"],
        phone=data.get("phone"),
    )
    db.session.add(new_customer)
    db.session.commit()
    return customer_schema.jsonify(new_customer), 201


# READ all customers
@customer_bp.route("/", methods=["GET"])
def get_customers():
    customers = db.session.execute(select(Customer)).scalars().all()
    return customers_schema.jsonify(customers), 200


# READ a single customer
@customer_bp.route("/<int:id>", methods=["GET"])
def get_customer(id):
    customer = db.session.get(Customer, id)
    if not customer:
        return jsonify({"message": "Customer not found"}), 404
    return customer_schema.jsonify(customer), 200


# UPDATE a customer
@customer_bp.route("/<int:id>", methods=["PUT"])
def update_customer(id):
    customer = db.session.get(Customer, id)
    if not customer:
        return jsonify({"message": "Customer not found"}), 404

    try:
        data = customer_schema.load(request.json)
    except ValidationError as err:
        return jsonify(err.messages), 400

    customer.name = data["name"]
    customer.email = data["email"]
    customer.phone = data.get("phone")
    db.session.commit()
    return customer_schema.jsonify(customer), 200


# DELETE a customer
@customer_bp.route("/<int:id>", methods=["DELETE"])
def delete_customer(id):
    customer = db.session.get(Customer, id)
    if not customer:
        return jsonify({"message": "Customer not found"}), 404

    db.session.delete(customer)
    db.session.commit()
    return jsonify({"message": f"Customer {id} deleted"}), 200

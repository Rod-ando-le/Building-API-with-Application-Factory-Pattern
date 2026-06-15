# app/blueprints/service_ticket/routes.py
from flask import request, jsonify
from marshmallow import ValidationError
from sqlalchemy import select

from app.blueprints.service_ticket import service_ticket_bp
from app.blueprints.service_ticket.schemas import (
    service_ticket_schema,
    service_tickets_schema,
)
from app.models import db, ServiceTicket, Mechanic, Customer


# CREATE a new service ticket
@service_ticket_bp.route("/", methods=["POST"])
def create_service_ticket():
    try:
        data = service_ticket_schema.load(request.json)
    except ValidationError as err:
        return jsonify(err.messages), 400

    # Make sure the customer exists
    customer = db.session.get(Customer, data["customer_id"])
    if not customer:
        return jsonify({"message": "Customer not found"}), 404

    new_ticket = ServiceTicket(
        VIN=data["VIN"],
        service_date=data["service_date"],
        service_desc=data.get("service_desc"),
        customer_id=data["customer_id"],
    )
    db.session.add(new_ticket)
    db.session.commit()
    return service_ticket_schema.jsonify(new_ticket), 201


# ASSIGN a mechanic to a ticket (uses the relationship like a list)
@service_ticket_bp.route(
    "/<int:ticket_id>/assign-mechanic/<int:mechanic_id>", methods=["PUT"]
)
def assign_mechanic(ticket_id, mechanic_id):
    ticket = db.session.get(ServiceTicket, ticket_id)
    mechanic = db.session.get(Mechanic, mechanic_id)

    if not ticket:
        return jsonify({"message": "Service ticket not found"}), 404
    if not mechanic:
        return jsonify({"message": "Mechanic not found"}), 404
    if mechanic in ticket.mechanics:
        return jsonify({"message": "Mechanic already assigned to this ticket"}), 400

    ticket.mechanics.append(mechanic)
    db.session.commit()
    return service_ticket_schema.jsonify(ticket), 200


# REMOVE a mechanic from a ticket
@service_ticket_bp.route(
    "/<int:ticket_id>/remove-mechanic/<int:mechanic_id>", methods=["PUT"]
)
def remove_mechanic(ticket_id, mechanic_id):
    ticket = db.session.get(ServiceTicket, ticket_id)
    mechanic = db.session.get(Mechanic, mechanic_id)

    if not ticket:
        return jsonify({"message": "Service ticket not found"}), 404
    if not mechanic:
        return jsonify({"message": "Mechanic not found"}), 404
    if mechanic not in ticket.mechanics:
        return jsonify({"message": "Mechanic is not assigned to this ticket"}), 400

    ticket.mechanics.remove(mechanic)
    db.session.commit()
    return service_ticket_schema.jsonify(ticket), 200


# READ all service tickets
@service_ticket_bp.route("/", methods=["GET"])
def get_service_tickets():
    tickets = db.session.execute(select(ServiceTicket)).scalars().all()
    return service_tickets_schema.jsonify(tickets), 200

"""
This module takes care of starting the API Server, Loading the DB and Adding the endpoints
"""
from flask import Flask, request, jsonify, url_for, Blueprint
from api.models import db, User, Order
from api.utils import generate_sitemap, APIException
from flask_cors import CORS
from datetime import datetime, timezone, date

api = Blueprint('api', __name__)

# Allow CORS requests to this API
CORS(api)


@api.route('/hello', methods=['POST', 'GET'])
def handle_hello():

    response_body = {
        "message": "Hello! I'm a message that came from the backend, check the network tab on the google inspector and you will see the GET request"
    }

    return jsonify(response_body), 200

@api.route('/users', methods=['GET'])
def get_all_users():
    all_users = User.query.all()
    results = list(map(lambda user: user.serialize(), all_users))
    return jsonify(results), 200


@api.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    user = User.query.filter_by(id=user_id).first()
    if user is None:
        return {"error-msg": "enter a valid user"}, 400
    return jsonify(user.serialize()), 200


@api.route('/users', methods=['POST'])
def add_user():
    body = request.get_json()
    user = User(username=body["username"], name=body["name"],
                password=body["password"], email=body["email"])
    db.session.add(user)
    db.session.commit()
    response_body = {
        "se creo el usuario ": user.serialize()
    }
    return jsonify(response_body), 200


@api.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = User.query.filter_by(id=user_id).first()
    if user is None:
        return {"error-msg": "enter a valid user"}, 400
    db.session.delete(user)
    db.session.commit()
    response_body = {
        "message": "se elimino el user " + user.email
    }
    return jsonify(response_body), 200


@api.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user = User.query.filter_by(id=user_id).first()
    if user is None:
        return jsonify({"error-msg": "user does not exist"}), 404

    body = request.get_json()

    if "username" in body:
        user.username = body["username"]
    if "name" in body:
        user.name = body["name"]
    if "email" in body:
        user.email = body["email"]
    if "image_url" in body:
        user.image_url = body["image_url"]

    # user.username = body.get("username", user.username)
    # user.name = body.get("name", user.name)
    # user.password = body.get("password", user.password)
    # user.email = body.get("email", user.email)
    # user.image_url = body.get("image_url", user.image_url)

    db.session.commit()

    response_body = {
        "message": f"Usuario {user.id} actualizado correctamente",
        "user": user.serialize()
    }
    return jsonify(response_body), 200


#----Order-----------------------------------------------------------------------------
@api.route('/orders', methods=['GET'])
def get_all_orders():
    all_orders = Order.query.all()
    results = list(map(lambda order: order.serialize(), all_orders))
    return jsonify(results), 200


@api.route('/orders/<int:order_id>', methods=['GET'])
def get_order(order_id):
    order = Order.query.filter_by(id=order_id).first()
    if order is None:
        return {"error-msg": "enter a valid user"}, 400
    return jsonify(order.serialize()), 200


@api.route('/orders', methods=['POST'])
def add_order():
    body = request.get_json()
    date_order = datetime.strptime(body["order_date"], '%Y-%m-%d').date() if body.get("order_date") else None
    date_finish = datetime.strptime(body["finish_date"], '%Y-%m-%d').date() if body.get("finish_date") else None

    new_order = Order(
        order_date=date_order,
        description=body["description"],
        price=body["price"],
        tax=body["tax"],
        amount_paid=body["amount_paid"],
        amount_debt=body["amount_debt"],
        finish_date=date_finish,
        # client_id=body["client_id"], # No olvides los IDs de relación
        # pay_method_id=body["pay_method_id"]
    )

    db.session.add(new_order)
    db.session.commit()

    return jsonify({"msg": "Orden creada con éxito", "order": new_order.serialize()}), 201
    return jsonify(response_body), 200


@api.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = User.query.filter_by(id=user_id).first()
    if user is None:
        return {"error-msg": "enter a valid user"}, 400
    db.session.delete(user)
    db.session.commit()
    response_body = {
        "message": "se elimino el user " + user.email
    }
    return jsonify(response_body), 200


@api.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user = User.query.filter_by(id=user_id).first()
    if user is None:
        return jsonify({"error-msg": "user does not exist"}), 404

    body = request.get_json()

    if "username" in body:
        user.username = body["username"]
    if "name" in body:
        user.name = body["name"]
    if "email" in body:
        user.email = body["email"]
    if "image_url" in body:
        user.image_url = body["image_url"]

    # user.username = body.get("username", user.username)
    # user.name = body.get("name", user.name)
    # user.password = body.get("password", user.password)
    # user.email = body.get("email", user.email)
    # user.image_url = body.get("image_url", user.image_url)

    db.session.commit()

    response_body = {
        "message": f"Usuario {user.id} actualizado correctamente",
        "user": user.serialize()
    }
    return jsonify(response_body), 200
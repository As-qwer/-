from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user

from models import db, RussianCity, PointOfInterest, Interest, Route, RoutePoint
from utils import generate_route_algorithm

api_bp = Blueprint('api', __name__)

@api_bp.route('/cities', methods=['GET'])
def get_cities():
    cities = RussianCity.query.all()

    return jsonify([{
        'city_id': c.city_id,
        'city_name': c.city_name
    } for c in cities])

@api_bp.route('/generate_route', methods=['POST'])
@login_required
def generate_route():
    data = request.json

    city_id = data.get('city_id')
    duration = data.get('duration')
    pace = data.get('pace')
    interest_ids = data.get('interests', [])

    pois = PointOfInterest.query.filter_by(city_id=city_id).all()
    city = RussianCity.query.get(city_id)

    route_data = generate_route_algorithm(pois, city, duration, pace, interest_ids)

    return jsonify(route_data)
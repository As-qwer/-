from flask import Flask, render_template, jsonify, request
from flask_login import LoginManager, login_required, current_user
from flask_cors import CORS # type: ignore
import os
from dotenv import load_dotenv

load_dotenv()

from config import Config
from models import db, User, RussianCity, PointOfInterest, Interest
from auth import auth_bp
from api import api_bp

app = Flask(__name__)
app.config.from_object(Config)
CORS(app)

db.init_app(app)

login_manager = LoginManager(app)
login_manager.login_view = 'auth.login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Регистрация Blueprint'ов
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(api_bp, url_prefix='/api')

# Главная страница
@app.route('/')
def index():
    return render_template('index.html')

# Страница с картой (опционально)
@app.route('/map')
def map_view():
    return render_template('map.html')

# API для получения списка городов (дополнительный маршрут)
@app.route('/api/cities_list', methods=['GET'])
def get_cities_list():
    cities = RussianCity.query.all()
    return jsonify([{
        'city_id': city.city_id,
        'city_name': city.city_name,
        'region_id': city.region_id,
        'population': city.population,
        'description': city.description
    } for city in cities])

# API для получения интересов
@app.route('/api/interests', methods=['GET'])
def get_interests():
    interests = Interest.query.all()
    return jsonify([{
        'interest_id': interest.interest_id,
        'interest_name': interest.interest_name,
        'category_id': interest.category_id
    } for interest in interests])

# Обработка ошибок
@app.errorhandler(404)
def not_found(error):
    return jsonify({'error': 'Resource not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)
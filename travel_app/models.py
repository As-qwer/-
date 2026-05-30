from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

db = SQLAlchemy()

class User(UserMixin, db.Model):
    __tablename__ = 'users'

    user_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    first_name = db.Column(db.String(50))
    last_name = db.Column(db.String(50))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    routes = db.relationship('Route', backref='user', lazy=True)

    def get_id(self):
        return str(self.user_id)

class RussianCity(db.Model):
    __tablename__ = 'russian_cities'

    city_id = db.Column(db.Integer, primary_key=True)
    region_id = db.Column(db.Integer)
    city_name = db.Column(db.String(100), nullable=False)
    population = db.Column(db.Integer)
    latitude = db.Column(db.Numeric(10, 8))
    longitude = db.Column(db.Numeric(11, 8))
    description = db.Column(db.Text)
    best_season = db.Column(db.String(20))

    pois = db.relationship('PointOfInterest', backref='city', lazy=True)
    routes = db.relationship('Route', backref='city', lazy=True)

class PointOfInterest(db.Model):
    __tablename__ = 'points_of_interest'

    poi_id = db.Column(db.Integer, primary_key=True)
    city_id = db.Column(db.Integer, db.ForeignKey('russian_cities.city_id'))
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    type_id = db.Column(db.Integer)
    latitude = db.Column(db.Numeric(10, 8))
    longitude = db.Column(db.Numeric(11, 8))
    entry_fee_rub = db.Column(db.Numeric(10, 2), default=0)
    visit_duration_minutes = db.Column(db.Integer, default=60)
    tags = db.Column(db.ARRAY(db.String))
    is_unesco_heritage = db.Column(db.Boolean, default=False)

    poi_interests = db.relationship('PoiInterest', backref='poi', lazy=True)
    route_points = db.relationship('RoutePoint', backref='poi', lazy=True)

class Interest(db.Model):
    __tablename__ = 'interests'

    interest_id = db.Column(db.Integer, primary_key=True)
    category_id = db.Column(db.Integer)
    interest_name = db.Column(db.String(50), nullable=False)

    poi_links = db.relationship('PoiInterest', backref='interest', lazy=True)

class PoiInterest(db.Model):
    __tablename__ = 'poi_interests'

    poi_interest_id = db.Column(db.Integer, primary_key=True)
    poi_id = db.Column(db.Integer, db.ForeignKey('points_of_interest.poi_id'))
    interest_id = db.Column(db.Integer, db.ForeignKey('interests.interest_id'))
    relevance_score = db.Column(db.Integer, default=3)

class Route(db.Model):
    __tablename__ = 'routes'

    route_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'))
    city_id = db.Column(db.Integer, db.ForeignKey('russian_cities.city_id'))
    route_name = db.Column(db.String(100), nullable=False)
    total_duration_minutes = db.Column(db.Integer)
    estimated_budget_rub = db.Column(db.Numeric(10,2))
    route_type = db.Column(db.String(30))
    is_public = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    points = db.relationship('RoutePoint', backref='route', lazy=True)

class RoutePoint(db.Model):
    __tablename__ = 'route_points'

    route_point_id = db.Column(db.Integer, primary_key=True)
    route_id = db.Column(db.Integer, db.ForeignKey('routes.route_id'))
    poi_id = db.Column(db.Integer, db.ForeignKey('points_of_interest.poi_id'))
    visit_order = db.Column(db.Integer, nullable=False)
    estimated_visit_duration_minutes = db.Column(db.Integer)

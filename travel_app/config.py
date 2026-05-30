import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = 'secret'
    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:1112005@localhost/russia_travel_routes'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
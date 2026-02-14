from flask import Flask
from flask_cors import CORS
from pymongo import MongoClient
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Database Configuration
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/staynest')
SECRET_KEY = os.getenv('SECRET_KEY', 'staynest_secret_key_2024')

app.config['SECRET_KEY'] = SECRET_KEY

try:
    client = MongoClient(MONGO_URI)
    db = client.get_database()
    print(f"✓ Connected to MongoDB at {MONGO_URI}")
except Exception as e:
    print(f"✗ Error connecting to MongoDB: {e}")
    exit(1)

# Collections
users_collection = db.users
listings_collection = db.listings

# Import and initialize routes
from routes.auth_routes import auth_bp, init_auth
from routes.listing_routes import listing_bp, init_listing

init_auth(users_collection, SECRET_KEY)
init_listing(listings_collection, users_collection, SECRET_KEY)

# Register blueprints
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(listing_bp, url_prefix='/api')

@app.route('/')
def home():
    return {"message": "Welcome to StayNest API", "status": "running"}

@app.route('/health')
def health():
    return {"status": "healthy", "database": "connected"}

if __name__ == '__main__':
    print("🚀 Starting StayNest API on http://localhost:5000")
    app.run(debug=True, port=5000, host='0.0.0.0')

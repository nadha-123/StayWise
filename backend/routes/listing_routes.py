from flask import Blueprint, request, jsonify
import jwt
from bson import ObjectId
from datetime import datetime

listing_bp = Blueprint('listing', __name__)

# Will be injected by app.py
listings_collection = None
users_collection = None
SECRET_KEY = None

def init_listing(listings_coll, users_coll, secret):
    global listings_collection, users_collection, SECRET_KEY
    listings_collection = listings_coll
    users_collection = users_coll
    SECRET_KEY = secret

def verify_token_middleware(token):
    """Helper to verify JWT token"""
    try:
        if not token:
            return None, "No token provided"
        
        token = token.replace('Bearer ', '')
        payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        return payload, None
    except jwt.ExpiredSignatureError:
        return None, "Token expired"
    except jwt.InvalidTokenError:
        return None, "Invalid token"
    except Exception as e:
        return None, str(e)

@listing_bp.route('/listings', methods=['POST'])
def create_listing():
    try:
        token = request.headers.get('Authorization', '')
        payload, error = verify_token_middleware(token)
        if error:
            return jsonify({"error": error}), 401

        # Only owners can create listings
        if payload['role'] != 'owner':
            return jsonify({"error": "Only owners can create listings"}), 403

        data = request.json
        
        # Create listing
        listing = {
            "owner_id": ObjectId(payload['user_id']),
            "title": data.get('title'),
            "address": data.get('address'),
            "city": data.get('city'),
            "price": float(data.get('price', 0)),
            "gender": data.get('gender', 'co-ed'),
            "sharing": data.get('sharing', 'single'),
            "amenities": data.get('amenities', []),
            "images": data.get('images', []),
            "created_at": datetime.utcnow()
        }

        result = listings_collection.insert_one(listing)

        return jsonify({
            "message": "Listing created successfully",
            "listing_id": str(result.inserted_id)
        }), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@listing_bp.route('/listings', methods=['GET'])
def get_listings():
    try:
        # Get query parameters for filtering
        city = request.args.get('city')
        gender = request.args.get('gender')
        min_price = request.args.get('min_price', type=float)
        max_price = request.args.get('max_price', type=float)
        sharing = request.args.get('sharing')

        # Build query
        query = {}
        if city:
            query['city'] = {"$regex": city, "$options": "i"}
        if gender and gender != 'any':
            query['gender'] = gender
        if sharing and sharing != 'any':
            query['sharing'] = sharing
        if min_price is not None or max_price is not None:
            query['price'] = {}
            if min_price is not None:
                query['price']['$gte'] = min_price
            if max_price is not None:
                query['price']['$lte'] = max_price

        listings = list(listings_collection.find(query))
        
        # Serialize
        result = []
        for listing in listings:
            result.append({
                "id": str(listing['_id']),
                "owner_id": str(listing['owner_id']),
                "title": listing.get('title', ''),
                "address": listing.get('address', ''),
                "city": listing.get('city', ''),
                "price": listing.get('price', 0),
                "gender": listing.get('gender', 'co-ed'),
                "sharing": listing.get('sharing', 'single'),
                "amenities": listing.get('amenities', []),
                "images": listing.get('images', []),
                "created_at": listing['created_at'].isoformat()
            })

        return jsonify({"listings": result}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@listing_bp.route('/listings/<listing_id>', methods=['GET'])
def get_listing(listing_id):
    try:
        listing = listings_collection.find_one({"_id": ObjectId(listing_id)})
        if not listing:
            return jsonify({"error": "Listing not found"}), 404

        # Get owner info
        owner = users_collection.find_one({"_id": listing['owner_id']})

        return jsonify({
            "listing": {
                "id": str(listing['_id']),
                "owner_id": str(listing['owner_id']),
                "title": listing.get('title', ''),
                "address": listing.get('address', ''),
                "city": listing.get('city', ''),
                "price": listing.get('price', 0),
                "gender": listing.get('gender', 'co-ed'),
                "sharing": listing.get('sharing', 'single'),
                "amenities": listing.get('amenities', []),
                "images": listing.get('images', []),
                "created_at": listing['created_at'].isoformat(),
                "owner": {
                    "name": owner.get('name', ''),
                    "contact": owner.get('contact', ''),
                    "email": owner.get('email', '')
                }
            }
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@listing_bp.route('/listings/<listing_id>', methods=['PUT'])
def update_listing(listing_id):
    try:
        token = request.headers.get('Authorization', '')
        payload, error = verify_token_middleware(token)
        if error:
            return jsonify({"error": error}), 401

        # Verify ownership
        listing = listings_collection.find_one({"_id": ObjectId(listing_id)})
        if not listing:
            return jsonify({"error": "Listing not found"}), 404

        if str(listing['owner_id']) != payload['user_id']:
            return jsonify({"error": "Unauthorized"}), 403

        # Update
        data = request.json
        update_fields = {}
        for field in ['title', 'address', 'city', 'price', 'gender', 'sharing', 'amenities', 'images']:
            if field in data:
                update_fields[field] = data[field]

        listings_collection.update_one(
            {"_id": ObjectId(listing_id)},
            {"$set": update_fields}
        )

        return jsonify({"message": "Listing updated successfully"}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@listing_bp.route('/listings/<listing_id>', methods=['DELETE'])
def delete_listing(listing_id):
    try:
        token = request.headers.get('Authorization', '')
        payload, error = verify_token_middleware(token)
        if error:
            return jsonify({"error": error}), 401

        # Verify ownership
        listing = listings_collection.find_one({"_id": ObjectId(listing_id)})
        if not listing:
            return jsonify({"error": "Listing not found"}), 404

        if str(listing['owner_id']) != payload['user_id']:
            return jsonify({"error": "Unauthorized"}), 403

        listings_collection.delete_one({"_id": ObjectId(listing_id)})

        return jsonify({"message": "Listing deleted successfully"}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

@listing_bp.route('/my-listings', methods=['GET'])
def get_my_listings():
    try:
        token = request.headers.get('Authorization', '')
        payload, error = verify_token_middleware(token)
        if error:
            return jsonify({"error": error}), 401

        listings = list(listings_collection.find({"owner_id": ObjectId(payload['user_id'])}))
        
        result = []
        for listing in listings:
            result.append({
                "id": str(listing['_id']),
                "title": listing.get('title', ''),
                "address": listing.get('address', ''),
                "city": listing.get('city', ''),
                "price": listing.get('price', 0),
                "gender": listing.get('gender', 'co-ed'),
                "sharing": listing.get('sharing', 'single'),
                "amenities": listing.get('amenities', []),
                "images": listing.get('images', []),
                "created_at": listing['created_at'].isoformat()
            })

        return jsonify({"listings": result}), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500

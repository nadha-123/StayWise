from datetime import datetime
from bson import ObjectId

class Listing:
    @staticmethod
    def create_listing_dict(owner_id, title, address, city, price, gender, sharing, amenities, images):
        return {
            "owner_id": ObjectId(owner_id),
            "title": title,
            "address": address,
            "city": city,
            "price": float(price),
            "gender": gender,  # 'male', 'female', 'co-ed'
            "sharing": sharing, # 'single', 'double', 'triple'
            "amenities": amenities, # List of strings
            "images": images, # List of URLs
            "created_at": datetime.utcnow()
        }

    @staticmethod
    def serialize(listing):
        return {
            "id": str(listing["_id"]),
            "owner_id": str(listing["owner_id"]),
            "title": listing["title"],
            "address": listing["address"],
            "city": listing.get("city", ""),
            "price": listing["price"],
            "gender": listing["gender"],
            "sharing": listing.get("sharing", "single"),
            "amenities": listing.get("amenities", []),
            "images": listing.get("images", []),
            "created_at": listing["created_at"].isoformat()
        }

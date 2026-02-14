"""
Seed Database with Sample PG Listings
Run this script to populate your database with sample data
"""

from pymongo import MongoClient
from datetime import datetime
from bson import ObjectId

print("🌱 Seeding database with sample PG listings...")

# Connect to MongoDB
client = MongoClient('mongodb://localhost:27017/')
db = client.staynest

# Clear existing data (optional - comment out if you want to keep existing data)
# db.users.delete_many({})
# db.listings.delete_many({})

# Create sample owner accounts
owners = [
    {
        "name": "Rajesh Kumar",
        "email": "rajesh@example.com",
        "password": b"$2b$12$placeholder",  # You'll need to register properly to get real password
        "role": "owner",
        "contact": "9876543210",
        "created_at": datetime.utcnow()
    },
    {
        "name": "Priya Sharma",
        "email": "priya@example.com",
        "password": b"$2b$12$placeholder",
        "role": "owner",
        "contact": "9876543211",
        "created_at": datetime.utcnow()
    },
    {
        "name": "Amit Patel",
        "email": "amit@example.com",
        "password": b"$2b$12$placeholder",
        "role": "owner",
        "contact": "9876543212",
        "created_at": datetime.utcnow()
    }
]

# Insert owners (or get existing ones)
owner_ids = []
for owner in owners:
    existing = db.users.find_one({"email": owner["email"]})
    if existing:
        owner_ids.append(existing["_id"])
        print(f"✓ Owner exists: {owner['name']}")
    else:
        result = db.users.insert_one(owner)
        owner_ids.append(result.inserted_id)
        print(f"✓ Created owner: {owner['name']}")

# Sample PG listings
listings = [
    {
        "owner_id": owner_ids[0],
        "title": "Cozy Student PG Near Delhi University",
        "address": "123, North Campus Road, Kamla Nagar",
        "city": "Delhi",
        "price": 8000,
        "gender": "male",
        "sharing": "double",
        "amenities": ["WiFi", "Food", "Laundry", "Security"],
        "images": ["https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?w=800"],
        "created_at": datetime.utcnow()
    },
    {
        "owner_id": owner_ids[0],
        "title": "Premium Girls Hostel - AC Rooms",
        "address": "45, Green Park Extension",
        "city": "Delhi",
        "price": 12000,
        "gender": "female",
        "sharing": "single",
        "amenities": ["WiFi", "AC", "Food", "Gym", "Security"],
        "images": ["https://images.unsplash.com/photo-1555854877-bab0e564b8d5?w=800"],
        "created_at": datetime.utcnow()
    },
    {
        "owner_id": owner_ids[1],
        "title": "Budget Friendly PG in Pune",
        "address": "78, Hinjewadi Phase 1",
        "city": "Pune",
        "price": 6500,
        "gender": "co-ed",
        "sharing": "triple",
        "amenities": ["WiFi", "Security"],
        "images": ["https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?w=800"],
        "created_at": datetime.utcnow()
    },
    {
        "owner_id": owner_ids[1],
        "title": "Luxury PG Near Koramangala",
        "address": "12, 4th Block, Koramangala",
        "city": "Bangalore",
        "price": 15000,
        "gender": "male",
        "sharing": "single",
        "amenities": ["WiFi", "AC", "Food", "Gym", "Housekeeping", "Power Backup"],
        "images": ["https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?w=800"],
        "created_at": datetime.utcnow()
    },
    {
        "owner_id": owner_ids[2],
        "title": "Student Haven - Girls Only",
        "address": "34, Sector 18, Noida",
        "city": "Noida",
        "price": 9000,
        "gender": "female",
        "sharing": "double",
        "amenities": ["WiFi", "Food", "Laundry", "Security", "CCTV"],
        "images": ["https://images.unsplash.com/photo-1571896349842-33c89424de2d?w=800"],
        "created_at": datetime.utcnow()
    },
    {
        "owner_id": owner_ids[2],
        "title": "Affordable Co-living Space",
        "address": "56, Malviya Nagar",
        "city": "Jaipur",
        "price": 7000,
        "gender": "co-ed",
        "sharing": "double",
        "amenities": ["WiFi", "Food", "Laundry"],
        "images": ["https://images.unsplash.com/photo-1484154218962-a197022b5858?w=800"],
        "created_at": datetime.utcnow()
    },
    {
        "owner_id": owner_ids[0],
        "title": "Modern PG with All Amenities",
        "address": "89, Banjara Hills",
        "city": "Hyderabad",
        "price": 11000,
        "gender": "male",
        "sharing": "double",
        "amenities": ["WiFi", "AC", "Food", "Gym", "Security"],
        "images": ["https://images.unsplash.com/photo-1522771739844-6a9f6d5f14af?w=800"],
        "created_at": datetime.utcnow()
    },
    {
        "owner_id": owner_ids[1],
        "title": "Elite Student Residence",
        "address": "23, Salt Lake, Sector V",
        "city": "Kolkata",
        "price": 10000,
        "gender": "female",
        "sharing": "single",
        "amenities": ["WiFi", "AC", "Food", "Housekeeping", "Security"],
        "images": ["https://images.unsplash.com/photo-1536376072261-38c75010e6c9?w=800"],
        "created_at": datetime.utcnow()
    },
    {
        "owner_id": owner_ids[2],
        "title": "Homely PG Near Campus",
        "address": "67, Nungambakkam",
        "city": "Chennai",
        "price": 8500,
        "gender": "co-ed",
        "sharing": "triple",
        "amenities": ["WiFi", "Food", "Laundry", "Security"],
        "images": ["https://images.unsplash.com/photo-1513584684374-8bab748fbf90?w=800"],
        "created_at": datetime.utcnow()
    },
    {
        "owner_id": owner_ids[0],
        "title": "Premium Boys Hostel - Fully Furnished",
        "address": "101, Whitefield",
        "city": "Bangalore",
        "price": 13000,
        "gender": "male",
        "sharing": "single",
        "amenities": ["WiFi", "AC", "Food", "Gym", "Housekeeping", "Power Backup", "CCTV"],
        "images": ["https://images.unsplash.com/photo-1505873242700-f289a29e1e0f?w=800"],
        "created_at": datetime.utcnow()
    }
]

# Insert listings
inserted_count = 0
for listing in listings:
    result = db.listings.insert_one(listing)
    inserted_count += 1
    print(f"✓ Added: {listing['title']} (₹{listing['price']}/month)")

print(f"\n🎉 Successfully added {inserted_count} PG listings!")
print(f"📊 Total listings in database: {db.listings.count_documents({})}")
print(f"👥 Total users in database: {db.users.count_documents({})}")
print("\n✅ Database seeding complete!")
print("\nYou can now:")
print("1. Go to http://localhost:8000")
print("2. Search for PGs by city (Delhi, Pune, Bangalore, etc.)")
print("3. Filter by price, gender, sharing type")

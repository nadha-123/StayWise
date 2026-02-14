"""
MongoDB Connection Test Script
Run this to verify MongoDB is working correctly
"""

from pymongo import MongoClient
from datetime import datetime

print("🔍 Testing MongoDB Connection...")

try:
    # Connect to MongoDB
    client = MongoClient('mongodb://localhost:27017/', serverSelectionTimeoutMS=5000)
    
    # Test connection
    client.server_info()
    print("✅ MongoDB is running!")
    
    # Get database
    db = client.staynest
    print(f"✅ Connected to database: staynest")
    
    # List collections
    collections = db.list_collection_names()
    print(f"📋 Existing collections: {collections}")
    
    # Test insert
    test_collection = db.test
    result = test_collection.insert_one({"test": "data", "timestamp": datetime.utcnow()})
    print(f"✅ Test insert successful! ID: {result.inserted_id}")
    
    # Clean up test
    test_collection.delete_one({"_id": result.inserted_id})
    print("✅ Test cleanup complete")
    
    print("\n🎉 MongoDB is working perfectly!")
    print("\nYou can now run: python app.py")
    
except Exception as e:
    print(f"\n❌ MongoDB Connection Failed!")
    print(f"Error: {str(e)}")
    print("\n💡 Solutions:")
    print("1. Make sure MongoDB is installed and running:")
    print("   - Windows: Run 'mongod' in a separate terminal")
    print("   - Or install from: https://www.mongodb.com/try/download/community")
    print("\n2. OR use MongoDB Atlas (free cloud database):")
    print("   - Sign up at: https://www.mongodb.com/cloud/atlas")
    print("   - Get connection string")
    print("   - Update backend/app.py line 10")

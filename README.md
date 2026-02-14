# StayNest - Setup Instructions

## Prerequisites
- Python 3.x
- MongoDB (local or Atlas)

## Installation Steps

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start MongoDB
**Local MongoDB:**
```bash
# Make sure MongoDB is running on localhost:27017
mongod
```

**Or use MongoDB Atlas:**
- Create a free cluster at https://www.mongodb.com/cloud/atlas
- Get your connection string
- Set environment variable: `MONGO_URI=your_connection_string`

### 3. Start Backend Server
```bash
cd backend
python app.py
```

The API will run on `http://localhost:5000`

### 4. Open Frontend
Open `frontend/index.html` in your browser or use a simple HTTP server:

```bash
# Option 1: Python HTTP server
cd frontend
python -m http.server 8000
# Then open http://localhost:8000

# Option 2: Just open frontend/index.html directly in browser
```

## Default Configuration
- Backend: `http://localhost:5000`
- Frontend: Open `frontend/index.html` in browser
- MongoDB: `mongodb://localhost:27017/staynest`

## Usage

### As a PG Owner:
1. Register with role "PG Owner"
2. Login to access Owner Dashboard
3. Post new PGs with details, pricing, amenities
4. Manage (view/delete) your listings

### As a Student:
1. Register with role "Student"
2. Search PGs by city, price, gender, sharing type
3. View full PG details
4. Contact owner directly via phone/email

## API Endpoints

### Auth
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login
- `GET /api/auth/verify` - Verify token

### Listings
- `POST /api/listings` - Create listing (Owner only)
- `GET /api/listings` - Get all listings (with filters)
- `GET /api/listings/:id` - Get single listing
- `PUT /api/listings/:id` - Update listing (Owner only)
- `DELETE /api/listings/:id` - Delete listing (Owner only)
- `GET /api/my-listings` - Get my listings (Owner only)

## Troubleshooting

**MongoDB Connection Error:**
- Make sure MongoDB is running
- Check connection string in `backend/app.py`

**CORS Error:**
- Backend has CORS enabled by default
- If issues persist, check browser console

**Port Already in Use:**
- Change port in `backend/app.py` (default: 5000)
- Update API_BASE_URL in `frontend/js/api.js`

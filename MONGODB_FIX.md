# Quick Fix: Use MongoDB Atlas (Free Cloud Database)

## Problem
MongoDB is not installed/running locally, causing registration to fail.

## Solution: Use MongoDB Atlas (Easiest & Free)

### Step 1: Create Free MongoDB Atlas Account
1. Go to: https://www.mongodb.com/cloud/atlas
2. Click "Try Free"
3. Sign up with Google/email
4. Create a FREE cluster (M0 tier)

### Step 2: Get Connection String
1. In Atlas dashboard, click "Connect"
2. Choose "Connect your application"
3. Copy the connection string (looks like):
   ```
   mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/staynest?retryWrites=true&w=majority
   ```
4. Replace `<password>` with your actual password

### Step 3: Update Backend Code
Open `backend/app.py` and update line 10:

**Change from:**
```python
MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/staynest')
```

**Change to:**
```python
MONGO_URI = os.getenv('MONGO_URI', 'YOUR_ATLAS_CONNECTION_STRING_HERE')
```

### Step 4: Whitelist Your IP
In MongoDB Atlas:
1. Go to "Network Access"
2. Click "Add IP Address"
3. Click "Allow Access from Anywhere" (for testing)
4. Confirm

### Step 5: Restart Backend
```powershell
cd backend
python app.py
```

You should see: `✓ Connected to MongoDB at mongodb+srv://...`

## Alternative: Install MongoDB Locally (More Complex)

If you prefer local MongoDB:
1. Download from: https://www.mongodb.com/try/download/community
2. Install for Windows
3. Run `mongod` in a new terminal
4. Keep it running in the background

## Test the Fix
After updating:
1. Restart backend: `python app.py`
2. Try registration again
3. Should work! ✅

# MongoDB Setup Guide for Windows

## You've Downloaded MongoDB - Here's What to Do Next

### Quick Setup Steps

#### Step 1: Start MongoDB Service (Choose ONE method)

**Method A: Via Services (Easiest)**
1. Press `Win + R`
2. Type `services.msc` and press Enter
3. Find "MongoDB" in the list
4. Right-click → Start
5. (Optional) Right-click → Properties → Set to "Automatic" for auto-start

**Method B: Via Command Line (Requires Admin)**
1. Open PowerShell as Administrator (Right-click PowerShell → Run as Administrator)
2. Run:
```powershell
net start MongoDB
```

**Method C: Manual Start**
1. Open PowerShell as Administrator
2. Run:
```powershell
mongod --dbpath "C:\data\db"
```
3. Keep this window open (MongoDB is running)
4. If you get "directory not found", first create it:
```powershell
mkdir C:\data\db
mongod --dbpath "C:\data\db"
```

---

### Step 2: Verify MongoDB is Running

Open a **new terminal** (normal, not admin) and run:
```powershell
cd backend
python test_mongodb.py
```

You should see:
```
✅ MongoDB is running!
✅ Connected to database: staynest
```

---

### Step 3: Restart Your Backend

**Stop the current backend** (press Ctrl+C in the terminal running `python app.py`)

Then restart it:
```powershell
cd backend
python app.py
```

Look for this line:
```
✓ Connected to MongoDB at mongodb://localhost:27017/staynest
```

---

### Step 4: Test Registration

1. Open browser: `http://localhost:8000`
2. Click "Login / Register"
3. Fill registration form
4. Submit

Should work now! ✅

---

## Troubleshooting

**"MongoDB service not found"**
- MongoDB might not be installed as a service
- Use Method C (Manual Start) instead

**"Access denied"**
- You need Administrator privileges
- Right-click PowerShell → Run as Administrator

**Still not working?**
- Use MongoDB Atlas (cloud) instead - see MONGODB_FIX.md

# Petzy - Installation Requirements & Setup Guide

## ⚠️ Prerequisites (Must Install First)

Before running Petzy on a new system, you need to install these 2 applications:

---

## 1. Python 3.13+ (or Python 3.10+)

### **Windows:**
1. Download from: https://www.python.org/downloads/
2. Run installer
3. ✅ **IMPORTANT:** Check "Add Python to PATH" during installation
4. Click "Install Now"
5. Verify installation:
   ```bash
   python --version
   ```
   Should show: `Python 3.13.x` or higher

### **Mac:**
```bash
brew install python3
```

### **Linux:**
```bash
sudo apt update
sudo apt install python3 python3-pip
```

---

## 2. MongoDB Community Edition

### **Windows:**
1. Download from: https://www.mongodb.com/try/download/community
2. Select: Windows, MSI package
3. Run installer
4. Choose "Complete" installation
5. Install as a Windows Service (default)
6. Install MongoDB Compass (optional GUI)
7. Verify installation:
   ```bash
   mongod --version
   ```

**MongoDB should auto-start as a service on Windows**

### **Mac:**
```bash
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb-community
```

### **Linux:**
```bash
sudo apt install mongodb
sudo systemctl start mongodb
sudo systemctl enable mongodb
```

---

## 📦 What's Included in the ZIP

The project ZIP includes:
- ✅ All source code (HTML, CSS, JS, Python)
- ✅ `requirements.txt` (Python dependencies list)
- ✅ `setup.bat` (automated setup script for Windows)
- ✅ Seed data scripts
- ✅ Documentation

**NOT included (must install separately):**
- ❌ Python (must install)
- ❌ MongoDB (must install)
- ❌ Python packages (will be installed by setup.bat)

---

## 🚀 Setup Steps After Extraction

### **Step 1: Extract ZIP**
Extract `Petzy.zip` to a folder, e.g., `C:\Projects\Petzy`

### **Step 2: Verify Prerequisites**
Open Command Prompt or PowerShell and check:

```bash
# Check Python
python --version
# Should show: Python 3.13.x or 3.10+

# Check MongoDB
mongod --version
# Should show: db version v7.x.x or similar
```

If either command fails, install the missing application first.

### **Step 3: Run Setup Script**

**Windows:**
```bash
cd Petzy/backend
setup.bat
```

**Mac/Linux:**
```bash
cd Petzy/backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

This will:
- Create a virtual environment
- Install all Python packages (Flask, PyMongo, PyJWT, etc.)
- Takes 1-2 minutes

### **Step 4: Seed Database**
```bash
python seed_data.py
python add_adopted_pets.py
```

This adds:
- Sample pets (Max, Luna, Bella, Charlie, Mittens, Rocky)
- Adopted pets (Cheeto, Teddy)
- Test users (sneha@gmail.com, admin@petzy.com)

### **Step 5: Start Server**
```bash
python app.py
```

Or use the shortcut:
```bash
run.bat
```

### **Step 6: Open Browser**
Go to: `http://localhost:5000`

---

## 📋 Complete Installation Checklist

### **Before Extraction:**
- [ ] Python 3.10+ installed
- [ ] MongoDB installed and running
- [ ] Both verified with `--version` commands

### **After Extraction:**
- [ ] Navigate to `backend` folder
- [ ] Run `setup.bat` (Windows) or manual setup (Mac/Linux)
- [ ] Run `seed_data.py`
- [ ] Run `add_adopted_pets.py`
- [ ] Run `python app.py`
- [ ] Open `http://localhost:5000` in browser

---

## 🔧 Troubleshooting

### **Problem: "python is not recognized"**
**Solution:** Python not in PATH. Reinstall Python and check "Add to PATH"

### **Problem: "mongod is not recognized"**
**Solution:** MongoDB not installed or not in PATH
- Windows: Add `C:\Program Files\MongoDB\Server\7.0\bin` to PATH
- Or reinstall MongoDB

### **Problem: "Failed to connect to MongoDB"**
**Solution:** MongoDB service not running
- Windows: Open Services, start "MongoDB Server"
- Mac: `brew services start mongodb-community`
- Linux: `sudo systemctl start mongodb`

### **Problem: "Port 5000 already in use"**
**Solution:** Another app using port 5000
- Close other apps
- Or change port in `app.py`: `app.run(port=5001)`

### **Problem: "Module not found"**
**Solution:** Virtual environment not activated or packages not installed
```bash
cd backend
setup.bat
```

---

## 💾 Database Location

MongoDB stores data in:
- **Windows:** `C:\data\db\`
- **Mac:** `/usr/local/var/mongodb/`
- **Linux:** `/var/lib/mongodb/`

Database name: `petzy`

---

## 🌐 Network Access

### **Local Access Only (Default):**
- Server runs on: `http://localhost:5000`
- Only accessible from the same computer

### **Network Access (Optional):**
To access from other devices on same network:

1. Find your IP address:
   ```bash
   ipconfig  # Windows
   ifconfig  # Mac/Linux
   ```

2. Change in `app.py`:
   ```python
   app.run(host='0.0.0.0', port=5000)
   ```

3. Access from other devices:
   ```
   http://YOUR_IP_ADDRESS:5000
   ```

---

## 📦 Python Packages Installed by setup.bat

```
Flask==3.0.0           # Web framework
flask-cors==4.0.0      # Cross-origin requests
pymongo==4.6.1         # MongoDB driver
PyJWT==2.8.0           # JWT authentication
python-dotenv==1.0.0   # Environment variables
Werkzeug==3.0.1        # Password hashing
```

Total size: ~50MB

---

## 🎯 Quick Start Summary

**For someone with Python & MongoDB already installed:**

```bash
# 1. Extract ZIP
# 2. Open terminal in Petzy folder

cd backend
setup.bat
python seed_data.py
python add_adopted_pets.py
python app.py

# 3. Open browser: http://localhost:5000
```

**Total time: 3-5 minutes**

---

## 🔐 Default Login Credentials

After seeding database:

**Regular User:**
- Email: `sneha@gmail.com`
- Password: `password123`

**Admin:**
- Email: `admin@petzy.com`
- Password: `12345`

---

## 📱 System Requirements

### **Minimum:**
- OS: Windows 10, macOS 10.14+, or Linux
- RAM: 4GB
- Storage: 500MB free space
- Python: 3.10+
- MongoDB: 5.0+

### **Recommended:**
- RAM: 8GB
- Storage: 1GB free space
- Python: 3.13
- MongoDB: 7.0

---

## ✅ Verification Steps

After setup, verify everything works:

1. **Server Running:**
   - Terminal shows: `Running on http://127.0.0.1:5000`
   - No error messages

2. **Database Connected:**
   - Terminal shows: `✓ Connected to MongoDB`

3. **Homepage Loads:**
   - Open `http://localhost:5000`
   - See Petzy homepage

4. **Login Works:**
   - Click Login
   - Use test credentials
   - Redirects to profile

5. **Pets Display:**
   - Go to Adopt page
   - See 6 sample pets
   - See 2 adopted pets at bottom

---

## 🆘 Need Help?

If you encounter issues:

1. Check MongoDB is running:
   ```bash
   mongod --version
   ```

2. Check Python packages installed:
   ```bash
   cd backend
   pip list
   ```

3. Check server logs in terminal for error messages

4. Verify `.env` file exists in `backend/` folder

---

## 📝 Notes for Presentation

**What to tell your professors:**

"The project requires Python and MongoDB to be installed on the system. After extraction, a simple setup script installs all dependencies automatically. The entire setup takes 3-5 minutes on a fresh system."

**Demo preparation:**
1. Have Python and MongoDB installers ready
2. Or use a system with them pre-installed
3. Run setup before presentation
4. Keep server running during demo

---

## 🎓 For Submission

Include this file in your ZIP so reviewers know:
- What needs to be installed
- How to set up the project
- How to run the application
- Default login credentials

This ensures anyone can run your project successfully!

# 🚀 Petzy - Quick Start Guide

## ⚡ TL;DR - Will It Run on a New System?

**YES!** After installing 2 apps:

1. **Python 3.10+** → https://www.python.org/downloads/
2. **MongoDB** → https://www.mongodb.com/try/download/community

Then run:
```bash
cd backend
setup.bat
python seed_data.py
python add_adopted_pets.py
python app.py
```

Open browser: **http://localhost:5000**

---

## 📦 What's in the ZIP?

✅ **All source code** (HTML, CSS, JS, Python)  
✅ **All images** (pet photos, icons)  
✅ **Setup scripts** (automated installation)  
✅ **Documentation** (installation guide, report, presentation)  

❌ **NOT included:** Python, MongoDB, Python packages (venv)  
   → These are installed by `setup.bat`

---

## ⏱️ Setup Time

| Step | Time |
|------|------|
| Install Python | 2 min |
| Install MongoDB | 3 min |
| Run setup.bat | 2 min |
| Seed database | 15 sec |
| Start server | 5 sec |
| **TOTAL** | **~8 minutes** |

---

## 🎯 For Your Presentation

### **What to Say:**

> "Petzy is a full-stack pet adoption platform built with Python Flask and MongoDB. It requires Python and MongoDB to be installed, which are industry-standard tools. Our automated setup script handles all dependencies in under 3 minutes."

### **What to Show:**

1. **Homepage** - Modern UI, services, newsletter
2. **Login** - JWT authentication, role-based access
3. **Pet Adoption** - Browse, filter, search, multi-image gallery
4. **User Profile** - My pets, adoption requests, bookings
5. **Admin Dashboard** - Manage pets, approve adoptions, view bookings

### **Test Credentials:**

- **Admin:** `admin@petzy.com` / `12345`
- **User:** `sneha@gmail.com` / `password123`

---

## 🛠️ Technologies Used

| Layer | Technology | Why? |
|-------|-----------|------|
| **Frontend** | HTML5, CSS3, JavaScript | Modern, responsive UI |
| **Backend** | Python Flask | Easy to learn, powerful |
| **Database** | MongoDB | Flexible schema for pet data |
| **Auth** | JWT | Secure, stateless authentication |
| **API** | REST | Standard web architecture |

---

## 📊 Project Features

### **11 Complete Modules:**

1. ✅ **Authentication** - Register, login, JWT, forgot password
2. ✅ **Pet Listing** - Browse, filter, search, multi-image
3. ✅ **Pet Management** - Add, edit, delete (users & admin)
4. ✅ **Adoption System** - Request → Approve/Reject → Adopted
5. ✅ **Service Booking** - 5 services, admin confirm/cancel
6. ✅ **Newsletter** - Subscribe, admin view, CSV export
7. ✅ **Contact Form** - Submit, admin view, mark as read
8. ✅ **Admin Dashboard** - 6 tabs, auto-updating stats
9. ✅ **User Profile** - Listings, requests, bookings
10. ✅ **Homepage** - All forms functional, welcome banner
11. ✅ **Navigation** - Responsive, auth state

---

## 📁 Key Files

| File | Purpose |
|------|---------|
| `backend/app.py` | Main Flask application (500+ lines) |
| `backend/setup.bat` | Automated setup script |
| `backend/requirements.txt` | Python dependencies |
| `index.html` | Homepage |
| `pets.html` | Pet adoption page |
| `profile.html` | User profile & admin dashboard |
| `login.html` | Login/Register page |
| `api.js` | Frontend API client |
| `INSTALLATION_REQUIREMENTS.md` | Detailed setup guide |

---

## 🎓 For Reviewers

### **To Run This Project:**

1. **Prerequisites:** Install Python 3.10+ and MongoDB
2. **Extract:** Unzip to any folder
3. **Setup:** Run `backend/setup.bat`
4. **Seed:** Run `python seed_data.py` and `python add_adopted_pets.py`
5. **Start:** Run `python app.py`
6. **Access:** Open `http://localhost:5000`

### **Documentation Included:**

- `INSTALLATION_REQUIREMENTS.md` - Step-by-step setup guide
- `DEPLOYMENT_CHECKLIST.md` - Deployment verification
- `ZIP_PACKAGING_GUIDE.md` - Packaging instructions
- `Petzy_Project_Report.md` - Full Agile project report
- `Petzy_Presentation.md` - 30-slide presentation
- `README.md` - Project overview

---

## ✅ Verification

After setup, verify:

- [ ] Server shows: `✓ Connected to MongoDB`
- [ ] Server shows: `Running on http://127.0.0.1:5000`
- [ ] Homepage loads at `localhost:5000`
- [ ] Login works with test credentials
- [ ] Pets page shows 6 sample pets + 2 adopted pets
- [ ] Admin dashboard shows stats and tabs

---

## 🚨 Troubleshooting

| Problem | Solution |
|---------|----------|
| "python is not recognized" | Reinstall Python, check "Add to PATH" |
| "mongod is not recognized" | Install MongoDB or start service |
| "Failed to connect to MongoDB" | Start MongoDB service |
| "Port 5000 already in use" | Close other apps or change port |
| "Module not found" | Run `setup.bat` again |

---

## 📞 Support

If reviewers have issues:

1. Check `INSTALLATION_REQUIREMENTS.md` for detailed steps
2. Verify Python and MongoDB are installed
3. Check terminal for error messages
4. Ensure MongoDB service is running

---

## 🎉 Summary

**Your project is ready for submission!**

- ✅ Fully functional with 11 complete modules
- ✅ Professional documentation included
- ✅ Automated setup process
- ✅ Works on any system with Python & MongoDB
- ✅ Production-ready code quality

**Total Setup Time:** 3-5 minutes (after installing Python & MongoDB)

**Good luck! 🚀**


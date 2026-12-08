# Petzy – Agile Software Development Project Report

---

## Table of Contents

1. Introduction
2. Agile Project Initiation
3. System Study
4. System Design
5. Agile Development
6. Testing
7. Deployment
8. Results and Screenshots
9. Conclusion and Future Work
10. References

---

## 1. Introduction

### 1.1 Project Overview

Petzy is a full-stack web application for pet adoption and pet care services. It connects pet owners who want to rehome their pets with potential adopters, while also offering service bookings such as grooming, vet care, and boarding. The platform supports user registration, pet listings, adoption requests, and an admin dashboard for managing the entire ecosystem.

### 1.2 Objectives

- Provide a platform for users to browse and adopt pets
- Allow users to list their own pets for adoption
- Enable service bookings (grooming, vet, boarding, etc.)
- Implement a complete admin panel for managing users, pets, adoptions, and bookings
- Deliver a seamless, responsive user experience with a clean visual design

### 1.3 Scope

The scope of Petzy includes:

- User authentication (register, login, forgot/reset password)
- Pet listing management (create, read, update, delete)
- Adoption request workflow (submit → pending → approve/reject → adopted)
- Service booking system
- Newsletter subscription
- Contact form submission
- Admin dashboard with full oversight
- Responsive frontend served through Flask

Out of scope: payment processing, real-time chat, mobile app.

### 1.4 Tools and Technologies

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, Vanilla JavaScript |
| Backend | Python 3.x, Flask 3.0 |
| Database | MongoDB (via PyMongo 4.6) |
| Authentication | JWT (PyJWT 2.8), bcrypt (Werkzeug) |
| API Communication | Fetch API (REST) |
| CSS Framework | Custom CSS + Remixicon + Swiper.js |
| Environment | python-dotenv |
| CORS | flask-cors |
| Version Control | Git |

---

## 2. Agile Project Initiation

### 2.1 Project Vision

To build a community-driven pet adoption platform where anyone can find a pet, list a pet, or book a care service — all in one place.

### 2.2 Team Roles

| Role | Responsibility |
|---|---|
| Product Owner | Defines features, priorities, and acceptance criteria |
| Developer | Full-stack implementation (frontend + backend) |
| Tester | Manual API and UI testing |
| Admin (system) | Manages pet listings, adoption approvals, bookings |

### 2.3 Product Backlog

| ID | Feature | Priority |
|---|---|---|
| PB-01 | User registration and login | High |
| PB-02 | JWT-based session management | High |
| PB-03 | Pet listing (CRUD) | High |
| PB-04 | Adoption request flow | High |
| PB-05 | Admin approval dashboard | High |
| PB-06 | Service booking system | Medium |
| PB-07 | Newsletter subscription | Medium |
| PB-08 | Contact form | Medium |
| PB-09 | Multi-photo pet listings | Medium |
| PB-10 | Forgot/reset password | Medium |
| PB-11 | Search and filter on adopt page | Low |
| PB-12 | Adopted pets section | Low |

### 2.4 User Stories

- As a visitor, I want to browse available pets so I can find one to adopt.
- As a registered user, I want to submit an adoption request so I can adopt a pet I like.
- As a registered user, I want to list my own pet so others can adopt it.
- As a registered user, I want to book a grooming or vet service for my pet.
- As an admin, I want to approve or reject adoption requests so I can manage the adoption process.
- As a user, I want to reset my password if I forget it.
- As a visitor, I want to subscribe to the newsletter to stay updated.
- As a visitor, I want to contact the team through a form.

### 2.5 Feasibility Study

- Technical: Python/Flask and MongoDB are well-supported, lightweight, and easy to deploy locally or on a cloud server.
- Operational: The system is simple enough for non-technical admins to use via the web UI.
- Economic: All technologies used are open-source with no licensing costs.

### 2.6 Risk Analysis

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| MongoDB not running | Medium | High | Clear setup instructions + error handling in app.py |
| JWT token expiry | Low | Medium | 7-day expiry with re-login prompt |
| Large image uploads | Medium | Medium | Base64 size limit enforced (5MB per image) |
| Unauthorized access | Low | High | `@token_required` decorator on all protected routes |
| Admin privilege escalation | Low | High | Role check on every admin route |

---

## 3. System Study

### 3.1 Existing System

Before Petzy, pet adoption was handled through informal social media posts, physical shelter visits, or fragmented websites with no unified workflow. There was no way to track adoption requests, manage listings, or book services in one place.

Limitations of the existing approach:
- No structured adoption request tracking
- No user accounts or history
- No service booking integration
- No admin oversight

### 3.2 Proposed System

Petzy addresses these gaps with:

- A centralized platform for pet listings and adoption
- A full request lifecycle: submit → pending → approved/rejected
- User profiles showing their listings, requests, and bookings
- An admin panel for complete management
- Service booking with date/time selection
- Secure authentication with JWT

---

## 4. System Design

### 4.1 System Architecture

```
Browser (HTML/CSS/JS)
        |
        | HTTP Requests (Fetch API)
        v
Flask Server (app.py) — port 5000
        |
        |-- Serves static frontend files (index.html, pets.html, etc.)
        |-- Handles REST API routes (/api/*)
        |
        v
MongoDB (localhost:27017)
  Database: petzy
  Collections: users, pets, bookings, newsletters, contacts, adoptions
```

Flask acts as both the web server (serving HTML pages) and the API server. The frontend communicates with the backend exclusively through the REST API defined in `api.js`.

### 4.2 UI Design

The frontend uses a consistent color scheme across all pages:

| Variable | Value | Usage |
|---|---|---|
| `--primary-color` | `#dcd7f8` | Backgrounds, badges, buttons |
| `--text-dark` | `#3f3b57` | Headings, primary text |
| `--text-light` | `#908ca3` | Subheadings, secondary text |
| `--white` | `#ffffff` | Cards, modals |

Pages:
- `index.html` — Homepage with hero, about, services, Instagram grid, footer
- `login.html` — Login/Register toggle + Forgot Password flow
- `pets.html` — Pet adoption grid with filters, search, and adoption modal
- `profile.html` — User dashboard (listings, adoption requests, bookings, admin panel)

### 4.3 Data Flow Diagram

**Adoption Flow:**
```
User → Submit Adoption Request
     → POST /api/adoptions
     → Pet status set to "pending"
     → Admin reviews on profile dashboard
     → PUT /api/admin/adoptions/:id { status: "approved" / "rejected" }
     → If approved: pet status → "adopted"
     → If rejected: pet status → "available"
```

**Authentication Flow:**
```
User → Submit login form
     → POST /api/auth/login
     → Server validates credentials with bcrypt
     → Server returns JWT token (7-day expiry)
     → Token stored in localStorage
     → All subsequent requests include: Authorization: Bearer <token>
     → Server decodes token via @token_required decorator
```

### 4.4 ER Diagram

```
USERS
  _id, name, email, password (hashed), role, created_at, reset_token?

PETS
  _id, name, species, breed, age, gender, description,
  image (base64), images (array), status, created_by (→ USERS._id),
  owner_name, created_at, updated_at

ADOPTIONS
  _id, pet_id (→ PETS._id), pet_name, pet_breed,
  user_id (→ USERS._id), user_name, user_email,
  message, status (pending/approved/rejected), created_at

BOOKINGS
  _id, user_id (→ USERS._id), user_name, user_email,
  service, date, time, pet_name, notes, status, created_at

NEWSLETTERS
  _id, email, subscribed_at, active

CONTACTS
  _id, name, email, phone, subject, message, status, created_at
```

### 4.5 Database Design

**Database:** MongoDB (NoSQL, document-based)
**Database name:** `petzy`

MongoDB was chosen for its flexible schema, which suits the varying structure of pet listings (some with multiple images, some without) and rapid iteration during development.

Collections summary:

| Collection | Purpose |
|---|---|
| `users` | Stores registered user accounts |
| `pets` | All pet listings (available, pending, adopted) |
| `adoptions` | Adoption requests with status tracking |
| `bookings` | Service bookings made by users |
| `newsletters` | Email subscriptions |
| `contacts` | Contact form submissions |

---

## 5. Agile Development

### 5.1 Sprint Planning

| Sprint | Goal | Duration |
|---|---|---|
| Sprint 1 | Flask backend setup, MongoDB connection, auth routes | Week 1 |
| Sprint 2 | Login/Register page with JWT integration | Week 1 |
| Sprint 3 | User profile page | Week 2 |
| Sprint 4 | Pet adoption page with grid and filters | Week 2 |
| Sprint 5 | Adoption request system (full flow) | Week 3 |
| Sprint 6 | User pet listings (add/edit/delete) | Week 3 |
| Sprint 7 | Complete incomplete features (newsletter, contact, booking, welcome banner) | Week 4 |
| Sprint 8 | Additional features (search, forgot password, multi-photo, edit listing) | Week 4 |
| Sprint 9 | Bug fixes and UI polish | Week 5 |

### 5.2 Sprint-wise Implementation

**Sprint 1 – Backend Foundation**
- Created `backend/app.py` with Flask + PyMongo
- Configured CORS for frontend-backend communication
- Implemented JWT middleware (`@token_required` decorator)
- Set up all 6 MongoDB collections
- Created `backend/config.py` and `backend/requirements.txt`

**Sprint 2 – Authentication**
- Built `login.html` with login/register toggle
- Integrated `AuthAPI.login()` and `AuthAPI.register()`
- JWT token stored in `localStorage` on success
- Role (`user`/`admin`) stored for conditional UI rendering

**Sprint 3 – User Profile**
- Built `profile.html` with sections for: listed pets, adoption requests, bookings
- Admin-only stats panel visible when `role === 'admin'`
- Edit and delete pet listing modals
- Logout clears token and redirects

**Sprint 4 – Adopt Page**
- Built `pets.html` with responsive grid layout
- Filter buttons: All / Dogs / Cats / Open for Adoption
- Search bar filtering by name and breed
- Pet cards with multi-image carousel (prev/next arrows)
- Adopted pets section at the bottom separated by a divider

**Sprint 5 – Adoption System**
- `POST /api/adoptions` — submit request, sets pet to `pending`
- `GET /api/adoptions/mine` — user sees their own requests
- `GET /api/admin/adoptions` — admin sees all requests
- `PUT /api/admin/adoptions/:id` — approve/reject with pet status update

**Sprint 6 – Pet Listings**
- Users can add pets with up to 4 base64-encoded photos
- Edit modal pre-fills existing data
- Delete with ownership check (admin can delete any)
- Listed pets appear on the public adopt page

**Sprint 7 – Completing Features**
- Newsletter form calls `NewsletterAPI.subscribe()`
- Contact form calls `ContactAPI.submit()`
- Service cards open a booking modal calling `BookingsAPI.create()`
- Post-registration welcome banner with "Browse Pets →" link

**Sprint 8 – Additional Features**
- Search bar on adopt page (by name/breed)
- Forgot password: 2-step flow (email → token → new password)
- Edit pet listing modal in profile
- Multi-photo support (up to 4 images per pet)

**Sprint 9 – Polish**
- Fixed oval/pill CSS shape overlapping contact form in footer
- Scoped `.footer__col form` styles to `#newsletterForm` only
- Status label changed from "available" to "Open for adoption"

### 5.3 Version Control (GitHub)

The project is managed with Git. Key files:
- `backend/.gitignore` excludes `venv/`, `__pycache__/`, `.env`
- `.env` holds secrets (SECRET_KEY, MONGO_URI) and is never committed
- `backend/.env.example` provides a template for environment setup

### 5.4 Continuous Integration

Manual testing was performed after each sprint using:
- `backend/test_simple.py` — checks Python version, Flask install, MongoDB connection
- `backend/test_api.py` — tests API endpoints directly
- `test-connection.html` — browser-based connection test

---

## 6. Testing

### 6.1 Testing Methods

- Unit testing: individual API route responses checked via `test_api.py`
- Integration testing: frontend forms tested end-to-end against live backend
- Manual UI testing: all pages tested in browser at `localhost:5000`

### 6.2 Test Cases

| Test ID | Description | Input | Expected Output |
|---|---|---|---|
| TC-01 | Register new user | name, email, password | 201 + JWT token |
| TC-02 | Login with valid credentials | email, password | 200 + JWT token |
| TC-03 | Login with wrong password | email, wrong password | 401 Invalid credentials |
| TC-04 | Access protected route without token | No Authorization header | 401 Token missing |
| TC-05 | Create pet listing | name, species, breed, age + token | 201 Pet added |
| TC-06 | Submit adoption request | pet_id + token | 201 Request submitted, pet → pending |
| TC-07 | Admin approves adoption | adoption_id, status: approved | 200, pet → adopted |
| TC-08 | Admin rejects adoption | adoption_id, status: rejected | 200, pet → available |
| TC-09 | Book a service | service, date, time + token | 201 Booking created |
| TC-10 | Subscribe to newsletter | email | 201 Subscribed |
| TC-11 | Duplicate newsletter subscription | same email | 409 Already subscribed |
| TC-12 | Submit contact form | name, email, message | 201 Message sent |
| TC-13 | Forgot password | registered email | 200 + reset token |
| TC-14 | Reset password with valid token | token, new_password | 200 Password reset |
| TC-15 | Non-admin accessing admin route | valid token, role: user | 403 Admin access required |

### 6.3 Test Results

All test cases passed during final testing. Key credentials used:

| Account | Email | Password | Role |
|---|---|---|---|
| Test User | sneha@gmail.com | password123 | user |
| Admin | admin@petzy.com | 12345 | admin |

---

## 7. Deployment

### 7.1 Deployment Environment

| Component | Details |
|---|---|
| OS | Windows 10/11 |
| Python | 3.13.x |
| MongoDB | Local instance on port 27017 |
| Flask server | localhost:5000 |
| Browser | Any modern browser |

### 7.2 Deployment Process

**Setup (first time):**

```bash
cd backend
setup.bat         # Creates venv, installs requirements
```

**Start server:**

```bash
cd backend
python app.py
# OR
run.bat
```

**Access the app:**

Open `http://localhost:5000` in a browser.

**Environment variables** (in `backend/.env`):

```
SECRET_KEY=your-secret-key
MONGO_URI=mongodb://localhost:27017/petzy
```

**Seed initial data:**

```bash
python seed_data.py          # Seeds sample pets
python add_adopted_pets.py   # Adds Cheeto (Orange Tabby) and Teddy (Shih Tzu) as adopted pets
```

---

## 8. Results and Screenshots

The following pages are fully functional:

| Page | URL | Description |
|---|---|---|
| Homepage | `localhost:5000` | Hero, about, services, footer with newsletter + contact |
| Login/Register | `localhost:5000/login` | Toggle between login and register, forgot password |
| Adopt | `localhost:5000/pets` | Pet grid, filters, search, adoption modal, adopted section |
| Profile | `localhost:5000/profile` | User dashboard, listings, requests, bookings, admin panel |

Key functional flows verified:
- User registers → welcome banner → browses pets → submits adoption request
- Admin logs in → views all adoption requests → approves/rejects
- User books a service → sees booking in profile
- Newsletter and contact forms submit successfully to MongoDB

---

## 9. Conclusion and Future Work

### Conclusion

Petzy successfully delivers a complete pet adoption and services platform. The agile approach allowed features to be built and tested incrementally, with each sprint producing a working increment. The Flask + MongoDB stack proved lightweight and effective for this scale of application.

### Future Work

- Email notifications for adoption approvals and booking confirmations
- Payment gateway integration for premium services
- Real-time chat between adopters and pet owners
- Mobile app (React Native or Flutter)
- Image hosting via cloud storage (AWS S3 or Cloudinary) instead of base64
- Advanced search with filters (age range, location, gender)
- Pet health records and vaccination tracking
- Multi-language support

---

## 10. References

- Flask Documentation: https://flask.palletsprojects.com
- PyMongo Documentation: https://pymongo.readthedocs.io
- PyJWT Documentation: https://pyjwt.readthedocs.io
- MongoDB Documentation: https://www.mongodb.com/docs
- Werkzeug Security: https://werkzeug.palletsprojects.com/en/latest/utils/#module-werkzeug.security
- Remixicon: https://remixicon.com
- Swiper.js: https://swiperjs.com
- MDN Web Docs (Fetch API): https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API

# Petzy Backend API

Flask backend with MongoDB integration for the Petzy pet adoption and services website.

## Features

- User authentication (JWT-based)
- Pet management (CRUD operations)
- Service booking system
- Newsletter subscription
- Contact form handling
- Admin dashboard endpoints
- CORS enabled for frontend integration

## Prerequisites

- Python 3.8+
- MongoDB (local or cloud instance)
- pip (Python package manager)

## Installation

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
- Windows: `venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Create a `.env` file (copy from `.env.example`):
```bash
cp .env.example .env
```

6. Update `.env` with your configuration:
```
SECRET_KEY=your-secret-key-here
MONGO_URI=mongodb://localhost:27017/petzy
```

## Database Setup

1. Make sure MongoDB is running on your system

2. Seed the database with sample data:
```bash
python seed_data.py
```

This will create:
- Admin user (admin@petzy.com / 12345)
- Regular users
- Sample pets
- Sample bookings

## Running the Server

```bash
python app.py
```

The server will start on `http://localhost:5000`

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user

### Pets
- `GET /api/pets` - Get all pets
- `GET /api/pets/<id>` - Get single pet
- `POST /api/pets` - Create pet (requires auth)
- `PUT /api/pets/<id>` - Update pet (requires auth)
- `DELETE /api/pets/<id>` - Delete pet (requires auth)

### Bookings
- `POST /api/bookings` - Create booking (requires auth)
- `GET /api/bookings` - Get user bookings (requires auth)
- `DELETE /api/bookings/<id>` - Cancel booking (requires auth)

### Newsletter
- `POST /api/newsletter/subscribe` - Subscribe to newsletter

### Contact
- `POST /api/contact` - Submit contact form

### Admin (requires admin role)
- `GET /api/admin/bookings` - Get all bookings
- `GET /api/admin/contacts` - Get all contact messages

## Authentication

Protected endpoints require a JWT token in the Authorization header:
```
Authorization: Bearer <token>
```

## Testing

Test credentials after seeding:
- Admin: admin@petzy.com / 12345
- User: sneha@gmail.com / password123

## Project Structure

```
backend/
├── app.py              # Main Flask application
├── config.py           # Configuration settings
├── requirements.txt    # Python dependencies
├── seed_data.py       # Database seeding script
├── .env.example       # Environment variables template
└── README.md          # This file
```

## Environment Variables

- `SECRET_KEY` - JWT secret key for token generation
- `MONGO_URI` - MongoDB connection string
- `FLASK_ENV` - Environment (development/production)
- `FLASK_DEBUG` - Debug mode (True/False)

## Security Notes

- Change the SECRET_KEY in production
- Use environment variables for sensitive data
- Enable HTTPS in production
- Implement rate limiting for production use
- Add input validation and sanitization

## CORS Configuration

CORS is enabled for all origins in development. For production, update the CORS configuration in `app.py` to allow only your frontend domain.

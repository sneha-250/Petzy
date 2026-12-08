# Petzy 
### Pet Adoption and Pet Care Services Platform

Petzy is a full-stack web application designed to make pet adoption and pet care services more accessible. It allows users to explore pets, learn about pet care services, and interact with the platform through a user-friendly interface.

The project combines a responsive frontend with a Flask backend and MongoDB database.

## Features

- **User Authentication:** User registration and login.
- **Pet Adoption:** Browse pets available for adoption.
- **Pet Management:** Add, view, update, and delete pet listings.
- **Pet Care Services:** Explore grooming, veterinary care, boarding, and other services.
- **Service Booking:** Book and manage pet care services.
- **Contact Form:** Send messages through the website.
- **Newsletter Subscription:** Subscribe to website updates.
- **Admin API:** Manage bookings and view contact submissions.
- **Responsive Design:** Website interface designed for different screen sizes.

## Technologies Used

### Frontend
- HTML5
- CSS3
- JavaScript
- Swiper.js
- ScrollReveal.js
- RemixIcon

### Backend
- Python
- Flask
- Flask-CORS
- PyMongo
- MongoDB
- PyJWT
- Werkzeug

## Project Structure

```text
Petzy/
├── assets/                 # Images and media
├── backend/                # Flask backend
│   ├── app.py              # Main application
│   ├── config.py           # Configuration
│   ├── requirements.txt     # Dependencies
│   ├── seed_data.py        # Sample database data
│   └── README.md            # Backend documentation
├── css/                    # Stylesheets
├── api.js                  # API client
├── main.js                 # Frontend JavaScript
├── index.html              # Homepage
├── login.html              # Login page
├── pets.html               # Pet listings
├── profile.html             # User profile
└── README.md                # Project documentation
```

## Installation and Setup

### Requirements
- Python 3.8 or higher
- MongoDB
- Web browser

### Backend Setup

1. Download or clone the repository.
2. Open a terminal in the project folder.
3. Navigate to the backend directory:

```bash
cd backend
```

4. Install the required dependencies:

```bash
pip install -r requirements.txt
```

5. Configure your MongoDB connection and secret key.
6. Make sure MongoDB is running.
7. Start the Flask application:

```bash
python app.py
```

The backend runs locally at:

`http://localhost:5000`

### Frontend Setup

Open `index.html` in your browser or use a local development server.

For features that require backend functionality, make sure the Flask server and MongoDB are running.

## Database

Petzy uses MongoDB to store application data.

The database includes collections for:
- Users
- Pets
- Bookings
- Newsletter subscriptions
- Contact messages

## Project Purpose

Petzy was developed as an academic full-stack web development project to demonstrate frontend development, backend API development, database integration, and user authentication.

## Future Enhancements

- Online payment integration
- Email notifications
- Advanced pet search and filtering
- Real-time chat support
- Improved adoption application workflow

## License

This project is developed for educational purposes.


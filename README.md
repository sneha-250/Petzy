# Petzy - Pet Adoption & Services Platform

A complete pet adoption and services website with a modern frontend and Flask backend with MongoDB integration.

## Features

### Frontend
- Responsive design with modern UI
- Pet adoption showcase
- Service listings (grooming, vet care, boarding, etc.)
- Contact form
- Newsletter subscription
- Instagram feed integration
- Smooth animations and transitions

### Backend
- RESTful API built with Flask
- MongoDB database integration
- JWT-based authentication
- User registration and login
- Pet management (CRUD operations)
- Service booking system
- Newsletter subscription handling
- Contact form processing
- Admin dashboard endpoints
- CORS enabled for frontend integration

## Tech Stack

### Frontend
- HTML5
- CSS3
- JavaScript (ES6+)
- Swiper.js (for carousels)
- ScrollReveal.js (for animations)
- RemixIcon (for icons)

### Backend
- Python 3.8+
- Flask (web framework)
- MongoDB (database)
- PyMongo (MongoDB driver)
- Flask-CORS (CORS handling)
- PyJWT (JWT authentication)
- Werkzeug (password hashing)

## Quick Start

### Prerequisites
- Python 3.8 or higher
- MongoDB (local or cloud instance)
- Modern web browser

### Installation

#### Windows Users (Easiest Method)

1. Clone or download this repository

2. Navigate to the backend folder:
```bash
cd backend
```

3. Run the setup script:
```bash
setup.bat
```

4. Start the server:
```bash
start.bat
```

#### Manual Installation (All Platforms)

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python -m venv venv
```

3. Activate virtual environment:
- Windows: `venv\Scripts\activate`
- Mac/Linux: `source venv/bin/activate`

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Create .env file:
```bash
cp .env.example .env
```

6. Start MongoDB (if not already running)

7. Seed the database:
```bash
python seed_data.py
```

8. Start the Flask server:
```bash
python app.py
```

### Running the Application

1. Start the backend server (see above)
2. Open `index.html` in your browser or use a local server
3. For login functionality, use `login-backend.html` or integrate with existing login

## Project Structure

```
petzy/
├── assets/                 # Images and media files
├── backend/               # Flask backend
│   ├── app.py            # Main Flask application
│   ├── config.py         # Configuration settings
│   ├── seed_data.py      # Database seeding script
│   ├── test_api.py       # API testing script
│   ├── requirements.txt  # Python dependencies
│   ├── setup.bat         # Windows setup script
│   ├── start.bat         # Windows start script
│   └── README.md         # Backend documentation
├── css/                   # Stylesheets
│   ├── style.css         # Login page styles
│   └── styles.css        # Main site styles
├── api.js                # Frontend API client
├── index.html            # Main homepage
├── login.html            # Original login page
├── login-backend.html    # Backend-integrated login
├── main.js               # Frontend JavaScript
├── INTEGRATION_GUIDE.md  # Integration documentation
└── README.md             # This file
```

## Test Credentials

After running the seed script, use these credentials:

- Admin Account:
  - Email: `admin@petzy.com`
  - Password: `12345`

- Regular User:
  - Email: `sneha@gmail.com`
  - Password: `password123`

## API Documentation

### Base URL
```
http://localhost:5000/api
```

### Endpoints

#### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user

#### Pets
- `GET /pets` - Get all pets
- `GET /pets/<id>` - Get single pet
- `POST /pets` - Create pet (auth required)
- `PUT /pets/<id>` - Update pet (auth required)
- `DELETE /pets/<id>` - Delete pet (auth required)

#### Bookings
- `POST /bookings` - Create booking (auth required)
- `GET /bookings` - Get user bookings (auth required)
- `DELETE /bookings/<id>` - Cancel booking (auth required)

#### Newsletter
- `POST /newsletter/subscribe` - Subscribe to newsletter

#### Contact
- `POST /contact` - Submit contact form

#### Admin
- `GET /admin/bookings` - Get all bookings (admin only)
- `GET /admin/contacts` - Get all contacts (admin only)

For detailed API usage, see [INTEGRATION_GUIDE.md](INTEGRATION_GUIDE.md)

## Frontend Integration

### Using the API Client

Include the API client in your HTML:

```html
<script src="api.js"></script>
```

### Example: Login

```javascript
try {
    const response = await AuthAPI.login('user@example.com', 'password');
    console.log('Logged in:', response.user);
} catch (error) {
    console.error('Login failed:', error.message);
}
```

### Example: Get Pets

```javascript
const pets = await PetsAPI.getAll();
console.log('Available pets:', pets);
```

### Example: Newsletter Subscription

```javascript
await NewsletterAPI.subscribe('user@example.com');
```

For more examples, see [INTEGRATION_GUIDE.md](INTEGRATION_GUIDE.md)

## Testing the Backend

Run the API test script:

```bash
cd backend
python test_api.py
```

This will test all major endpoints and display results.

## Development

### Adding New Features

1. Backend: Add routes in `backend/app.py`
2. Frontend: Add API calls in `api.js`
3. Update documentation

### Database Schema

Collections:
- `users` - User accounts
- `pets` - Available pets
- `bookings` - Service bookings
- `newsletters` - Newsletter subscriptions
- `contacts` - Contact form submissions

## Deployment

### Backend Deployment

1. Set environment variables:
   - `SECRET_KEY` - Strong secret key
   - `MONGO_URI` - Production MongoDB URI
   - `FLASK_ENV=production`

2. Update CORS settings in `app.py` to allow only your domain

3. Use a production WSGI server (Gunicorn, uWSGI)

4. Deploy to:
   - Heroku
   - AWS Elastic Beanstalk
   - DigitalOcean
   - PythonAnywhere
   - etc.

### Frontend Deployment

Deploy static files to:
- Netlify
- Vercel
- GitHub Pages
- AWS S3
- etc.

Update `API_BASE_URL` in `api.js` to point to your production backend.

## Security Considerations

- Change `SECRET_KEY` in production
- Use HTTPS in production
- Implement rate limiting
- Add input validation and sanitization
- Use environment variables for sensitive data
- Enable CORS only for trusted domains
- Implement proper error handling
- Add logging and monitoring

## Troubleshooting

### Backend won't start
- Check if Python is installed: `python --version`
- Verify MongoDB is running
- Check if port 5000 is available
- Review error messages in terminal

### Database connection failed
- Ensure MongoDB is running
- Check `MONGO_URI` in `.env`
- Verify MongoDB service is started

### CORS errors
- Ensure backend is running
- Check CORS configuration in `app.py`
- Verify API_BASE_URL in `api.js`

### Login not working
- Check browser console for errors
- Verify backend is running
- Test credentials with seed data
- Check network tab in browser dev tools

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Support

For issues, questions, or contributions:
- Check the documentation
- Review the integration guide
- Test with the provided test script
- Check backend logs for errors

## Acknowledgments

- Frontend design and assets
- Flask framework
- MongoDB database
- Open source libraries used

## Future Enhancements

- [ ] Payment integration for services
- [ ] Real-time chat support
- [ ] Email notifications
- [ ] Advanced search and filters
- [ ] Pet adoption application workflow
- [ ] Admin dashboard UI
- [ ] Image upload functionality
- [ ] Social media integration
- [ ] Mobile app
- [ ] Multi-language support

---

Made with ❤️ for pets and their future families

# Hotel Booking System 🏨

A full-stack web application for hotel room booking with user authentication, admin dashboard, and database integration.

## 📋 Project Information

**Course:** Web Technology (BIT233)  
**Assignment:** Build the Web - A Full-Stack Website Development Project  
**Institution:** Texas College of Management & IT  
**Academic Year:** Second Year / Third Semester

## ✨ Features

### Guest Features
- User registration and authentication with password hashing
- Browse available rooms with filters (type, price range)
- View detailed room information
- Book rooms with date selection
- View booking history and active bookings
- Cancel bookings
- Update profile and change password

### Admin Features
- Admin dashboard with statistics
- Manage rooms (Add, Edit, Delete)
- View all bookings with filters
- Update booking status (Pending, Confirmed, Cancelled, Completed)
- Real-time booking management

### Technical Features
- Responsive design (mobile, tablet, desktop)
- Client-side form validation with JavaScript
- Server-side validation with Flask
- Password hashing with Werkzeug
- Session management
- CRUD operations
- Database relationships (One-to-Many)
- Flash messages for user feedback
- Error handling (404, 500 pages)

## 🛠️ Technology Stack

### Frontend
- HTML5 (Semantic elements)
- CSS3 (Custom styles + Bootstrap 5.3)
- JavaScript/jQuery (Client-side validation and interactivity)
- Bootstrap 5 (Responsive framework)
- Font Awesome (Icons)

### Backend
- Python 3.8+
- Flask 2.3.0 (Web framework)
- Flask-SQLAlchemy 3.0.5 (ORM)
- Werkzeug 2.3.0 (Password hashing)
- Jinja2 (Templating engine)

### Database
- SQLite (Development)
- SQLAlchemy ORM

## 📁 Project Structure

```
hotel_booking_system/
│
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── .gitignore                  # Git ignore file
│
├── static/                     # Static files
│   ├── css/
│   │   └── style.css          # Custom CSS
│   ├── js/
│   │   └── script.js          # Custom JavaScript
│   └── images/                 # Image files
│
└── templates/                  # HTML templates
    ├── base.html              # Base template
    ├── index.html             # Home page
    ├── login.html             # Login page
    ├── register.html          # Registration page
    ├── browse_rooms.html      # Room listing
    ├── room_details.html      # Room details
    ├── book_room.html         # Booking form
    ├── guest_dashboard.html   # Guest dashboard
    ├── profile.html           # User profile
    ├── admin_dashboard.html   # Admin dashboard
    ├── admin_rooms.html       # Room management
    ├── admin_bookings.html    # Booking management
    ├── add_room.html          # Add room form
    ├── edit_room.html         # Edit room form
    ├── 404.html               # 404 error page
    └── 500.html               # 500 error page
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git

### Step 1: Clone the Repository

```bash
git clone <your-repository-url>
cd hotel_booking_system
```

### Step 2: Create Virtual Environment (Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## 👤 Default Login Credentials

### Admin Account
- **Username:** admin
- **Password:** admin123

### Guest Account
You can register a new guest account from the registration page.

## 📊 Database Schema

### Users Table
- `id` (Integer, Primary Key)
- `username` (String, Unique)
- `email` (String, Unique)
- `password` (String, Hashed)
- `role` (String: 'guest' or 'admin')
- `created_at` (DateTime)

### Rooms Table
- `id` (Integer, Primary Key)
- `room_number` (String, Unique)
- `room_type` (String)
- `price` (Float)
- `capacity` (Integer)
- `amenities` (Text)
- `description` (Text)
- `image_url` (String)
- `is_available` (Boolean)
- `created_at` (DateTime)

### Bookings Table
- `id` (Integer, Primary Key)
- `user_id` (Integer, Foreign Key → Users)
- `room_id` (Integer, Foreign Key → Rooms)
- `check_in` (Date)
- `check_out` (Date)
- `guests` (Integer)
- `total_price` (Float)
- `status` (String: Pending/Confirmed/Cancelled/Completed)
- `special_requests` (Text)
- `created_at` (DateTime)

## 🔐 Security Features

- Password hashing using Werkzeug security
- Session-based authentication
- Protected routes with login_required decorator
- Admin-only routes with admin_required decorator
- CSRF protection through Flask
- Input validation (client and server-side)

## 📱 Responsive Design

The application is fully responsive and tested on:
- Desktop (1920px and above)
- Laptop (1366px - 1920px)
- Tablet (768px - 1366px)
- Mobile (320px - 768px)

## 🧪 Testing

### Manual Testing Checklist

**Guest Features:**
- [ ] Register new account
- [ ] Login with credentials
- [ ] Browse rooms
- [ ] Filter rooms by type and price
- [ ] View room details
- [ ] Book a room
- [ ] View bookings in dashboard
- [ ] Cancel booking
- [ ] Update profile
- [ ] Change password
- [ ] Logout

**Admin Features:**
- [ ] Login as admin
- [ ] View dashboard statistics
- [ ] Add new room
- [ ] Edit existing room
- [ ] Delete room (without active bookings)
- [ ] View all bookings
- [ ] Filter bookings by status
- [ ] Update booking status
- [ ] Logout

**Validation:**
- [ ] Form validation works (client-side)
- [ ] Form validation works (server-side)
- [ ] Duplicate username/email rejected
- [ ] Invalid dates rejected
- [ ] Room availability checked

## 📸 Screenshots

*Include screenshots of all pages in your documentation*

1. Home Page
2. Registration Page
3. Login Page
4. Browse Rooms
5. Room Details
6. Booking Form
7. Guest Dashboard
8. Profile Page
9. Admin Dashboard
10. Manage Rooms
11. Manage Bookings
12. Mobile Responsive Views

## 🐛 Known Issues & Limitations

1. Images are currently using placeholder URLs
2. No email notification system
3. No payment gateway integration
4. Limited to SQLite database (for development)
5. No file upload functionality for room images

## 🚀 Future Enhancements

- [ ] Email notifications for booking confirmations
- [ ] Payment gateway integration (Stripe/PayPal)
- [ ] Image upload for rooms
- [ ] Advanced search and filters
- [ ] User reviews and ratings
- [ ] Room availability calendar
- [ ] Multi-language support
- [ ] PDF invoice generation
- [ ] Export bookings to Excel
- [ ] Real-time chat support

## 📝 Development Notes

### Code Organization
- Clean separation of concerns (MVC pattern)
- Commented code for easy understanding
- Consistent naming conventions
- Reusable functions and decorators

### Best Practices Followed
- Password hashing for security
- Session management for authentication
- Input validation on both client and server
- Error handling with custom error pages
- Responsive design with Bootstrap
- Clean and semantic HTML5
- Organized CSS with comments
- Modular JavaScript functions

## 🤝 Contributing

This is an academic project for the Web Technology course. If you want to use or improve it:

1. Fork the repository
2. Create a new branch (`git checkout -b feature/improvement`)
3. Make your changes
4. Commit your changes (`git commit -am 'Add new feature'`)
5. Push to the branch (`git push origin feature/improvement`)
6. Create a Pull Request

## 📄 License

This project is created for educational purposes as part of the BIT233 Web Technology course assignment.

## 👨‍💻 Author

**Student Name:** [Your Name]  
**Student ID:** [Your LCID]  
**Course:** BIT Second Year / Third Semester  
**Submission Date:** [Date]

## 📞 Support

For any questions or issues:
- Create an issue in the GitHub repository
- Contact the course instructor: Mr. Ashish Gautam

## 🙏 Acknowledgments

- Texas College of Management & IT
- Mr. Ashish Gautam (Course Instructor)
- Bootstrap team for the responsive framework
- Font Awesome for icons
- Flask and SQLAlchemy documentation

---

**Note:** Remember to change the SECRET_KEY in `app.py` before deploying to production!

Made with ❤️ for Web Technology Assignment

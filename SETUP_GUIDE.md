# Hotel Booking System - Complete Setup Guide

## 📋 Quick Start Guide

This guide will help you set up and run the Hotel Booking System on your local machine.

## 🎯 What You'll Need

Before you begin, make sure you have:
- Python 3.8 or higher installed
- A web browser (Chrome, Firefox, Safari, or Edge)
- A text editor or IDE (VS Code, PyCharm, etc.) - Optional but recommended

## 📥 Step-by-Step Installation

### Step 1: Extract the Project Files

1. Extract the `hotel_booking_system` folder to your desired location
2. You should see this structure:
   ```
   hotel_booking_system/
   ├── app.py
   ├── requirements.txt
   ├── README.md
   ├── static/
   ├── templates/
   └── .gitignore
   ```

### Step 2: Open Terminal/Command Prompt

**Windows:**
- Press `Win + R`
- Type `cmd` and press Enter
- Navigate to the project folder:
  ```
  cd path\to\hotel_booking_system
  ```

**Mac/Linux:**
- Open Terminal
- Navigate to the project folder:
  ```
  cd path/to/hotel_booking_system
  ```

### Step 3: Install Python Dependencies

Run this command to install required packages:

```bash
pip install Flask==2.3.0 Flask-SQLAlchemy==3.0.5 Werkzeug==2.3.0
```

**Note:** If you get a permission error, try:
- Windows: `pip install --user Flask==2.3.0 Flask-SQLAlchemy==3.0.5 Werkzeug==2.3.0`
- Mac/Linux: `pip3 install Flask==2.3.0 Flask-SQLAlchemy==3.0.5 Werkzeug==2.3.0`

### Step 4: Run the Application

Execute the Flask application:

```bash
python app.py
```

Or on Mac/Linux:
```bash
python3 app.py
```

You should see output like:
```
Default admin user created: username=admin, password=admin123
Sample rooms added to database
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

### Step 5: Open in Browser

Open your web browser and go to:
```
http://localhost:5000
```

🎉 **Congratulations!** The Hotel Booking System is now running!

## 🔑 Default Login Credentials

### Admin Account
- **Username:** `admin`
- **Password:** `admin123`
- **Access:** Full admin dashboard, room management, booking management

### Guest Account
- Create a new account by clicking "Register" on the homepage
- Fill in the registration form with your details

## 📖 How to Use the System

### For Guests:

1. **Register/Login**
   - Click "Register" to create a new account
   - Or click "Login" if you already have an account

2. **Browse Rooms**
   - Click "Browse Rooms" in the navigation
   - Use filters to find rooms by type or price
   - Click "View Details" to see full room information

3. **Book a Room**
   - Click "Book Now" on any available room
   - Select check-in and check-out dates
   - Choose number of guests
   - Add any special requests
   - Click "Confirm Booking"

4. **Manage Bookings**
   - Go to "My Dashboard" to view all your bookings
   - See active and past bookings
   - Cancel bookings if needed

5. **Update Profile**
   - Click your username in the navigation
   - Select "Profile"
   - Update email or change password

### For Administrators:

1. **Login as Admin**
   - Username: `admin`
   - Password: `admin123`

2. **Admin Dashboard**
   - View statistics (total rooms, pending bookings, etc.)
   - Quick access to all admin functions

3. **Manage Rooms**
   - Click "Manage Rooms" to view all rooms
   - Add new rooms with "Add New Room" button
   - Edit existing rooms by clicking "Edit"
   - Delete rooms (only if no active bookings)

4. **Manage Bookings**
   - Click "View All Bookings" to see all reservations
   - Filter bookings by status
   - Update booking status (Pending → Confirmed, etc.)
   - View detailed booking information

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'flask'"
**Solution:** Install Flask using:
```bash
pip install Flask Flask-SQLAlchemy Werkzeug
```

### "Address already in use" error
**Solution:** Another application is using port 5000. Either:
- Close the other application
- Or edit `app.py` and change the port number in the last line:
  ```python
  app.run(debug=True, host='0.0.0.0', port=5001)  # Changed to 5001
  ```

### "Permission denied" when installing packages
**Solution:** 
- Windows: Run Command Prompt as Administrator
- Mac/Linux: Use `sudo pip3 install ...` or `pip3 install --user ...`

### Page not loading / 404 errors
**Solution:**
- Make sure you're accessing `http://localhost:5000` (not `https`)
- Check that the Flask server is still running in the terminal
- Restart the application by pressing `Ctrl+C` and running `python app.py` again

### Database errors
**Solution:**
- Delete the `hotel.db` file if it exists
- Restart the application - it will create a fresh database

## 📂 Project File Descriptions

### Main Files:
- **app.py** - Main Flask application with all routes and database models
- **requirements.txt** - List of Python package dependencies
- **README.md** - Project documentation and overview

### Static Files:
- **static/css/style.css** - Custom CSS styling
- **static/js/script.js** - Custom JavaScript for interactivity

### Templates (HTML):
- **base.html** - Base template with navigation and footer
- **index.html** - Homepage
- **login.html** - Login page
- **register.html** - Registration page
- **browse_rooms.html** - Room listing with filters
- **room_details.html** - Detailed room information
- **book_room.html** - Booking form
- **guest_dashboard.html** - Guest's personal dashboard
- **profile.html** - User profile page
- **admin_dashboard.html** - Admin control panel
- **admin_rooms.html** - Room management page
- **admin_bookings.html** - Booking management page
- **add_room.html** - Add new room form
- **edit_room.html** - Edit room form
- **404.html** - Page not found error
- **500.html** - Server error page

## 💾 Database Information

The application uses SQLite database (`hotel.db`) which is automatically created on first run.

### Database Tables:
1. **users** - Stores user accounts (guests and admin)
2. **rooms** - Stores room information
3. **bookings** - Stores booking records

### Sample Data:
On first run, the application automatically creates:
- 1 admin account
- 4 sample rooms (Single, Double, Deluxe, Suite)

## 🚀 Running in Production

**Important:** Before deploying to a production server:

1. Change the SECRET_KEY in `app.py`:
   ```python
   app.config['SECRET_KEY'] = 'your-very-long-random-secret-key-here'
   ```

2. Set DEBUG to False:
   ```python
   app.run(debug=False, host='0.0.0.0', port=5000)
   ```

3. Use a production-grade database (PostgreSQL, MySQL) instead of SQLite

4. Use a production server like Gunicorn or uWSGI

5. Set up HTTPS with SSL certificate

## 📝 Testing Checklist

Before submitting, test all these features:

### Guest Features:
- [ ] Register new account
- [ ] Login and logout
- [ ] Browse and filter rooms
- [ ] View room details
- [ ] Book a room
- [ ] View bookings in dashboard
- [ ] Cancel a booking
- [ ] Update profile
- [ ] Change password

### Admin Features:
- [ ] Login as admin
- [ ] View dashboard statistics
- [ ] Add new room
- [ ] Edit existing room
- [ ] Delete room
- [ ] View all bookings
- [ ] Filter bookings by status
- [ ] Update booking status

### Responsive Design:
- [ ] Test on desktop browser (full screen)
- [ ] Test on tablet (resize browser to ~768px)
- [ ] Test on mobile (resize browser to ~375px)
- [ ] Test on actual mobile device if possible

## 🎓 Assignment Submission Checklist

Make sure you have:
- [ ] All code files with proper comments
- [ ] README.md with project information
- [ ] Screenshots of all pages
- [ ] Database with sample data
- [ ] GitHub repository link
- [ ] Documentation PDF
- [ ] Project runs without errors

## 📞 Getting Help

If you encounter any issues:

1. Check the error message in the terminal
2. Review the troubleshooting section above
3. Make sure all files are in the correct locations
4. Verify Python and packages are properly installed
5. Contact your instructor if problems persist

## ✅ Success Indicators

You'll know everything is working when:
- ✅ The application starts without errors
- ✅ You can access http://localhost:5000 in your browser
- ✅ You can login as admin with the default credentials
- ✅ You can register a new guest account
- ✅ All pages load correctly
- ✅ You can create, view, and manage bookings

## 🎉 Next Steps

Once the application is running:
1. Test all features thoroughly
2. Take screenshots of all pages
3. Document any issues or enhancements
4. Prepare your submission documentation
5. Upload to GitHub repository
6. Submit according to assignment guidelines

---

**Good Luck with Your Assignment! 🚀**

If you have any questions, don't hesitate to reach out to your instructor or classmates for help.

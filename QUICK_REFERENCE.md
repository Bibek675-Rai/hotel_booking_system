# Quick Reference Card - Hotel Booking System

## 🚀 Quick Start
```bash
cd hotel_booking_system
pip install -r requirements.txt
python app.py
```
Open browser: http://localhost:5000

## 🔑 Login Credentials
**Admin:** admin / admin123  
**Guest:** Register new account

## 📁 File Structure
```
hotel_booking_system/
├── app.py              # Main application
├── requirements.txt    # Dependencies
├── README.md          # Documentation
├── static/
│   ├── css/style.css  # Custom styles
│   └── js/script.js   # Custom JavaScript
└── templates/         # HTML templates (17 files)
```

## 🎯 Key Features

### Database Models
- **User:** Authentication & profiles
- **Room:** Hotel room information
- **Booking:** Reservation records

### Routes Overview
| Route | Access | Description |
|-------|--------|-------------|
| `/` | Public | Home page |
| `/register` | Public | Registration |
| `/login` | Public | Login |
| `/logout` | User | Logout |
| `/rooms` | Public | Browse rooms |
| `/room/<id>` | Public | Room details |
| `/book/<id>` | User | Book room |
| `/guest/dashboard` | Guest | Guest dashboard |
| `/profile` | User | User profile |
| `/admin/dashboard` | Admin | Admin panel |
| `/admin/rooms` | Admin | Manage rooms |
| `/admin/bookings` | Admin | Manage bookings |

## 💻 Code Snippets

### Add New Route
```python
@app.route('/your-route')
@login_required
def your_function():
    return render_template('your_template.html')
```

### Query Database
```python
# Get all rooms
rooms = Room.query.all()

# Get specific room
room = Room.query.get(room_id)

# Filter rooms
available_rooms = Room.query.filter_by(is_available=True).all()
```

### Add Flash Message
```python
flash('Your message here', 'success')  # or 'danger', 'warning', 'info'
```

## 🎨 Frontend Customization

### Add Custom CSS
Edit: `static/css/style.css`

### Add Custom JS
Edit: `static/js/script.js`

### Create New Template
1. Create file in `templates/`
2. Extend base: `{% extends "base.html" %}`
3. Add content: `{% block content %}...{% endblock %}`

## 🔧 Common Tasks

### Reset Database
```bash
# Delete database file
rm hotel.db

# Restart application (creates fresh DB)
python app.py
```

### Change Port
In `app.py` last line:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Change 5000 to 5001
```

### Add New Room Type
In `templates/add_room.html` and `templates/edit_room.html`:
```html
<option value="NewType">New Type</option>
```

## 📝 Testing URLs

- Home: http://localhost:5000/
- Register: http://localhost:5000/register
- Login: http://localhost:5000/login
- Rooms: http://localhost:5000/rooms
- Guest Dashboard: http://localhost:5000/guest/dashboard
- Admin Dashboard: http://localhost:5000/admin/dashboard

## 🐛 Common Issues & Fixes

| Issue | Solution |
|-------|----------|
| Module not found | `pip install Flask Flask-SQLAlchemy` |
| Port already in use | Change port or kill process |
| Database error | Delete `hotel.db` and restart |
| Template not found | Check file name and path |
| Static files not loading | Clear browser cache |

## 📊 Database Schema Quick View

**Users Table:**
- id, username, email, password (hashed), role, created_at

**Rooms Table:**
- id, room_number, room_type, price, capacity, amenities, description, image_url, is_available, created_at

**Bookings Table:**
- id, user_id (FK), room_id (FK), check_in, check_out, guests, total_price, status, special_requests, created_at

## 🎓 Assignment Checklist

- [ ] All pages working
- [ ] Responsive design tested
- [ ] Screenshots taken
- [ ] Comments in code
- [ ] README.md complete
- [ ] GitHub repository created
- [ ] requirements.txt included
- [ ] Documentation prepared

## 📞 Help Resources

- Flask Documentation: https://flask.palletsprojects.com/
- Bootstrap Docs: https://getbootstrap.com/docs/
- SQLAlchemy Docs: https://docs.sqlalchemy.org/
- Jinja2 Template Docs: https://jinja.palletsprojects.com/

## 💡 Tips for Success

1. **Test thoroughly** - Check all features before submission
2. **Take screenshots** - Document every page
3. **Comment your code** - Explain complex logic
4. **Version control** - Commit regularly to GitHub
5. **Backup often** - Keep copies of your work
6. **Mobile responsive** - Test on different screen sizes
7. **Error handling** - Test edge cases
8. **Security** - Never commit passwords or secret keys

---

**Created for:** BIT233 Web Technology Assignment  
**Institution:** Texas College of Management & IT

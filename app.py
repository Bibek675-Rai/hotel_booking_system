"""
Hotel Booking System - Main Application
A complete Flask application for hotel room booking with user authentication
"""

# Import required libraries
from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from datetime import datetime, timedelta
from functools import wraps
import os

# Initialize Flask application
app = Flask(__name__)

# Configuration settings
app.config['SECRET_KEY'] = 'your-secret-key-here-change-this'  # Change this in production!
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///hotel.db'  # SQLite database file
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads/rooms'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'gif', 'webp'}

# Initialize database
db = SQLAlchemy(app)


# ============================================================================
# DATABASE MODELS
# ============================================================================

class User(db.Model):
    """
    User Model - Stores user information for both guests and admins
    """
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)  # Hashed password
    role = db.Column(db.String(20), default='guest')  # 'guest' or 'admin'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship: One user can have many bookings
    bookings = db.relationship('Booking', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<User {self.username}>'


class Room(db.Model):
    """
    Room Model - Stores hotel room information
    """
    __tablename__ = 'rooms'
    
    id = db.Column(db.Integer, primary_key=True)
    room_number = db.Column(db.String(10), unique=True, nullable=False)
    room_type = db.Column(db.String(50), nullable=False)  # Single, Double, Suite, etc.
    price = db.Column(db.Float, nullable=False)  # Price per night
    capacity = db.Column(db.Integer, nullable=False)  # Number of guests
    amenities = db.Column(db.Text)  # WiFi, AC, TV, etc. (comma-separated)
    description = db.Column(db.Text)
    image_url = db.Column(db.String(200), default='default-room.jpg')
    is_available = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship: One room can have many bookings
    bookings = db.relationship('Booking', backref='room', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Room {self.room_number} - {self.room_type}>'


class Booking(db.Model):
    """
    Booking Model - Stores room booking information
    Establishes relationships between users and rooms
    """
    __tablename__ = 'bookings'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # Foreign Keys
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    room_id = db.Column(db.Integer, db.ForeignKey('rooms.id'), nullable=False)
    
    # Booking details
    check_in = db.Column(db.Date, nullable=False)
    check_out = db.Column(db.Date, nullable=False)
    guests = db.Column(db.Integer, nullable=False)
    total_price = db.Column(db.Float, nullable=False)
    
    # Booking status: Pending, Confirmed, Cancelled, Completed
    status = db.Column(db.String(20), default='Pending')
    
    # Additional information
    special_requests = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Booking {self.id} - Room {self.room_id} by User {self.user_id}>'
    
    def get_nights(self):
        """Calculate number of nights for this booking"""
        return (self.check_out - self.check_in).days


# ============================================================================
# AUTHENTICATION DECORATORS
# ============================================================================

def login_required(f):
    """
    Decorator to protect routes - user must be logged in
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to access this page.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


def admin_required(f):
    """
    Decorator to protect admin routes - user must be admin
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to access this page.', 'warning')
            return redirect(url_for('login'))
        
        user = User.query.get(session['user_id'])
        if not user or user.role != 'admin':
            flash('Access denied. Admin privileges required.', 'danger')
            return redirect(url_for('index'))
        
        return f(*args, **kwargs)
    return decorated_function


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def allowed_file(filename):
    """
    Check if file extension is allowed
    """
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']


def check_room_availability(room_id, check_in, check_out, exclude_booking_id=None):
    """
    Check if a room is available for the given date range
    Returns True if available, False if already booked
    """
    # Query for overlapping bookings (not cancelled or completed)
    query = Booking.query.filter(
        Booking.room_id == room_id,
        Booking.status.in_(['Pending', 'Confirmed']),
        Booking.check_in < check_out,
        Booking.check_out > check_in
    )
    
    # Exclude current booking when updating
    if exclude_booking_id:
        query = query.filter(Booking.id != exclude_booking_id)
    
    conflicting_bookings = query.all()
    return len(conflicting_bookings) == 0


def calculate_total_price(room_id, check_in, check_out):
    """
    Calculate total price for a booking
    """
    room = Room.query.get(room_id)
    if not room:
        return 0
    
    nights = (check_out - check_in).days
    return room.price * nights


# ============================================================================
# PUBLIC ROUTES
# ============================================================================

@app.route('/')
def index():
    """
    Home page - Shows featured rooms
    """
    rooms = Room.query.filter_by(is_available=True).limit(6).all()
    return render_template('index.html', rooms=rooms)


@app.route('/register', methods=['GET', 'POST'])
def register():
    """
    User Registration Page
    """
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')
        
        # Validation
        if not username or not email or not password:
            flash('All fields are required.', 'danger')
            return redirect(url_for('register'))
        
        if password != confirm_password:
            flash('Passwords do not match.', 'danger')
            return redirect(url_for('register'))
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long.', 'danger')
            return redirect(url_for('register'))
        
        # Check if username or email already exists
        if User.query.filter_by(username=username).first():
            flash('Username already exists.', 'danger')
            return redirect(url_for('register'))
        
        if User.query.filter_by(email=email).first():
            flash('Email already registered.', 'danger')
            return redirect(url_for('register'))
        
        # Create new user with hashed password
        hashed_password = generate_password_hash(password)
        new_user = User(username=username, email=email, password=hashed_password)
        
        db.session.add(new_user)
        db.session.commit()
        
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    """
    User Login Page
    """
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        # Find user by username
        user = User.query.filter_by(username=username).first()
        
        # Verify user and password
        if user and check_password_hash(user.password, password):
            # Store user info in session
            session['user_id'] = user.id
            session['username'] = user.username
            session['role'] = user.role
            
            flash(f'Welcome back, {user.username}!', 'success')
            
            # Redirect based on role
            if user.role == 'admin':
                return redirect(url_for('admin_dashboard'))
            else:
                return redirect(url_for('guest_dashboard'))
        else:
            flash('Invalid username or password.', 'danger')
    
    return render_template('login.html')


@app.route('/logout')
def logout():
    """
    Logout - Clear session
    """
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))


@app.route('/rooms')
def browse_rooms():
    """
    Browse all available rooms
    """
    # Get filter parameters
    room_type = request.args.get('room_type')
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    
    # Build query
    query = Room.query.filter_by(is_available=True)
    
    if room_type:
        query = query.filter_by(room_type=room_type)
    
    if min_price:
        query = query.filter(Room.price >= min_price)
    
    if max_price:
        query = query.filter(Room.price <= max_price)
    
    rooms = query.all()
    
    # Get unique room types for filter
    room_types = db.session.query(Room.room_type).distinct().all()
    room_types = [rt[0] for rt in room_types]
    
    return render_template('browse_rooms.html', rooms=rooms, room_types=room_types)


@app.route('/room/<int:room_id>')
def room_details(room_id):
    """
    View detailed information about a specific room
    """
    room = Room.query.get_or_404(room_id)
    return render_template('room_details.html', room=room)


# ============================================================================
# GUEST ROUTES (Login Required)
# ============================================================================

@app.route('/guest/dashboard')
@login_required
def guest_dashboard():
    """
    Guest Dashboard - View bookings and profile
    """
    user = User.query.get(session['user_id'])
    
    # Get all bookings for this user
    bookings = Booking.query.filter_by(user_id=user.id).order_by(Booking.created_at.desc()).all()
    
    # Separate active and past bookings
    active_bookings = [b for b in bookings if b.status in ['Pending', 'Confirmed']]
    past_bookings = [b for b in bookings if b.status in ['Cancelled', 'Completed']]
    
    return render_template('guest_dashboard.html', 
                         user=user, 
                         active_bookings=active_bookings,
                         past_bookings=past_bookings)


@app.route('/book/<int:room_id>', methods=['GET', 'POST'])
@login_required
def book_room(room_id):
    """
    Book a room
    """
    room = Room.query.get_or_404(room_id)
    
    if request.method == 'POST':
        check_in_str = request.form.get('check_in')
        check_out_str = request.form.get('check_out')
        guests = request.form.get('guests', type=int)
        special_requests = request.form.get('special_requests', '')
        
        # Convert date strings to date objects
        try:
            check_in = datetime.strptime(check_in_str, '%Y-%m-%d').date()
            check_out = datetime.strptime(check_out_str, '%Y-%m-%d').date()
        except ValueError:
            flash('Invalid date format.', 'danger')
            return redirect(url_for('book_room', room_id=room_id))
        
        # Validation
        if check_in < datetime.now().date():
            flash('Check-in date cannot be in the past.', 'danger')
            return redirect(url_for('book_room', room_id=room_id))
        
        if check_out <= check_in:
            flash('Check-out date must be after check-in date.', 'danger')
            return redirect(url_for('book_room', room_id=room_id))
        
        if guests < 1 or guests > room.capacity:
            flash(f'Number of guests must be between 1 and {room.capacity}.', 'danger')
            return redirect(url_for('book_room', room_id=room_id))
        
        # Check availability
        if not check_room_availability(room_id, check_in, check_out):
            flash('Room is not available for selected dates.', 'danger')
            return redirect(url_for('book_room', room_id=room_id))
        
        # Calculate total price
        total_price = calculate_total_price(room_id, check_in, check_out)
        
        # Create booking
        booking = Booking(
            user_id=session['user_id'],
            room_id=room_id,
            check_in=check_in,
            check_out=check_out,
            guests=guests,
            total_price=total_price,
            special_requests=special_requests,
            status='Pending'
        )
        
        db.session.add(booking)
        db.session.commit()
        
        flash('Booking request submitted successfully! Awaiting confirmation.', 'success')
        return redirect(url_for('guest_dashboard'))
    
    # For GET request, show booking form with today's date
    today = datetime.now().date().isoformat()
    return render_template('book_room.html', room=room, today=today)


@app.route('/booking/<int:booking_id>/cancel', methods=['POST'])
@login_required
def cancel_booking(booking_id):
    """
    Cancel a booking
    """
    booking = Booking.query.get_or_404(booking_id)
    
    # Check if user owns this booking
    if booking.user_id != session['user_id']:
        flash('Unauthorized action.', 'danger')
        return redirect(url_for('guest_dashboard'))
    
    # Only allow cancellation of pending or confirmed bookings
    if booking.status not in ['Pending', 'Confirmed']:
        flash('This booking cannot be cancelled.', 'warning')
        return redirect(url_for('guest_dashboard'))
    
    booking.status = 'Cancelled'
    db.session.commit()
    
    flash('Booking cancelled successfully.', 'success')
    return redirect(url_for('guest_dashboard'))


@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    """
    User profile page - view and edit profile
    """
    user = User.query.get(session['user_id'])
    
    if request.method == 'POST':
        email = request.form.get('email')
        current_password = request.form.get('current_password')
        new_password = request.form.get('new_password')
        
        # Update email
        if email and email != user.email:
            if User.query.filter_by(email=email).first():
                flash('Email already in use.', 'danger')
            else:
                user.email = email
                flash('Email updated successfully.', 'success')
        
        # Update password
        if current_password and new_password:
            if check_password_hash(user.password, current_password):
                if len(new_password) >= 6:
                    user.password = generate_password_hash(new_password)
                    flash('Password updated successfully.', 'success')
                else:
                    flash('New password must be at least 6 characters.', 'danger')
            else:
                flash('Current password is incorrect.', 'danger')
        
        db.session.commit()
        return redirect(url_for('profile'))
    
    return render_template('profile.html', user=user)


# ============================================================================
# ADMIN ROUTES (Admin Required)
# ============================================================================

@app.route('/admin/dashboard')
@admin_required
def admin_dashboard():
    """
    Admin Dashboard - Overview of bookings and rooms
    """
    # Statistics
    total_rooms = Room.query.count()
    total_bookings = Booking.query.count()
    pending_bookings = Booking.query.filter_by(status='Pending').count()
    confirmed_bookings = Booking.query.filter_by(status='Confirmed').count()
    
    # Recent bookings
    recent_bookings = Booking.query.order_by(Booking.created_at.desc()).limit(10).all()
    
    return render_template('admin_dashboard.html',
                         total_rooms=total_rooms,
                         total_bookings=total_bookings,
                         pending_bookings=pending_bookings,
                         confirmed_bookings=confirmed_bookings,
                         recent_bookings=recent_bookings)


@app.route('/admin/rooms')
@admin_required
def admin_rooms():
    """
    Admin - Manage all rooms
    """
    rooms = Room.query.all()
    return render_template('admin_rooms.html', rooms=rooms)


@app.route('/admin/room/add', methods=['GET', 'POST'])
@admin_required
def add_room():
    """
    Admin - Add new room
    """
    if request.method == 'POST':
        room_number = request.form.get('room_number')
        room_type = request.form.get('room_type')
        price = request.form.get('price', type=float)
        capacity = request.form.get('capacity', type=int)
        amenities = request.form.get('amenities')
        description = request.form.get('description')
        
        # Handle image upload
        image_url = 'default-room.jpg'
        if 'room_image' in request.files:
            file = request.files['room_image']
            if file and file.filename != '' and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                # Add timestamp to filename to make it unique
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f"{timestamp}_{filename}"
                
                # Create upload directory if it doesn't exist
                upload_path = os.path.join(app.root_path, app.config['UPLOAD_FOLDER'])
                os.makedirs(upload_path, exist_ok=True)
                
                # Save file
                file.save(os.path.join(upload_path, filename))
                image_url = filename
        
        # Validation
        if not room_number or not room_type or not price or not capacity:
            flash('Please fill in all required fields.', 'danger')
            return redirect(url_for('add_room'))
        
        # Check if room number already exists
        if Room.query.filter_by(room_number=room_number).first():
            flash('Room number already exists.', 'danger')
            return redirect(url_for('add_room'))
        
        # Create new room
        room = Room(
            room_number=room_number,
            room_type=room_type,
            price=price,
            capacity=capacity,
            amenities=amenities,
            description=description,
            image_url=image_url
        )
        
        db.session.add(room)
        db.session.commit()
        
        flash('Room added successfully!', 'success')
        return redirect(url_for('admin_rooms'))
    
    return render_template('add_room.html')


@app.route('/admin/room/<int:room_id>/edit', methods=['GET', 'POST'])
@admin_required
def edit_room(room_id):
    """
    Admin - Edit existing room
    """
    room = Room.query.get_or_404(room_id)
    
    if request.method == 'POST':
        room.room_number = request.form.get('room_number')
        room.room_type = request.form.get('room_type')
        room.price = request.form.get('price', type=float)
        room.capacity = request.form.get('capacity', type=int)
        room.amenities = request.form.get('amenities')
        room.description = request.form.get('description')
        room.is_available = request.form.get('is_available') == 'on'
        
        # Handle image upload
        if 'room_image' in request.files:
            file = request.files['room_image']
            if file and file.filename != '' and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                # Add timestamp to filename to make it unique
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f"{timestamp}_{filename}"
                
                # Create upload directory if it doesn't exist
                upload_path = os.path.join(app.root_path, app.config['UPLOAD_FOLDER'])
                os.makedirs(upload_path, exist_ok=True)
                
                # Delete old image if it's not the default
                if room.image_url != 'default-room.jpg':
                    old_image_path = os.path.join(upload_path, room.image_url)
                    if os.path.exists(old_image_path):
                        try:
                            os.remove(old_image_path)
                        except:
                            pass
                
                # Save new file
                file.save(os.path.join(upload_path, filename))
                room.image_url = filename
        
        db.session.commit()
        
        flash('Room updated successfully!', 'success')
        return redirect(url_for('admin_rooms'))
    
    return render_template('edit_room.html', room=room)


@app.route('/admin/room/<int:room_id>/delete', methods=['POST'])
@admin_required
def delete_room(room_id):
    """
    Admin - Delete room (only if no active bookings)
    """
    room = Room.query.get_or_404(room_id)
    
    # Check for active bookings
    active_bookings = Booking.query.filter(
        Booking.room_id == room_id,
        Booking.status.in_(['Pending', 'Confirmed'])
    ).count()
    
    if active_bookings > 0:
        flash('Cannot delete room with active bookings.', 'danger')
        return redirect(url_for('admin_rooms'))
    
    db.session.delete(room)
    db.session.commit()
    
    flash('Room deleted successfully!', 'success')
    return redirect(url_for('admin_rooms'))


@app.route('/admin/bookings')
@admin_required
def admin_bookings():
    """
    Admin - View all bookings
    """
    # Get filter parameters
    status = request.args.get('status')
    
    query = Booking.query
    
    if status:
        query = query.filter_by(status=status)
    
    bookings = query.order_by(Booking.created_at.desc()).all()
    
    return render_template('admin_bookings.html', bookings=bookings)


@app.route('/admin/booking/<int:booking_id>/update-status', methods=['POST'])
@admin_required
def update_booking_status(booking_id):
    """
    Admin - Update booking status
    """
    booking = Booking.query.get_or_404(booking_id)
    new_status = request.form.get('status')
    
    if new_status in ['Pending', 'Confirmed', 'Cancelled', 'Completed']:
        booking.status = new_status
        db.session.commit()
        flash('Booking status updated successfully!', 'success')
    else:
        flash('Invalid status.', 'danger')
    
    return redirect(url_for('admin_bookings'))


# ============================================================================
# ERROR HANDLERS
# ============================================================================

@app.errorhandler(404)
def page_not_found(e):
    """Handle 404 errors"""
    return render_template('404.html'), 404


@app.errorhandler(500)
def internal_server_error(e):
    """Handle 500 errors"""
    return render_template('500.html'), 500


# ============================================================================
# DATABASE INITIALIZATION
# ============================================================================

def init_db():
    """
    Initialize database and create tables
    """
    with app.app_context():
        db.create_all()
        
        # Create default admin user if doesn't exist
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            admin = User(
                username='admin',
                email='admin@hotel.com',
                password=generate_password_hash('admin123'),
                role='admin'
            )
            db.session.add(admin)
            db.session.commit()
            print('Default admin user created: username=admin, password=admin123')
        
        # Add sample rooms if database is empty
        if Room.query.count() == 0:
            sample_rooms = [
                Room(
                    room_number='101',
                    room_type='Single',
                    price=50.00,
                    capacity=1,
                    amenities='WiFi, AC, TV, Mini Bar',
                    description='Cozy single room perfect for solo travelers.',
                    image_url='room-single.jpg'
                ),
                Room(
                    room_number='102',
                    room_type='Double',
                    price=80.00,
                    capacity=2,
                    amenities='WiFi, AC, TV, Mini Bar, Room Service',
                    description='Comfortable double room with modern amenities.',
                    image_url='room-double.jpg'
                ),
                Room(
                    room_number='201',
                    room_type='Deluxe',
                    price=120.00,
                    capacity=2,
                    amenities='WiFi, AC, TV, Mini Bar, Room Service, Balcony',
                    description='Luxurious deluxe room with city view.',
                    image_url='room-deluxe.jpg'
                ),
                Room(
                    room_number='301',
                    room_type='Suite',
                    price=200.00,
                    capacity=4,
                    amenities='WiFi, AC, TV, Mini Bar, Room Service, Balcony, Kitchen',
                    description='Spacious suite with separate living area.',
                    image_url='room-suite.jpg'
                ),
            ]
            
            for room in sample_rooms:
                db.session.add(room)
            
            db.session.commit()
            print('Sample rooms added to database')


# ============================================================================
# RUN APPLICATION
# ============================================================================

if __name__ == '__main__':
    # Initialize database
    init_db()
    
    # Run Flask application
    # Debug mode should be False in production
    app.run(debug=True, host='0.0.0.0', port=5000)

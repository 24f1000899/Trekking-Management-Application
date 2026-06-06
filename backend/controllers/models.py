# from controllers.database import db
# from flask_security import UserMixin, RoleMixin

# class User(db.Model, UserMixin):
#     id = db.Column(db.Integer, primary_key=True)
#     email = db.Column(db.String(120), unique=True, nullable=False)
#     password = db.Column(db.String(255), nullable=False)
#     active = db.Column(db.Boolean(), default=True)
    
#     fs_uniquifier = db.Column(db.String(255), unique=True, nullable=False)
#     fs_token_uniquifier = db.Column(db.String(255), unique=True, nullable=False)
    
#     roles = db.relationship('Role', secondary='user_roles')
    

# class Role(db.Model, RoleMixin):
#     id = db.Column(db.Integer(), primary_key=True)
#     name = db.Column(db.String(80), unique=True)
#     description = db.Column(db.String(255))
    
# class UserRoles(db.Model):
#     id = db.Column(db.Integer(), primary_key=True)
#     user_id = db.Column(db.Integer(), db.ForeignKey('user.id', ondelete='CASCADE'))
#     role_id = db.Column(db.Integer(), db.ForeignKey('role.id', ondelete='CASCADE'))
    
    



from datetime import datetime
from controllers.database import db
from flask_security import UserMixin, RoleMixin


# =========================
# Association Table
# =========================

class UserRoles(db.Model):
    __tablename__ = "user_roles"

    id = db.Column(db.Integer(), primary_key=True)

    user_id = db.Column(
        db.Integer(),
        db.ForeignKey('users.id', ondelete='CASCADE')
    )

    role_id = db.Column(
        db.Integer(),
        db.ForeignKey('roles.id', ondelete='CASCADE')
    )


# =========================
# User Model
# =========================

class User(db.Model, UserMixin):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    full_name = db.Column(db.String(120), nullable=False)

    email = db.Column(db.String(120), unique=True, nullable=False)

    password = db.Column(db.String(255), nullable=False)

    phone = db.Column(db.String(15))

    active = db.Column(db.Boolean(), default=True)

    is_blacklisted = db.Column(db.Boolean(), default=False)

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    # Flask Security Required Fields
    fs_uniquifier = db.Column(
        db.String(255),
        unique=True,
        nullable=False
    )

    fs_token_uniquifier = db.Column(
        db.String(255),
        unique=True,
        nullable=False
    )

    # Relationships
    roles = db.relationship(
        'Role',
        secondary='user_roles',
        backref=db.backref('users', lazy='dynamic')
    )

    bookings = db.relationship(
        'Booking',
        backref='user',
        lazy=True,
        cascade="all, delete-orphan"
    )

    assigned_treks = db.relationship(
        'Trek',
        backref='assigned_staff',
        lazy=True
    )

    # Optional Staff Profile
    staff_profile = db.relationship(
        'StaffProfile',
        backref='user',
        uselist=False
    )

    def __repr__(self):
        return f"<User {self.email}>"



# =========================
# Role Model
# =========================

class Role(db.Model, RoleMixin):
    __tablename__ = "roles"

    id = db.Column(db.Integer(), primary_key=True)

    name = db.Column(db.String(80), unique=True)

    description = db.Column(db.String(255))

    def __repr__(self):
        return f"<Role {self.name}>"



# =========================
# Staff Profile Model
# =========================

class StaffProfile(db.Model):
    __tablename__ = "staff_profiles"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id'),
        nullable=False,
        unique=True
    )

    experience_years = db.Column(db.Integer)

    emergency_contact = db.Column(db.String(15))

    specialization = db.Column(db.String(120))

    status = db.Column(
        db.String(50),
        default="AVAILABLE"
    )

    joined_on = db.Column(
        db.Date,
        default=datetime.utcnow
    )



# =========================
# Trek Model
# =========================

class Trek(db.Model):
    __tablename__ = "treks"

    id = db.Column(db.Integer, primary_key=True)

    trek_name = db.Column(
        db.String(150),
        nullable=False
    )

    location = db.Column(
        db.String(150),
        nullable=False
    )

    description = db.Column(db.Text)

    difficulty = db.Column(
        db.String(50),
        nullable=False
    )

    duration_days = db.Column(
        db.Integer,
        nullable=False
    )

    available_slots = db.Column(
        db.Integer,
        nullable=False
    )

    booked_slots = db.Column(
        db.Integer,
        default=0
    )

    price = db.Column(db.Float)

    start_date = db.Column(db.Date)

    end_date = db.Column(db.Date)

    status = db.Column(
        db.String(50),
        default="PENDING"
    )

    assigned_staff_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id')
    )

    created_at = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    bookings = db.relationship(
        'Booking',
        backref='trek',
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<Trek {self.trek_name}>"



# =========================
# Booking Model
# =========================

class Booking(db.Model):
    __tablename__ = "bookings"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey('users.id'),
        nullable=False
    )

    trek_id = db.Column(
        db.Integer,
        db.ForeignKey('treks.id'),
        nullable=False
    )

    booking_date = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    status = db.Column(
        db.String(50),
        default="BOOKED"
    )

    payment_status = db.Column(
        db.String(50),
        default="PENDING"
    )

    participants_count = db.Column(
        db.Integer,
        default=1
    )

    # Prevent duplicate booking
    __table_args__ = (
        db.UniqueConstraint(
            'user_id',
            'trek_id',
            name='unique_user_trek'
        ),
    )

    def __repr__(self):
        return f"<Booking User:{self.user_id} Trek:{self.trek_id}>"


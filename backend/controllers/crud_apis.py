# from flask_login import current_user
from flask_restful import Resource
from flask import request, jsonify, make_response
from flask_security import utils, auth_token_required, roles_required, hash_password, current_user

from controllers.database import db
from controllers.models import *
from controllers.user_datastore import user_datastore

from uuid import uuid4

from datetime import datetime

from sqlalchemy.orm import joinedload


from extensions import cache



from celery.result import AsyncResult

from flask import send_from_directory

from zoneinfo import ZoneInfo

from celery_app import celery

import os


# CRUD APIs



class BookingAPI(Resource):

    @auth_token_required
    @roles_required("user")
    def post(self):

        data = request.get_json()

        
        user_id = current_user.id

        trek_id = data.get("trek_id")

        trek = Trek.query.get(trek_id)

        if not trek:
            return {"message": "Trek not found"}, 404

        if trek.status != "OPEN":
            return {"message": "Booking closed"}, 400

        if trek.booked_slots >= trek.available_slots:
            return {"message": "Trek full"}, 400

        existing_booking = Booking.query.filter_by(
            user_id=user_id, trek_id=trek_id
        ).first()

        if existing_booking:
            return {"message": "Already booked"}, 400

        booking = Booking(user_id=user_id, trek_id=trek_id)

        trek.booked_slots += 1

        db.session.add(booking)
        
        db.session.commit()
        
        cache.delete("admin_bookings")
        cache.delete("admin_stats")
        cache.delete(f"user_dashboard_{current_user.id}")
        cache.clear()

        return {"message": "Booking successful"}, 201

    @auth_token_required
    def get(self):

        bookings = Booking.query.all()

        booking_list = []

        for booking in bookings:

            booking_list.append(
                {
                    "booking_id": booking.id,
                    "user_id": booking.user_id,
                    "trek_name": booking.trek.trek_name,
                    "status": booking.status,
                    "booking_date": booking.booking_date,
                }
            )

        return booking_list, 200


class MyBookingsAPI(Resource):

    @auth_token_required
    @roles_required("user")
    def get(self):

        bookings = Booking.query.filter_by(
            user_id=current_user.id
        ).all()

        booking_list = []

        for booking in bookings:

            trek = booking.trek
            
            booking_time = (
                booking.booking_date
                .replace(tzinfo=ZoneInfo("UTC"))
                .astimezone(ZoneInfo("Asia/Kolkata"))
            )

            booking_list.append({

                "booking_id": booking.id,

                "booking_status": booking.status,

                "payment_status": booking.payment_status,

                "booking_date": booking_time.strftime(
                    "%d-%m-%Y %I:%M %p"
                ),

                "participants_count": booking.participants_count,

                # Trek Details

                "trek_id": trek.id,

                "trek_name": trek.trek_name,

                "location": trek.location,

                "description": trek.description,

                "difficulty": trek.difficulty,

                "duration_days": trek.duration_days,

                "price": trek.price,

                "available_slots": trek.available_slots,

                "booked_slots": trek.booked_slots,

                "trek_status": trek.status,

                "start_date": str(trek.start_date),

                "end_date": str(trek.end_date),

                "assigned_staff": (
                    trek.assigned_staff.full_name
                    if trek.assigned_staff
                    else "Not Assigned"
                )
            })

        return booking_list, 200


class CancelBookingAPI(Resource):

    @auth_token_required
    @roles_required("user")
    def delete(self, booking_id):

        

        booking = Booking.query.get(booking_id)

        if not booking:
            return {"message": "Booking not found"}, 404

        # Security check
        if booking.user_id != current_user.id:

            return {"message": "Unauthorized"}, 403

        booking.status = "CANCELLED"

        # Reduce booked slots
        booking.trek.booked_slots -= 1

        db.session.commit()
        
        cache.delete("admin_bookings")
        cache.delete("admin_stats")
        cache.delete(f"user_dashboard_{current_user.id}")
        cache.clear()

        return {"message": "Booking cancelled successfully"}, 200


class StaffAPI(Resource):

    @auth_token_required
    @roles_required("admin")
    def post(self):

        data = request.get_json()

        full_name = data.get("full_name")
        email = data.get("email")
        password = data.get("password")
        phone = data.get("phone")

        experience_years = data.get("experience_years")
        specialization = data.get("specialization")
        emergency_contact = data.get("emergency_contact")

        # Validation
        if not full_name or not email or not password:

            return {"message": "Required fields missing"}, 400

        # Check existing user
        existing_user = user_datastore.find_user(email=email)

        if existing_user:

            return {"message": "User already exists"}, 409

        # Get staff role
        staff_role = user_datastore.find_role("staff")

        # Create staff user
        staff_user = user_datastore.create_user(
            full_name=full_name,
            email=email,
            password=hash_password(password),
            phone=phone,
            fs_uniquifier=str(uuid4()),
            fs_token_uniquifier=str(uuid4()),
            roles=[staff_role],
        )

        db.session.commit()

        # Create staff profile
        staff_profile = StaffProfile(
            user_id=staff_user.id,
            experience_years=experience_years,
            specialization=specialization,
            emergency_contact=emergency_contact,
        )

        db.session.add(staff_profile)

        db.session.commit()

        return {
            "message": "Staff created successfully",
            "staff_details": {
                "id": staff_user.id,
                "name": staff_user.full_name,
                "email": staff_user.email,
                "role": "staff",
            },
        }, 201


class AssignStaffAPI(Resource):

    @auth_token_required
    @roles_required("admin")
    def put(self, trek_id):

        data = request.get_json()

        staff_id = data.get("staff_id")

        # Find trek
        trek = Trek.query.get(trek_id)

        if not trek:
            return {"message": "Trek not found"}, 404

        # Find staff user
        staff_user = User.query.get(staff_id)

        if not staff_user:
            return {"message": "Staff user not found"}, 404

        # Check role
        user_roles = [role.name for role in staff_user.roles]

        if "staff" not in user_roles:

            return {"message": "User is not a staff member"}, 400

        # Assign staff
        trek.assigned_staff_id = staff_user.id

        db.session.commit()
        
        
        cache.delete("staff_list")
        cache.delete("manage_staff")
        cache.delete("all_treks")
        cache.delete("trek_history")

        return {
            "message": "Staff assigned successfully",
            "trek": trek.trek_name,
            "staff": staff_user.full_name,
        }, 200
            
            



class StaffTreksAPI(Resource):

    @auth_token_required
    @roles_required("staff")
    def get(self):

        try:

            cache_key = f"staff_treks_{current_user.id}"

            cached = cache.get(cache_key)

            if cached:

                print("Returning Staff Treks From Redis Cache")

                return cached, 200

            print("Fetching Staff Treks From Database")

            treks = Trek.query.filter_by(
                assigned_staff_id=current_user.id
            ).all()

            print("TREKS FOUND:", len(treks))

            trek_list = []

            for trek in treks:
                
                created_time = (
                    trek.created_at
                    .replace(tzinfo=ZoneInfo("UTC"))
                    .astimezone(ZoneInfo("Asia/Kolkata"))
                )

                trek_list.append({

                    "id": trek.id,

                    "trek_name": trek.trek_name,

                    "location": trek.location,

                    "description": trek.description,

                    "difficulty": trek.difficulty,

                    "duration_days": trek.duration_days,

                    "available_slots": trek.available_slots,

                    "booked_slots": trek.booked_slots,

                    "price": trek.price,

                    "status": trek.status,

                    "start_date": str(trek.start_date),

                    "end_date": str(trek.end_date),

                    "created_at": created_time.strftime(
                        "%d-%m-%Y %I:%M %p"
                    ),

                    "assigned_staff": {

                        "id": trek.assigned_staff.id,

                        "full_name": trek.assigned_staff.full_name,

                        "email": trek.assigned_staff.email

                    } if trek.assigned_staff else None

                })

            cache.set(

                cache_key,

                trek_list,

                timeout=300

            )

            return trek_list, 200

        except Exception as e:

            print("STAFF TREKS ERROR:", str(e))

            return {

                "error": str(e)

            }, 500


class StaffUpdateTrekAPI(Resource):

    @auth_token_required
    @roles_required("staff")
    def put(self, trek_id):

        user = current_user

        trek = Trek.query.get(trek_id)

        if not trek:
            return {"message": "Trek not found"}, 404

        # Security check
        if trek.assigned_staff_id != user.id:

            return {"message": "Unauthorized"}, 403

        data = request.get_json()

        trek.status = data.get("status", trek.status)

        trek.available_slots = data.get("available_slots", trek.available_slots)

        db.session.commit()
        
        cache.delete(f"staff_dashboard_{current_user.id}")
        cache.delete(f"staff_treks_{current_user.id}")
        cache.delete("trek_history")
        cache.delete("all_treks")
        cache.clear()

        return {"message": "Trek updated successfully"}, 200


class TrekParticipantsAPI(Resource):

    @auth_token_required
    @roles_required("staff")
    def get(self, trek_id):

        trek = Trek.query.get_or_404(trek_id)

        if trek.assigned_staff_id != current_user.id:
            return {
                "message": "Unauthorized"
            }, 403

        participants = []

        for booking in trek.bookings:
            
            booking_time = (
                booking.booking_date
                .replace(tzinfo=ZoneInfo("UTC"))
                .astimezone(ZoneInfo("Asia/Kolkata"))
            )

            participants.append({

                "booking_id": booking.id,

                "full_name": booking.user.full_name,

                "email": booking.user.email,

                "phone": booking.user.phone,

                "booking_date":
                booking_time.strftime(
                    "%d-%m-%Y %I:%M %p"
                ),

                "booking_status":
                booking.status,

                "payment_status":
                booking.payment_status,

                "participants_count":
                booking.participants_count
            })

        return {

            "trek_name":
            trek.trek_name,

            "total_participants":
            len(participants),

            "participants":
            participants

        }, 200


# -----------------------------------------------------------------------------------------
        
        
        
class AdminStatsAPI(Resource):

    @auth_token_required
    @roles_required("admin")
    def get(self):

        cached = cache.get("admin_stats")

        if cached:

            print("Returning Admin Stats From Cache")

            return cached

        response = {

            "total_treks": Trek.query.count(),

            "total_users": User.query.join(
                User.roles
            ).filter(
                Role.name == "user"
            ).count(),

            "total_staff": User.query.join(
                User.roles
            ).filter(
                Role.name == "staff"
            ).count(),

            "total_bookings": Booking.query.count()

        }

        cache.set(

            "admin_stats",

            response,

            timeout=300

        )

        return response
        
        
        
class ManageUsersAPI(Resource):

    @auth_token_required
    @roles_required("admin")
    def get(self):

        cached = cache.get("manage_users")

        if cached:

            print("Returning Users From Redis Cache")

            return cached, 200

        users = User.query.join(
            User.roles
        ).filter(
            Role.name == "user"
        ).all()

        result = []

        for user in users:
            
            created_time = (
                user.created_at
                .replace(tzinfo=ZoneInfo("UTC"))
                .astimezone(ZoneInfo("Asia/Kolkata"))
            )

            result.append({

                "id": user.id,

                "full_name": user.full_name,

                "email": user.email,

                "phone": user.phone,

                "active": user.active,

                "is_blacklisted": user.is_blacklisted,

                "created_at": created_time.strftime(
                    "%d-%m-%Y %I:%M %p"
                ),

                "total_bookings":
                    len(user.bookings)

            })

        cache.set(
            "manage_users",
            result,
            timeout=300
        )

        return result, 200
        
    
    
    
class SingleUserAPI(Resource):

    @auth_token_required
    @roles_required("admin")
    def put(self, user_id):

        user = User.query.get(user_id)

        if not user:
            return {
                "message":"User not found"
            },404

        data = request.get_json()

        user.active = data.get(
            "active",
            user.active
        )

        user.is_blacklisted = data.get(
            "is_blacklisted",
            user.is_blacklisted
        )

        db.session.commit()
        
        cache.delete("manage_users")
        cache.delete("admin_stats")

        return {
            "message":"User updated"
        },200
        
        
        
        
    @auth_token_required
    @roles_required("admin")
    def delete(self,user_id):

        user = User.query.get(user_id)

        if not user:
            return {
                "message":"User not found"
            },404

        db.session.delete(user)

        db.session.commit()
        
        cache.delete("manage_users")
        cache.delete("admin_stats")

        return {
            "message":"User deleted"
        },200
        
    
    
    
    
class AdminBookingsAPI(Resource):

    @auth_token_required
    @roles_required("admin")
    def get(self):

        cached = cache.get("admin_bookings")

        if cached:

            print("Returning Admin Bookings From Redis Cache")

            return cached, 200

        print("Fetching Admin Bookings From Database")

        bookings = Booking.query.all()

        result = []

        for booking in bookings:
            
            booking_time = (
                booking.booking_date
                .replace(tzinfo=ZoneInfo("UTC"))
                .astimezone(ZoneInfo("Asia/Kolkata"))
            )

            result.append({

                "booking_id": booking.id,

                "user_name": booking.user.full_name,

                "user_email": booking.user.email,

                "trek_name": booking.trek.trek_name,

                "booking_date": booking_time.strftime(
                    "%d-%m-%Y %I:%M %p"
                ),

                "booking_status": booking.status,

                "payment_status": booking.payment_status,

                "participants_count": booking.participants_count

            })

        cache.set(

            "admin_bookings",

            result,

            timeout=300

        )

        return result, 200


        
        
        
        
class TrekAPI(Resource):

    # =========================
    # GET ALL TREKS
    # =========================

    @auth_token_required
    def get(self):

        # -------------------------
        # CHECK REDIS CACHE
        # -------------------------

        cached_treks = cache.get("all_treks")

        if cached_treks:

            print("Returning Treks From Redis Cache")

            return make_response(
                jsonify(cached_treks),
                200
            )

        print("Fetching Treks From Database")

        treks = Trek.query.all()

        trek_data = []

        for trek in treks:
            
            created_time = (
                trek.created_at
                .replace(tzinfo=ZoneInfo("UTC"))
                .astimezone(ZoneInfo("Asia/Kolkata"))
            )

            trek_data.append({

                "id": trek.id,

                "trek_name": trek.trek_name,

                "location": trek.location,

                "description": trek.description,

                "difficulty": trek.difficulty,

                "duration_days": trek.duration_days,

                "available_slots": trek.available_slots,

                "booked_slots": trek.booked_slots,

                "price": trek.price,

                "start_date": str(trek.start_date),

                "end_date": str(trek.end_date),

                "status": trek.status,

                "created_at": created_time.strftime(
                    "%d-%m-%Y %I:%M %p"
                ),

                "assigned_staff": {

                    "id": trek.assigned_staff.id,

                    "full_name": trek.assigned_staff.full_name,

                    "email": trek.assigned_staff.email

                } if trek.assigned_staff else None

            })

        # -------------------------
        # STORE IN REDIS CACHE
        # -------------------------

        cache.set(

            "all_treks",

            trek_data,

            timeout=300

        )

        return make_response(

            jsonify(trek_data),

            200

        )


    # =========================
    # CREATE TREK
    # =========================

    @auth_token_required
    @roles_required("admin")
    def post(self):

        data = request.get_json()

        try:

            new_trek = Trek(

                trek_name=data.get("trek_name"),

                location=data.get("location"),

                description=data.get("description"),

                difficulty=data.get("difficulty"),

                duration_days=int(
                    data.get("duration_days")
                ),

                available_slots=int(
                    data.get("available_slots")
                ),

                booked_slots=0,

                price=float(
                    data.get("price")
                ),

                start_date=datetime.strptime(

                    data.get("start_date"),

                    "%Y-%m-%d"

                ).date(),

                end_date=datetime.strptime(

                    data.get("end_date"),

                    "%Y-%m-%d"

                ).date(),

                status=data.get("status"),

                assigned_staff_id=data.get(
                    "assigned_staff_id"
                )

            )

            db.session.add(new_trek)

            db.session.commit()

            # -------------------------
            # CLEAR CACHE
            # -------------------------
            
            cache.delete("all_treks")
            cache.delete("admin_stats")
            cache.delete("trek_history")
            cache.clear()

            print("Redis Cache Cleared")

            return make_response(

                jsonify({

                    "message": "Trek created successfully"

                }),

                201

            )

        except Exception as e:

            print(e)

            return make_response(

                jsonify({

                    "message": str(e)

                }),

                500

            )


class SingleTrekAPI(Resource):

    # =========================
    # UPDATE TREK
    # =========================

    @auth_token_required
    @roles_required("admin")
    def put(self, trek_id):

        trek = Trek.query.get(trek_id)

        if not trek:

            return {
                "message": "Trek not found"
            }, 404

        data = request.get_json()

        try:

            trek.trek_name = data.get(
                "trek_name",
                trek.trek_name
            )

            trek.location = data.get(
                "location",
                trek.location
            )

            trek.description = data.get(
                "description",
                trek.description
            )

            trek.difficulty = data.get(
                "difficulty",
                trek.difficulty
            )

            trek.duration_days = int(
                data.get(
                    "duration_days",
                    trek.duration_days
                )
            )

            trek.available_slots = int(
                data.get(
                    "available_slots",
                    trek.available_slots
                )
            )

            trek.price = float(
                data.get(
                    "price",
                    trek.price
                )
            )

            trek.status = data.get(
                "status",
                trek.status
            )

            trek.assigned_staff_id = data.get(
                "assigned_staff_id",
                trek.assigned_staff_id
            )

            # START DATE

            if data.get("start_date"):

                trek.start_date = datetime.strptime(
                    data.get("start_date"),
                    "%Y-%m-%d"
                ).date()

            # END DATE

            if data.get("end_date"):

                trek.end_date = datetime.strptime(
                    data.get("end_date"),
                    "%Y-%m-%d"
                ).date()

            db.session.commit()

            # -------------------------
            # CLEAR REDIS CACHE
            # -------------------------
            
            cache.delete("all_treks")
            cache.delete("admin_stats")
            cache.delete("trek_history")
            cache.clear() 

            print("Redis Cache Cleared (UPDATE)")
            
            
            return {
                "message":
                    "Trek updated successfully"
            }, 200
            
            

        except Exception as e:

            db.session.rollback()

            print(e)

            return {
                "message": str(e)
            }, 500

    # =========================
    # DELETE TREK
    # =========================

    @auth_token_required
    @roles_required("admin")
    def delete(self, trek_id):

        trek = Trek.query.get(trek_id)

        if not trek:

            return make_response(jsonify({"message": "Trek not found"}), 404)

        db.session.delete(trek)

        db.session.commit()
        
        # -------------------------
        # CLEAR REDIS CACHE
        # -------------------------
        
        cache.delete("all_treks")
        cache.delete("admin_stats")
        cache.delete("trek_history")
        cache.clear()

        print("Redis Cache Cleared (DELETE)")

        return make_response(jsonify({"message": "Trek deleted successfully"}), 200)
    
    
    
    
    

class StaffListAPI(Resource):

    @auth_token_required
    @roles_required("admin")
    def get(self):

        cached = cache.get("staff_list")

        if cached:

            return cached, 200

        staff_users = User.query.join(
            User.roles
        ).filter(
            Role.name == "staff"
        ).all()

        staff_list = []

        for staff in staff_users:

            staff_list.append({

                "id": staff.id,

                "full_name": staff.full_name,

                "email": staff.email

            })

        cache.set(
            "staff_list",
            staff_list,
            timeout=300
        )

        return staff_list, 200
        
        
        
        
        

# ==========================================
# MANAGE STAFF API
# ==========================================

class ManageStaffAPI(Resource):

    # =========================
    # GET ALL STAFF
    # =========================

    @auth_token_required
    @roles_required("admin")
    def get(self):

        all_users = User.query.all()

        staff_users = []

        for user in all_users:

            role_names = [
                role.name for role in user.roles
            ]

            if 'staff' in role_names:

                staff_users.append(user)

        data = []

        for user in staff_users:

            profile = user.staff_profile
            
            created_time = (
                user.created_at
                .replace(tzinfo=ZoneInfo("UTC"))
                .astimezone(ZoneInfo("Asia/Kolkata"))
            )

            data.append({

                "id": user.id,

                "full_name": user.full_name,

                "email": user.email,

                "phone": user.phone,

                "active": user.active,

                "is_blacklisted": user.is_blacklisted,

                "created_at": created_time.strftime(
                    "%d-%m-%Y %I:%M %p"
                ),

                "staff_profile": {

                    "experience_years":
                        profile.experience_years
                        if profile else None,

                    "emergency_contact":
                        profile.emergency_contact
                        if profile else None,

                    "specialization":
                        profile.specialization
                        if profile else None,

                    "status":
                        profile.status
                        if profile else None,

                    "joined_on":
                        str(profile.joined_on)
                        if profile and profile.joined_on
                        else None
                }
            })

        return data, 200


    # =========================
    # CREATE STAFF
    # =========================

    @auth_token_required
    @roles_required("admin")
    def post(self):

        data = request.get_json()

        try:

            staff_role = user_datastore.find_role(
                'staff'
            )

            if not staff_role:

                return {
                    "message": "Staff role missing"
                }, 400

            # CREATE USER

            new_staff = user_datastore.create_user(

                full_name=data.get('full_name'),

                email=data.get('email'),

                password=hash_password(
                    data.get('password')
                ),

                phone=data.get('phone'),

                active=True,

                roles=[staff_role]
            )

            db.session.commit()
            

            # CREATE STAFF PROFILE

            joined_on = None

            if data.get('joined_on'):

                joined_on = datetime.strptime(
                    data.get('joined_on'),
                    "%Y-%m-%d"
                ).date()

            staff_profile = StaffProfile(

                user_id=new_staff.id,

                experience_years=data.get(
                    'experience_years'
                ),

                emergency_contact=data.get(
                    'emergency_contact'
                ),

                specialization=data.get(
                    'specialization'
                ),

                status=data.get(
                    'status'
                ),

                joined_on=joined_on
            )

            db.session.add(staff_profile)

            db.session.commit()
            
            cache.delete("staff_list")
            cache.delete("manage_staff")
            cache.delete("admin_stats")
            cache.delete("all_treks")
            cache.delete("trek_history")

            return {
                "message":
                    "Staff created successfully"
            }, 201

        except Exception as e:

            db.session.rollback()

            print(e)

            return {
                "message": str(e)
            }, 500
            
            
            
            
            
            
            
    # =========================
    # UPDATE STAFF
    # =========================

    
    @auth_token_required
    @roles_required("admin")
    def put(self, staff_id):

        user = User.query.get(staff_id)

        if not user:

            return {
                "message": "Staff not found"
            }, 404

        data = request.get_json()

        try:

            # -------------------------
            # UPDATE USER TABLE
            # -------------------------

            user.full_name = data.get(
                "full_name",
                user.full_name
            )

            user.email = data.get(
                "email",
                user.email
            )

            user.phone = data.get(
                "phone",
                user.phone
            )

            user.active = data.get(
                "active",
                user.active
            )

            user.is_blacklisted = data.get(
                "is_blacklisted",
                user.is_blacklisted
            )

            # PASSWORD UPDATE

            if data.get("password"):

                user.password = hash_password(
                    data.get("password")
                )

            # -------------------------
            # UPDATE STAFF PROFILE
            # -------------------------

            profile = user.staff_profile

            if profile:

                profile.experience_years = data.get(
                    "experience_years",
                    profile.experience_years
                )

                profile.emergency_contact = data.get(
                    "emergency_contact",
                    profile.emergency_contact
                )

                profile.specialization = data.get(
                    "specialization",
                    profile.specialization
                )

                profile.status = data.get(
                    "status",
                    profile.status
                )

                if data.get("joined_on"):

                    profile.joined_on = datetime.strptime(
                        data.get("joined_on"),
                        "%Y-%m-%d"
                    ).date()

            db.session.commit()
            
            cache.delete("staff_list")
            cache.delete("manage_staff")
            cache.delete("admin_stats")
            cache.delete("all_treks")
            cache.delete("trek_history")

            return {
                "message":
                    "Staff updated successfully"
            }, 200

        except Exception as e:

            db.session.rollback()

            print(e)

            return {
                "message": str(e)
            }, 500


    # =========================
    # DELETE STAFF
    # =========================

    
    @auth_token_required
    @roles_required("admin")
    def delete(self, staff_id):

        user = User.query.get(staff_id)

        if not user:

            return {
                "message": "Staff not found"
            }, 404

        if user.staff_profile:

            db.session.delete(
                user.staff_profile
            )

        db.session.delete(user)

        db.session.commit()
        
        cache.delete("staff_list")
        cache.delete("manage_staff")
        cache.delete("admin_stats")
        cache.delete("all_treks")
        cache.delete("trek_history")

        return {
            "message":
                "Staff deleted successfully"
        }, 200


# ==========================================
# DELETE STAFF
# ==========================================

class DeleteStaffAPI(Resource):

    @auth_token_required
    @roles_required('admin')
    def delete(self, staff_id):

        user = User.query.get(staff_id)

        if not user:

            return {
                "message": "Staff not found"
            }, 404

        # Delete profile first

        if user.staff_profile:

            db.session.delete(user.staff_profile)

        db.session.delete(user)

        db.session.commit()

        return {
            "message": "Staff deleted successfully"
        }, 200
        
        
        
        
        
class StaffDashboardAPI(Resource):

    @auth_token_required
    @roles_required("staff")
    def get(self):

        cache_key = f"staff_dashboard_{current_user.id}"

        cached = cache.get(cache_key)

        if cached:

            print("Returning Staff Dashboard From Cache")

            return cached

        treks = Trek.query.filter_by(

            assigned_staff_id=current_user.id

        ).all()

        total_participants = sum(

            len(trek.bookings)

            for trek in treks

        )

        response = {

            "assigned_treks": len(treks),

            "participants": total_participants

        }

        cache.set(

            cache_key,

            response,

            timeout=300

        )

        return response
        
        
        
        
      
      
      
      
### ========================= USER APIS ========================= ## 
        
        
        
        
class UserDashboardAPI(Resource):

    @auth_token_required
    @roles_required("user")
    def get(self):

        cache_key = f"user_dashboard_{current_user.id}"

        cached = cache.get(cache_key)

        if cached:

            return cached

        available_treks = Trek.query.filter(

            Trek.status=="OPEN",

            Trek.available_slots>Trek.booked_slots

        ).count()

        my_bookings = Booking.query.filter_by(

            user_id=current_user.id

        ).count()

        completed = Booking.query.join(Trek).filter(

            Booking.user_id==current_user.id,

            Trek.status=="COMPLETED"

        ).count()

        response = {

            "available_treks": available_treks,

            "my_bookings": my_bookings,

            "completed_treks": completed

        }

        cache.set(

            cache_key,

            response,

            timeout=300

        )

        return response
        
    
    
    
    
    
class AvailableTreksAPI(Resource):

    @auth_token_required
    @roles_required("user")
    def get(self):

        location = request.args.get("location", "")
        difficulty = request.args.get("difficulty", "")
        duration = request.args.get("duration", "")

        # Different filters should have different cache keys
        cache_key = (
            f"user_available_treks:"
            f"{location}:"
            f"{difficulty}:"
            f"{duration}"
        )

        cached = cache.get(cache_key)

        if cached:

            print("Returning Available Treks From Redis Cache")

            return cached, 200

        print("Fetching Available Treks From Database")

        query = Trek.query.filter(
            Trek.status == "OPEN",
            Trek.available_slots > Trek.booked_slots
        )
        

        if location:

            query = query.filter(
                Trek.location.ilike(f"%{location}%")
            )

        if difficulty:

            query = query.filter(
                Trek.difficulty == difficulty
            )

        if duration:

            query = query.filter(
                Trek.duration_days <= int(duration)
            )

        treks = query.all()

        result = []

        for trek in treks:

            result.append({

                "id": trek.id,

                "trek_name": trek.trek_name,

                "location": trek.location,

                "description": trek.description,

                "difficulty": trek.difficulty,

                "duration_days": trek.duration_days,

                "available_slots": trek.available_slots,

                "booked_slots": trek.booked_slots,

                "price": trek.price,

                "start_date": str(trek.start_date),

                "end_date": str(trek.end_date),

                "status": trek.status

            })

        cache.set(
            cache_key,
            result,
            timeout=300
        )

        return result, 200
    
    
    
    
class UserProfileAPI(Resource):

    @auth_token_required
    @roles_required("user")
    def get(self):

        return {

            "full_name": current_user.full_name,

            "email": current_user.email,

            "phone": current_user.phone

        }, 200

    @auth_token_required
    @roles_required("user")
    def put(self):

        data = request.get_json()

        current_user.full_name = data.get(
            "full_name",
            current_user.full_name
        )

        current_user.phone = data.get(
            "phone",
            current_user.phone
        )

        db.session.commit()
        
        cache.delete(f"user_dashboard_{current_user.id}")

        return {
            "message": "Profile updated"
        }, 200
        
        
        
        
        
        
### --------------------------------------------------------------------------------------------


   
    
    
class TrekHistoryAPI(Resource):

    @auth_token_required
    @roles_required("admin")
    def get(self):

        cached = cache.get("trek_history")

        if cached:

            print("Returning Trek History From Redis Cache")

            return cached, 200

        print("Fetching Trek History From Database")

        treks = Trek.query.order_by(
            Trek.created_at.desc()
        ).all()

        result = []

        for trek in treks:
            
            created_time = (
                trek.created_at
                .replace(tzinfo=ZoneInfo("UTC"))
                .astimezone(ZoneInfo("Asia/Kolkata"))
            )

            result.append({

                "id": trek.id,

                "trek_name": trek.trek_name,

                "location": trek.location,

                "description": trek.description,

                "difficulty": trek.difficulty,

                "duration_days": trek.duration_days,

                "price": trek.price,

                "available_slots": trek.available_slots,

                "booked_slots": trek.booked_slots,

                "status": trek.status,

                "start_date":

                    trek.start_date.strftime("%d-%m-%Y")

                    if trek.start_date

                    else "",

                "end_date":

                    trek.end_date.strftime("%d-%m-%Y")

                    if trek.end_date

                    else "",

                "created_at":
                    created_time.strftime(
                        "%d-%m-%Y %I:%M %p"
                    ),

                "assigned_staff":

                    trek.assigned_staff.full_name

                    if trek.assigned_staff

                    else "Not Assigned"

            })

        cache.set(

            "trek_history",

            result,

            timeout=300

        )

        return result, 200
    
    
    
    
# ============================================================
# ADMIN USER HISTORY
# ============================================================

class AdminUserHistoryAPI(Resource):

    @auth_token_required
    @roles_required('admin')

    def get(self, user_id):

        user = User.query.get(user_id)

        if not user:

            return make_response(

                jsonify({

                    "message": "User not found"

                }),

                404

            )

        bookings = (

            Booking.query

            .options(

                joinedload(Booking.trek)

            )

            .filter_by(user_id=user_id)

            .order_by(

                Booking.booking_date.desc()

            )

            .all()

        )

        history = []

        booked = 0
        cancelled = 0
        completed = 0

        for booking in bookings:

            trek = booking.trek
            
            booking_time = (
                booking.booking_date
                .replace(tzinfo=ZoneInfo("UTC"))
                .astimezone(ZoneInfo("Asia/Kolkata"))
            )
            
            joined_time = (
                user.created_at
                .replace(tzinfo=ZoneInfo("UTC"))
                .astimezone(ZoneInfo("Asia/Kolkata"))
            )


            if booking.status == "BOOKED":
                booked += 1

            elif booking.status == "CANCELLED":
                cancelled += 1

            elif booking.status == "COMPLETED":
                completed += 1

            history.append({

                "booking_id": booking.id,

                "booking_status": booking.status,

                "payment_status": booking.payment_status,

                "participants": booking.participants_count,

                "booking_date": booking_time.strftime(
                    "%d-%m-%Y %I:%M %p"
                ),

                "trek": {

                    "id": trek.id,

                    "trek_name": trek.trek_name,

                    "location": trek.location,

                    "description": trek.description,

                    "difficulty": trek.difficulty,

                    "duration": trek.duration_days,

                    "price": trek.price,

                    "available_slots": trek.available_slots,

                    "booked_slots": trek.booked_slots,

                    "status": trek.status,

                    "assigned_staff":

                        trek.assigned_staff.full_name

                        if trek.assigned_staff

                        else "Not Assigned",

                    "start_date":

                        trek.start_date.strftime("%d-%m-%Y")

                        if trek.start_date

                        else "-",

                    "end_date":

                        trek.end_date.strftime("%d-%m-%Y")

                        if trek.end_date

                        else "-"

                }

            })

        return make_response(

            jsonify({

                "user": {

                    "id": user.id,

                    "full_name": user.full_name,

                    "email": user.email,

                    "phone": user.phone,

                    "active": user.active,

                    "blacklisted": user.is_blacklisted,

                    "joined":

                        joined_time.strftime("%d-%m-%Y %I:%M %p")

                },

                "statistics": {

                    "total_bookings": len(bookings),

                    "booked": booked,

                    "cancelled": cancelled,

                    "completed": completed

                },

                "history": history

            }),

            200

        )
        
        
        
        
        
        
        
        
class ExportHistoryAPI(Resource):

    @auth_token_required
    @roles_required("user")
    def post(self):

        bookings = Booking.query.filter_by(
            user_id=current_user.id
        ).all()

        export_data = []

        for booking in bookings:

            trek = booking.trek
            
            booking_time = (
                booking.booking_date
                .replace(tzinfo=ZoneInfo("UTC"))
                .astimezone(ZoneInfo("Asia/Kolkata"))
            )

            export_data.append({

                "booking_id": booking.id,

                "user_id": booking.user.id,

                "user_name": booking.user.full_name,

                "trek_name": trek.trek_name,

                "location": trek.location,

                "difficulty": trek.difficulty,

                "booking_status": booking.status,

                "payment_status": booking.payment_status,

                "participants": booking.participants_count,

                "booking_date": booking_time.strftime(
                    "%d-%m-%Y %I:%M %p"
                ),

                "start_date": str(trek.start_date),

                "end_date": str(trek.end_date)

            })

        from tasks.export_tasks import export_booking_history

        task = export_booking_history.delay(

            current_user.id,

            export_data

        )

        return {

            "task_id": task.id

        }, 202
        
        
        
class ExportStatusAPI(Resource):

    @auth_token_required
    def get(self, task_id):

        task = AsyncResult(task_id, app=celery)

        if task.successful():

            return {

                "state": "SUCCESS",

                "filename": task.result["filename"]

            }

        elif task.failed():

            return {

                "state": "FAILURE"

            }

        return {

            "state": task.state

        }
        
        
        
class DownloadCSVAPI(Resource):

    @auth_token_required
    def get(self, filename):

        export_folder = os.path.join(
            os.getcwd(),
            "exports"
        )

        return send_from_directory(

            export_folder,

            filename,

            as_attachment=True

        )
from flask_login import current_user
from flask_restful import Resource
from flask import request, jsonify, make_response
from flask_security import utils, auth_token_required, roles_required, hash_password

from controllers.database import db
from controllers.models import *
from controllers.user_datastore import user_datastore

from uuid import uuid4

#CRUD APIs


class TrekAPI(Resource):

    @auth_token_required
    @roles_required('admin')
    def post(self):

        data = request.get_json()

        trek = Trek(
            trek_name=data.get("trek_name"),
            location=data.get("location"),
            description=data.get("description"),
            difficulty=data.get("difficulty"),
            duration_days=data.get("duration_days"),
            available_slots=data.get("available_slots"),
            price=data.get("price"),
            start_date=data.get("start_date"),
            end_date=data.get("end_date"),
            status="OPEN"
        )

        db.session.add(trek)
        db.session.commit()

        return make_response(
            jsonify({
                "message": "Trek created successfully"
            }),
            201
        )
        
        
        

    def get(self):

        treks = Trek.query.all()

        trek_list = []

        for trek in treks:

            trek_list.append({
                "id": trek.id,
                "trek_name": trek.trek_name,
                "location": trek.location,
                "difficulty": trek.difficulty,
                "duration_days": trek.duration_days,
                "available_slots": trek.available_slots,
                "booked_slots": trek.booked_slots,
                "status": trek.status
            })

        return make_response(
            jsonify(trek_list),
            200
        )
        



class SingleTrekAPI(Resource):

    @auth_token_required
    @roles_required('admin')
    def put(self, trek_id):

        trek = Trek.query.get(trek_id)

        if not trek:
            return {"message": "Trek not found"}, 404

        data = request.get_json()

        trek.trek_name = data.get(
            "trek_name",
            trek.trek_name
        )

        trek.location = data.get(
            "location",
            trek.location
        )

        trek.difficulty = data.get(
            "difficulty",
            trek.difficulty
        )

        trek.available_slots = data.get(
            "available_slots",
            trek.available_slots
        )

        trek.status = data.get(
            "status",
            trek.status
        )

        db.session.commit()

        return {
            "message": "Trek updated successfully"
        }, 200
        
        
        
    
    @auth_token_required
    @roles_required('admin')
    def delete(self, trek_id):

        trek = Trek.query.get(trek_id)

        if not trek:
            return {"message": "Trek not found"}, 404

        db.session.delete(trek)
        db.session.commit()

        return {
            "message": "Trek deleted successfully"
        }, 200
        
        
        

class BookingAPI(Resource):

    @auth_token_required
    @roles_required('user')
    def post(self):

        data = request.get_json()

        
        current_user = utils.get_current_user()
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
            user_id=user_id,
            trek_id=trek_id
        ).first()

        if existing_booking:
            return {
                "message": "Already booked"
            }, 400

        booking = Booking(
            user_id=user_id,
            trek_id=trek_id
        )

        trek.booked_slots += 1

        db.session.add(booking)
        db.session.commit()

        return {
            "message": "Booking successful"
        }, 201
        
        
        
        
    @auth_token_required
    def get(self):

        bookings = Booking.query.all()

        booking_list = []

        for booking in bookings:

            booking_list.append({
                "booking_id": booking.id,
                "user_id": booking.user_id,
                "trek_name": booking.trek.trek_name,
                "status": booking.status,
                "booking_date": booking.booking_date
            })

        return booking_list, 200
    
    
    

class MyBookingsAPI(Resource):

    @auth_token_required
    @roles_required('user')
    def get(self):

        current_user = utils.get_current_user()

        bookings = Booking.query.filter_by(
            user_id=current_user.id
        ).all()

        booking_list = []

        for booking in bookings:

            booking_list.append({
                "booking_id": booking.id,
                "trek_name": booking.trek.trek_name,
                "location": booking.trek.location,
                "status": booking.status,
                "payment_status": booking.payment_status,
                "booking_date": booking.booking_date
            })

        return booking_list, 200

    
    

class CancelBookingAPI(Resource):

    @auth_token_required
    @roles_required('user')
    def delete(self, booking_id):

        current_user = utils.get_current_user()

        booking = Booking.query.get(booking_id)

        if not booking:
            return {
                "message": "Booking not found"
            }, 404

        # Security check
        if booking.user_id != current_user.id:

            return {
                "message": "Unauthorized"
            }, 403

        booking.status = "CANCELLED"

        # Reduce booked slots
        booking.trek.booked_slots -= 1

        db.session.commit()

        return {
            "message": "Booking cancelled successfully"
        }, 200

    
    
    

class StaffAPI(Resource):

    @auth_token_required
    @roles_required('admin')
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

            return {
                "message": "Required fields missing"
            }, 400

        # Check existing user
        existing_user = user_datastore.find_user(
            email=email
        )

        if existing_user:

            return {
                "message": "User already exists"
            }, 409

        # Get staff role
        staff_role = user_datastore.find_role('staff')

        # Create staff user
        staff_user = user_datastore.create_user(
            full_name=full_name,
            email=email,
            password=hash_password(password),
            phone=phone,
            fs_uniquifier=str(uuid4()),
            fs_token_uniquifier=str(uuid4()),
            roles=[staff_role]
        )

        db.session.commit()

        # Create staff profile
        staff_profile = StaffProfile(
            user_id=staff_user.id,
            experience_years=experience_years,
            specialization=specialization,
            emergency_contact=emergency_contact
        )

        db.session.add(staff_profile)

        db.session.commit()

        return {
            "message": "Staff created successfully",
            "staff_details": {
                "id": staff_user.id,
                "name": staff_user.full_name,
                "email": staff_user.email,
                "role": "staff"
            }
        }, 201
        
        
        

class AssignStaffAPI(Resource):

    @auth_token_required
    @roles_required('admin')
    def put(self, trek_id):

        data = request.get_json()

        staff_id = data.get("staff_id")

        # Find trek
        trek = Trek.query.get(trek_id)

        if not trek:
            return {
                "message": "Trek not found"
            }, 404

        # Find staff user
        staff_user = User.query.get(staff_id)

        if not staff_user:
            return {
                "message": "Staff user not found"
            }, 404

        # Check role
        user_roles = [
            role.name
            for role in staff_user.roles
        ]

        if 'staff' not in user_roles:

            return {
                "message": "User is not a staff member"
            }, 400

        # Assign staff
        trek.assigned_staff_id = staff_user.id

        db.session.commit()

        return {
            "message": "Staff assigned successfully",
            "trek": trek.trek_name,
            "staff": staff_user.full_name
        }, 200




class StaffTreksAPI(Resource):

    @auth_token_required
    @roles_required('staff')
    def get(self):

        user = utils.get_current_user()

        treks = Trek.query.filter_by(
            assigned_staff_id=user.id
        ).all()

        trek_list = []

        for trek in treks:

            trek_list.append({
                "id": trek.id,
                "trek_name": trek.trek_name,
                "location": trek.location,
                "difficulty": trek.difficulty,
                "status": trek.status,
                "available_slots": trek.available_slots,
                "booked_slots": trek.booked_slots
            })

        return trek_list, 200
    
    
    

class StaffUpdateTrekAPI(Resource):

    @auth_token_required
    @roles_required('staff')
    def put(self, trek_id):

        user = utils.get_current_user()

        trek = Trek.query.get(trek_id)

        if not trek:
            return {
                "message": "Trek not found"
            }, 404

        # Security check
        if trek.assigned_staff_id != user.id:

            return {
                "message": "Unauthorized"
            }, 403

        data = request.get_json()

        trek.status = data.get(
            "status",
            trek.status
        )

        trek.available_slots = data.get(
            "available_slots",
            trek.available_slots
        )

        db.session.commit()

        return {
            "message": "Trek updated successfully"
        }, 200
        
        
        

class TrekParticipantsAPI(Resource):

    @auth_token_required
    @roles_required('staff')
    def get(self, trek_id):

        user = utils.get_current_user()

        trek = Trek.query.get(trek_id)

        if not trek:
            return {
                "message": "Trek not found"
            }, 404

        # Security check
        if trek.assigned_staff_id != user.id:

            return {
                "message": "Unauthorized"
            }, 403

        bookings = Booking.query.filter_by(
            trek_id=trek.id
        ).all()

        participants = []

        for booking in bookings:

            participants.append({
                "booking_id": booking.id,
                "user_name": booking.user.full_name,
                "email": booking.user.email,
                "booking_status": booking.status
            })

        return participants, 200























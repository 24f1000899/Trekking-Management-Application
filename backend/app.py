from flask import Flask
from flask_security import Security, hash_password
from flask_restful import Api


from controllers.database import db
from controllers.config import Config
from controllers.user_datastore import user_datastore


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    db.init_app(app)
    
    security = Security(app, user_datastore)
    
    api = Api(app, prefix='/api')
    
    with app.app_context():
        db.create_all()
        
        admin_role = user_datastore.find_or_create_role(name='admin', description='Administrator')
        user_role = user_datastore.find_or_create_role(name='user', description='Regular User')
        staff_role = user_datastore.find_or_create_role( name='staff', description='Trek Staff')
        
        
        
        if not user_datastore.find_user(email='admin@gmail.com'):
            user_datastore.create_user(
                full_name='Admin',
                email='admin@gmail.com',
                password=hash_password('admin123'),
                roles=[admin_role]
            )
            
        db.session.commit()
        
        
    
    return app, api
    
    
    
app, api = create_app()

# @app.route('/')
# def index():
#     return {
#         'message': 'Welcome to the Trekking Management Application API!'
#     }, 200
    
# @app.route('/something', methods=['POST'])
# def something():
#     pass

   
    
    
    
    
from controllers.authentication_apis import LoginAPI, LogoutAPI, RegisterAPI

api.add_resource(LoginAPI, '/login')
api.add_resource(LogoutAPI, '/logout')
api.add_resource(RegisterAPI, '/register')


from controllers.crud_apis import *

api.add_resource(TrekAPI, "/treks")

api.add_resource(
    SingleTrekAPI,
    "/treks/<int:trek_id>"
)

api.add_resource(
    BookingAPI,
    "/bookings"
)


api.add_resource(
    MyBookingsAPI,
    "/my-bookings"
)


api.add_resource(
    CancelBookingAPI,
    "/bookings/<int:booking_id>"
)




api.add_resource(
    StaffAPI,
    "/staff"
)


api.add_resource(
    AssignStaffAPI,
    "/treks/<int:trek_id>/assign-staff"
)


api.add_resource(
    StaffTreksAPI,
    "/staff/treks"
)


api.add_resource(
    StaffUpdateTrekAPI,
    "/staff/treks/<int:trek_id>"
)


api.add_resource(
    TrekParticipantsAPI,
    "/treks/<int:trek_id>/participants"
)












if __name__ == '__main__':
    app.run(debug=True)
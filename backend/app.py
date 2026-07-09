from flask import Flask, app
from flask_security import Security, hash_password
from flask_restful import Api



from controllers.config import Config
from controllers.user_datastore import user_datastore



from flask_cors import CORS




from extensions import db, cache, mail




def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    
    CORS(
        app,
        origins=["http://localhost:5173"]
    )


    
    db.init_app(app)
    
    cache.init_app(app)
    
    mail.init_app(app)
    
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




api.add_resource(
    AdminStatsAPI,
    "/admin/stats"
)



api.add_resource(
    ManageUsersAPI,
    "/admin/users"
)

api.add_resource(
    SingleUserAPI,
    "/admin/users/<int:user_id>"
)


api.add_resource(
    AdminBookingsAPI,
    "/admin/bookings"
)


api.add_resource(
    StaffListAPI,
    "/staff-list"
)


from controllers.crud_apis import (
    ManageStaffAPI,
    DeleteStaffAPI
)



api.add_resource(
    ManageStaffAPI,
    '/manage-staff',
    '/manage-staff/<int:staff_id>'
)






api.add_resource(
    StaffDashboardAPI,
    "/staff/dashboard"
)



## ------------------------- USER APIS ------------------------- ##



api.add_resource(
    UserDashboardAPI,
    "/user/dashboard"
)

api.add_resource(
    AvailableTreksAPI,
    "/user/treks"
)

api.add_resource(
    UserProfileAPI,
    "/user/profile"
)


### ------------------------------------------------------------------


api.add_resource(

    TrekHistoryAPI,

    "/admin/trek-history"
)


api.add_resource(

    AdminUserHistoryAPI,

    "/admin/users/<int:user_id>/history"

)



api.add_resource(

    ExportHistoryAPI,

    "/user/export-history"

)

api.add_resource(

    ExportStatusAPI,

    "/user/export-status/<string:task_id>"

)

api.add_resource(

    DownloadCSVAPI,

    "/user/download/<string:filename>"

)















if __name__ == '__main__':
    app.run(debug=True)
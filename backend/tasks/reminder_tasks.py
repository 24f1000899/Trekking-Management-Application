from datetime import date

from flask_mail import Message


from celery_app import celery

from controllers.mail import mail



from controllers.models import Booking


        
@celery.task(name="tasks.daily_trek_reminder")
def daily_trek_reminder():

    from flask_app import flask_app

    # flask_app, _ = create_app()

    with flask_app.app_context():

        today = date.today()

        reminders_sent = 0

        bookings = Booking.query.filter_by(
            status="BOOKED"
        ).all()

        for booking in bookings:

            trek = booking.trek

            # Skip cancelled/closed/completed treks
            if trek.status != "OPEN":
                continue

            # Days remaining until trek
            days_left = (trek.start_date - today).days

            # Send reminders only during the last 7 days
            if days_left < 0 or days_left > 7:
                continue

            # Reminder heading
            if days_left == 0:
                heading = "🏔️ Your Trek Starts Today!"
            elif days_left == 1:
                heading = "⏰ Your Trek Starts Tomorrow!"
            else:
                heading = f"📅 Your Trek Starts in {days_left} Days"

            html = f"""
            <html>

            <body style="font-family:Arial;padding:20px;">

                <h2>{heading}</h2>

                <p>Hello <b>{booking.user.full_name}</b>,</p>

                <p>
                    This is a reminder regarding your upcoming trek.
                </p>

                <hr>

                <h3>{trek.trek_name}</h3>

                <table cellpadding="8">

                    <tr>
                        <td><b>Location</b></td>
                        <td>{trek.location}</td>
                    </tr>

                    <tr>
                        <td><b>Difficulty</b></td>
                        <td>{trek.difficulty}</td>
                    </tr>

                    <tr>
                        <td><b>Duration</b></td>
                        <td>{trek.duration_days} Days</td>
                    </tr>

                    <tr>
                        <td><b>Start Date</b></td>
                        <td>{trek.start_date}</td>
                    </tr>

                    <tr>
                        <td><b>End Date</b></td>
                        <td>{trek.end_date}</td>
                    </tr>

                    <tr>
                        <td><b>Participants</b></td>
                        <td>{booking.participants_count}</td>
                    </tr>

                    <tr>
                        <td><b>Booking Status</b></td>
                        <td>{booking.status}</td>
                    </tr>

                </table>

                <br>

                <h3>Things to Remember</h3>

                <ul>

                    <li>Carry a Government ID Proof.</li>

                    <li>Reach the reporting point at least 30 minutes early.</li>

                    <li>Carry trekking shoes and comfortable clothing.</li>

                    <li>Bring a water bottle and energy snacks.</li>

                    <li>Carry rain protection if required.</li>

                    <li>Follow the instructions provided by the trek leader.</li>

                </ul>

                <br>

                <p>
                    We wish you a safe and enjoyable trekking experience!
                </p>

                <br>

                <p>
                    Regards,<br>
                    <b>Trekking Management Team</b>
                </p>

            </body>

            </html>
            """

            msg = Message(

                subject=f"Trek Reminder | {trek.trek_name}",

                recipients=[booking.user.email]

            )

            msg.html = html

            mail.send(msg)

            reminders_sent += 1

        return {

            "status": "SUCCESS",

            "emails_sent": reminders_sent,

            "date": str(today)

        }
from app import app
from controllers.mail import mail
from flask_mail import Message

with app.app_context():

    msg = Message(
        subject="Flask Mail Test",
        recipients=["reashavtravel@gmail.com"]
    )

    msg.body = """
Hello Reashav,

Congratulations!

Your Trekking Management Application can now send emails successfully.

This is a test email from Flask-Mail.
"""

    mail.send(msg)

    print("Email sent successfully.")
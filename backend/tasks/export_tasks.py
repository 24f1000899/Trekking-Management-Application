import csv
import os

from celery_app import celery

EXPORT_FOLDER = "exports"

os.makedirs(EXPORT_FOLDER, exist_ok=True)


@celery.task(name="tasks.export_booking_history")
def export_booking_history(user_id, export_data):

    filename = f"user_{user_id}_history.csv"

    filepath = os.path.join(
        EXPORT_FOLDER,
        filename
    )

    with open(
        filepath,
        "w",
        newline="",
        encoding="utf-8"
    ) as csvfile:

        writer = csv.writer(csvfile)

        writer.writerow([

            "Booking ID",

            "User ID",

            "User Name",

            "Trek",

            "Location",

            "Difficulty",

            "Booking Status",

            "Payment Status",

            "Participants",

            "Booking Date",

            "Start Date",

            "End Date"

        ])

        for row in export_data:

            writer.writerow([

                row["booking_id"],

                row["user_id"],

                row["user_name"],

                row["trek_name"],

                row["location"],

                row["difficulty"],

                row["booking_status"],

                row["payment_status"],

                row["participants"],

                row["booking_date"],

                row["start_date"],

                row["end_date"]

            ])

    return {

        "status": "SUCCESS",

        "filename": filename

    }
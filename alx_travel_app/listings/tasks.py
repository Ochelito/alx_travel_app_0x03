from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings

@shared_task
def send_booking_confirmation_email(user_email, booking_id, listing_title, start_date, end_date):
    """
    Celery background task for sending booking confirmation email.
    """
    subject = "Booking Confirmation"
    message = (
        f"Hello,\n\n"
        f"Your booking for '{listing_title}' has been confirmed!\n"
        f"Booking ID: {booking_id}\n"
        f"Check-in: {start_date}\n"
        f"Check-out: {end_date}\n\n"
        f"Thank you for booking with AvenMile!"
    )

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [user_email],
        fail_silently=False,
    )

    return f"Booking confirmation email sent to {user_email}"

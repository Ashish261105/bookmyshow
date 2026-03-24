from django.core.mail import send_mail
from django.conf import settings


def send_ticket_email(user, booking, ticket):

    subject = "🎬 Your Movie Ticket is Confirmed!"

    # Plain text fallback (important for email clients)
    message = f"""
Hello {user.username},

Your movie ticket has been successfully booked!

Movie: {booking.movie.name}
Theater: {booking.theater.name}
Show Time: {booking.theater.time}
Seat: {booking.seat.seat_number}

Ticket ID: {ticket.ticket_id}

Enjoy your movie!
"""

    # HTML Email Template
    html_message = f"""
    <html>
    <body style="font-family: Arial, sans-serif; background-color:#f4f6f8; padding:20px;">
        
        <div style="max-width:600px;margin:auto;background:white;
                    border-radius:10px;overflow:hidden;
                    box-shadow:0 4px 12px rgba(0,0,0,0.1);">

            <!-- Header -->
            <div style="background:#111827;color:white;
                        text-align:center;padding:20px;">
                <h1 style="margin:0;">🎟 Movie Ticket Confirmation</h1>
                <p style="margin:5px 0;">Your booking is successful!</p>
            </div>

            <!-- Body -->
            <div style="padding:25px; color:#333;">
                <h2>Hello {user.username}, 👋</h2>

                <p>
                    Thank you for booking with us! Your movie ticket has been
                    successfully confirmed. Below are your booking details:
                </p>

                <div style="background:#f9fafb;
                            border-radius:8px;
                            padding:15px;
                            margin:20px 0;">
                    
                    <h3 style="margin-top:0;">🎬 Booking Details</h3>

                    <p><strong>Movie:</strong> {booking.movie.name}</p>
                    <p><strong>Theater:</strong> {booking.theater.name}</p>
                    <p><strong>Show Time:</strong> {booking.theater.time}</p>
                    <p><strong>Seat Number:</strong> {booking.seat.seat_number}</p>
                    <p><strong>Ticket ID:</strong> {ticket.ticket_id}</p>
                </div>

                <p>
                    Please arrive at least <strong>15 minutes before</strong>
                    the showtime and keep this email ready for verification.
                </p>

                <div style="text-align:center;margin:25px 0;">
                    <span style="
                        background:#2563eb;
                        color:white;
                        padding:12px 20px;
                        border-radius:6px;
                        text-decoration:none;
                        font-weight:bold;">
                        🍿 Enjoy Your Movie!
                    </span>
                </div>

                <p style="font-size:14px;color:#666;">
                    Need help? Contact our support team anytime.
                </p>
            </div>

            <!-- Footer -->
            <div style="background:#f3f4f6;
                        text-align:center;
                        padding:15px;
                        font-size:12px;
                        color:#555;">
                <p style="margin:0;">
                    © 2026 MovieBooking App | All Rights Reserved
                </p>
                <p style="margin:5px 0;">
                    This is an automated email. Please do not reply.
                </p>
            </div>

        </div>
    </body>
    </html>
    """

    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [user.email],
        html_message=html_message,
        fail_silently=False,
    )
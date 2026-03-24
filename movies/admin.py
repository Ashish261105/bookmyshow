from django.contrib import admin
from .models import Movie, Theater, Seat, Booking, Genre, Language, Ticket


admin.site.register(Genre)
admin.site.register(Language)
admin.site.register(Movie)
admin.site.register(Theater)
admin.site.register(Seat)
admin.site.register(Booking)
admin.site.register(Ticket)
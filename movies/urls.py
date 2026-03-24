from django.urls import path
from . import views

urlpatterns = [
    path('', views.movie_list, name='movie_list'),
    path('<int:movie_id>/detail/', views.movie_detail, name='movie_detail'),
    path('<int:movie_id>/theaters/', views.theater_list, name='theater_list'),
    path('theater/<int:theater_id>/seats/book/', views.book_seats, name='book_seats'),
    path('ticket/<int:booking_id>/', views.ticket_view, name='ticket'),
    path('payment/<int:theater_id>/', views.confirm_booking, name='payment_page'),
]
from django.urls import path

from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('register/', views.register_view, name='register'),

    path('book/', views.book_table, name='book'),

    path('my-bookings/', views.my_bookings, name='my_bookings'),

    path('feedback/', views.feedback_view, name='feedback'),

    path('dashboard/', views.admin_dashboard, name='dashboard'),

]
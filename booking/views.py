from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from .models import *
from .forms import *


def home(request):

    tables = Table.objects.all()

    return render(request, 'booking/home.html', {
        'tables': tables
    })


def register_view(request):

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            return redirect('/')

    else:
        form = RegisterForm()

    return render(request, 'booking/register.html', {
        'form': form
    })


@login_required
def book_table(request):

    if request.method == 'POST':

        form = ReservationForm(request.POST)

        if form.is_valid():

            reservation = form.save(commit=False)

            reservation.customer = request.user

            existing = Reservation.objects.filter(
                table=reservation.table,
                booking_date=reservation.booking_date,
                booking_time=reservation.booking_time
            )

            if existing.exists():

                return render(request,
                              'booking/book_table.html',
                              {
                                  'form': form,
                                  'error': 'Table already booked.'
                              })

            reservation.save()

            return redirect('/my-bookings/')

    else:
        form = ReservationForm()

    return render(request,
                  'booking/book_table.html',
                  {
                      'form': form
                  })


@login_required
def my_bookings(request):

    bookings = Reservation.objects.filter(customer=request.user)

    return render(request,
                  'booking/my_bookings.html',
                  {
                      'bookings': bookings
                  })


@login_required
def feedback_view(request):

    if request.method == 'POST':

        form = FeedbackForm(request.POST)

        if form.is_valid():

            feedback = form.save(commit=False)

            feedback.customer = request.user

            feedback.save()

            return redirect('/')

    else:
        form = FeedbackForm()

    return render(request,
                  'booking/feedback.html',
                  {
                      'form': form
                  })


@login_required
def admin_dashboard(request):

    reservations = Reservation.objects.all()

    feedbacks = Feedback.objects.all()

    return render(request,
                  'booking/admin_dashboard.html',
                  {
                      'reservations': reservations,
                      'feedbacks': feedbacks
                  })
from django.db import models
from django.contrib.auth.models import User


class Table(models.Model):
    table_number = models.IntegerField(unique=True)
    seating_capacity = models.IntegerField()

    def __str__(self):
        return f"Table {self.table_number}"


class Reservation(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    table = models.ForeignKey(Table, on_delete=models.CASCADE)

    booking_date = models.DateField()
    booking_time = models.TimeField()

    guests = models.IntegerField()

    STATUS = (
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Cancelled', 'Cancelled')
    )

    status = models.CharField(max_length=20, choices=STATUS, default='Pending')

    def __str__(self):
        return f"{self.customer.username} - {self.table}"


class MenuItem(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class FoodOrder(models.Model):
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE)
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
    quantity = models.IntegerField()

    def total_price(self):
        return self.menu_item.price * self.quantity


class Feedback(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE)

    rating = models.IntegerField()

    review = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.customer.username
from django.contrib import admin

from .models import *


admin.site.register(Table)
admin.site.register(Reservation)
admin.site.register(MenuItem)
admin.site.register(FoodOrder)
admin.site.register(Feedback)
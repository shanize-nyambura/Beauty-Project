from django.contrib import admin
from .models import Service, Booking, Appointment, CommunityRequest

admin.site.register(Service)
admin.site.register(Booking)
admin.site.register(Appointment)
admin.site.register(CommunityRequest)
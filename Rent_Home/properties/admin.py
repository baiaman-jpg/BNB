from django.contrib import admin
from .models import User, Amenity, Property, PropertyImage, Booking, Review

admin.site.register(User)
admin.site.register(Amenity)
admin.site.register(Property)
admin.site.register(PropertyImage)
admin.site.register(Booking)
admin.site.register(Review)

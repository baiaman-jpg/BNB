from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PropertyViewSet, BookingViewSet, ReviewViewSet, AmenityViewSet

router = DefaultRouter()
router.register('properties', PropertyViewSet, basename='property')
router.register('bookings', BookingViewSet, basename='booking')
router.register('reviews', ReviewViewSet, basename='review')
router.register('amenities', AmenityViewSet, basename='amenity')


urlpatterns = [
    path('', include(router.urls)),
]

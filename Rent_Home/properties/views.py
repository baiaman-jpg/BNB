from .models import Amenity,  Booking, Review
from .serializers import AmenitySerializer, BookingSerializer, ReviewSerializer
from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Property
from .serializers import PropertySerializer
from .permission import IsOwnerOrAdmin, IsHost
from rest_framework.permissions import IsAuthenticated
from .permission import IsGuest

class AmenityViewSet(viewsets.ModelViewSet):
    queryset = Amenity.objects.all()
    serializer_class = AmenitySerializer


class PropertyViewSet(viewsets.ModelViewSet):
    queryset = Property.objects.filter(is_active=True)
    serializer_class = PropertySerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['city', 'property_type', 'max_guests', 'price_per_night', 'amenities']
    search_fields = ['title', 'description']
    ordering_fields = ['price_per_night', 'created_at']


    def get_permissions(self):
        if self.action in ['update', 'partial_update', 'destroy']:
            permission_classes = [IsOwnerOrAdmin]
        elif self.action in ['create']:
            permission_classes = [IsHost]
        else:
            permission_classes = []
        return [permission() for permission in permission_classes]




class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer

    def get_permissions(self):
        if self.action == 'create':
            permission_classes = [IsGuest, IsAuthenticated]  # только гости
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]



class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

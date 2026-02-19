from rest_framework import serializers
from .models import User, Amenity, Property, PropertyImage, Booking, Review


from rest_framework import serializers
from .models import Property, Amenity, PropertyImage, Review


class AmenitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Amenity
        fields = ["id", "name", "icon"]


class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = ["id", "image"]


class PropertySerializer(serializers.ModelSerializer):
    amenities = AmenitySerializer(many=True, read_only=True)
    images = PropertyImageSerializer(many=True, read_only=True)
    reviews_count = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = [
            "id",
            "title",
            "description",
            "price_per_night",
            "city",
            "address",
            "property_type",
            "max_guests",
            "bedrooms",
            "bathrooms",
            "amenities",
            "images",
            "reviews_count",
            "is_active",
            "created_at",
        ]

    def get_reviews_count(self, obj):
        return obj.reviews.count()

class BookingSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    property = PropertySerializer(read_only=True)

    class Meta:
        model = Booking
        fields = "__all__"


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = "__all__"

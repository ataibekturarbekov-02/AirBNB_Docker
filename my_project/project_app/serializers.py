from rest_framework import serializers
from .models import (User, Property, PropertyImage,
                     Booking, Review, Amenity)
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'first_name', 'last_name',
                  'phone_number']
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'role']


class PropertyListSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    rules = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = [
            'id', 'title', 'description', 'city', 'price_per_night',
            'property_type', 'rules', 'max_guests', 'owner'

        ]

    def get_rules(self, obj):

        if obj.rules:
            return obj.get_rules_display()
        return 'no_smoking', 'no_parties', 'pets_allowed',




class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = ['image',]



class BookingSerializer(serializers.ModelSerializer):
    guest = UserSerializer(read_only=True)

    class Meta:
        model = Booking
        fields = [
            'id', 'property', 'guest', 'check_in', 'check_out', 'status',  'created_at'

        ]




class ReviewSerializer(serializers.ModelSerializer):
    guest = UserSerializer(read_only=True)

    class Meta:
        model = Review
        fields = [
            'id', 'property', 'rating', 'comment', 'guest', 'created_at'

        ]



class AmenitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Amenity
        fields = '__all__'


class PropertyDetailSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)
    images = PropertyImageSerializer(many=True, read_only=True)
    amenities = AmenitySerializer(many=True, read_only=True)
    rules = serializers.SerializerMethodField()

    class Meta:
        model = Property
        fields = [
            'id', 'title', 'description', 'price_per_night', 'city',
            'property_type', 'rules', 'max_guests', 'bedrooms',
            'bathrooms', 'amenities', 'images', 'owner',

        ]


    def get_rules(self, obj):
        if obj.rules:
            return obj.get_rules_display()
        return 'no_smoking', 'pets_allowed', 'no_parties',

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField

class User(AbstractUser):
    ROLE_CHOICES = (
        ('guest', 'Guest'), 
        ('host', 'Host'),
        ('admin', 'Admin'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='guest')
    phone_number = PhoneNumberField(null= True, blank=True)
    avatar = models.ImageField(upload_to='avatars/', null=True, blank=True)

    def __str__(self):
        return f'{self.username} ({self.role})'


class Property(models.Model):
    PROPERTY_TYPE_CHOICES = (
        ('apartment', 'Apartment'),
        ('house', 'House'),
        ('studio', 'Studio'),
        ('hostel', 'Hostel'),
    )

    RULES_CHOICES = (
        ('no_smoking', 'No smoking'),
        ('pets_allowed', 'Pets_Allowed'),
        ('no_parties', 'No Parties'),

    )
    title = models.CharField(max_length=100)
    amenities = models.ManyToManyField('Amenity', related_name='properties', blank=True)
    description = models.TextField()
    price_per_night = models.DecimalField(decimal_places=2, max_digits=10)
    city = models.CharField(max_length=100)
    address = models.CharField(max_length=225)
    property_type = models.CharField(max_length=20, choices=PROPERTY_TYPE_CHOICES)
    rules = models.CharField(max_length=50, choices=RULES_CHOICES, blank=True)
    max_guests = models.PositiveIntegerField()
    bedrooms = models.PositiveIntegerField()
    bathrooms = models.PositiveIntegerField()
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='properties')
    is_active = models.BooleanField(default=True)


    def __str__(self):
        return f'{self.title} {self.city}'


class PropertyImage(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='property_images/')

    def __str__(self):
        return f'Image {self.property.title}'


class Booking(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled'),
    )

    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='bookings')
    guest = models.ForeignKey(User, on_delete=models.CASCADE, related_name='bookings')
    check_in = models.DateField()
    check_out = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.property.title} {self.guest.username}'


class Review(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='reviews')
    guest = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews')
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Review {self.rating}/5 by {self.guest.username} for {self.property.title}'


class Amenity(models.Model):
    name = models.CharField(max_length=100)
    icon = models.ImageField(upload_to='amenities/', null=True, blank=True)

    def __str__(self):
        return self.name






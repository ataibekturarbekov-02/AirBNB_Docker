import os
import django
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'my_project.settings')
django.setup()

from project_app.models import User, Property, Amenity, Booking, Review

def create_sample_data():
    # --- Users ---
    u1, _ = User.objects.get_or_create(username='guest1', defaults={'role':'guest'})
    u1.set_password('guest123'); u1.save()
    u2, _ = User.objects.get_or_create(username='host1', defaults={'role':'host'})
    u2.set_password('host123'); u2.save()

    # --- Amenities ---
    wifi, _ = Amenity.objects.get_or_create(name_en='WiFi', name_ru='Вай-Фай')
    parking, _ = Amenity.objects.get_or_create(name_en='Parking', name_ru='Парковка')
    pool, _ = Amenity.objects.get_or_create(name_en='Pool', name_ru='Бассейн')

    # --- Properties ---
    prop1, _ = Property.objects.get_or_create(
        title_en='Sunny Apartment',
        defaults={
            'title_ru':'Солнечная квартира',
            'description_en':'Nice place in Bishkek',
            'description_ru':'Прекрасное место в Бишкеке',
            'price_per_night':50,'city':'Bishkek','address':'Street 1',
            'property_type':'apartment','max_guests':4,'bedrooms':2,'bathrooms':1,'owner':u2
        }
    )
    prop1.amenities.add(wifi, parking, pool)

    prop2, _ = Property.objects.get_or_create(
        title_en='Cozy House',
        defaults={
            'title_ru':'Уютный дом',
            'description_en':'Perfect for a family',
            'description_ru':'Идеально для семьи',
            'price_per_night':80,'city':'Bishkek','address':'Street 2',
            'property_type':'house','max_guests':6,'bedrooms':3,'bathrooms':2,'owner':u2
        }
    )
    prop2.amenities.add(parking, pool)

    # --- Bookings ---
    Booking.objects.get_or_create(property=prop1, guest=u1, defaults={
        'check_in': timezone.now().date(),
        'check_out': timezone.now().date() + timezone.timedelta(days=3),
        'status':'pending'
    })
    Booking.objects.get_or_create(property=prop2, guest=u1, defaults={
        'check_in': timezone.now().date() + timezone.timedelta(days=5),
        'check_out': timezone.now().date() + timezone.timedelta(days=8),
        'status':'pending'
    })

    # --- Reviews ---
    Review.objects.get_or_create(property=prop1, guest=u1, defaults={
        'rating': 5, 'comment_en': 'Great stay!', 'comment_ru': 'Отличное проживание!'
    })
    Review.objects.get_or_create(property=prop2, guest=u1, defaults={
        'rating': 4, 'comment_en': 'Very cozy and clean', 'comment_ru': 'Очень уютно и чисто'
    })

    print("✅ All sample objects created successfully!")

if __name__ == "__main__":
    create_sample_data()

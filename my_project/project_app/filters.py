from .models import Property
from django_filters import FilterSet

class PropertyFilter(FilterSet):
    class Meta:
        model = Property
        fields = {
            'price_per_night': ['gte', 'lte'],
            'max_guests': ['gte'],
            'bedrooms': ['gte'],
            'bathrooms': ['gte'],
            'city': ['icontains'],
            'address': ['icontains'],
            'title': ['icontains'],
            'property_type': ['exact'],
            'rules': ['exact'],
            'owner': ['exact'],
            'amenities': ['exact'],
        }


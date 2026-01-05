from rest_framework.routers import SimpleRouter
from .views import (UserViewSet, PropertyListAPIView, PropertyDetailAPIView, PropertyImageViewSet, BookingViewSet,
                    ReviewViewSet, AmenityViewSet, RegisterView, LoginView, LogoutView)

from django.urls import path, include

router = SimpleRouter()
router.register(r'users', UserViewSet)
router.register(r'property_images', PropertyImageViewSet)
router.register(r'bookings', BookingViewSet, basename='booking')
router.register(r'reviews', ReviewViewSet)
router.register(r'amenities', AmenityViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('property/', PropertyListAPIView.as_view(), name='property_list'),
    path('property/<int:pk>/', PropertyDetailAPIView.as_view(), name='property_detail'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]
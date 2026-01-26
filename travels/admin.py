from django.contrib import admin
from .models import Country, City, Tour, Review, UserProfile

@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ['name', 'country']

@admin.register(Tour)
class TourAdmin(admin.ModelAdmin):
    list_display = ['title', 'city', 'price', 'start_date']

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['user', 'tour', 'rating', 'created_at']

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'bio']
# Register your models here.

from django.urls import path
from . import views

app_name = 'travels'

urlpatterns = [
    path('', views.home, name='home'),
    path('tours/', views.tour_list, name='tour_list'),
    path('tours/<int:pk>/', views.tour_detail, name='tour_detail'),
    path('countries/', views.country_list, name='country_list'),
    path('cities/', views.city_list, name='city_list'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('register/', views.register, name='register'),
    path('profile/', views.profile_settings, name='profile_settings'),
    path('search/', views.tour_search, name='tour_search'),
]
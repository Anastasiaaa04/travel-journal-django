from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Tour, Country, City, Review
from .forms import CustomUserCreationForm, ReviewForm, ProfileSettingsForm, TourSearchForm

def home(request):
    tours = Tour.objects.all()[:6]
    return render(request, 'travels/home.html', {'tours': tours})

def tour_list(request):
    tours = Tour.objects.select_related('city__country').all()
    return render(request, 'travels/tour_list.html', {'tours': tours})

def tour_detail(request, pk):
    tour = get_object_or_404(Tour, pk=pk)
    reviews = tour.review_set.all()
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.tour = tour
            review.save()
            messages.success(request, "Отзыв добавлен!")
            return redirect('travels:tour_detail', pk=pk)
    else:
        form = ReviewForm()
    return render(request, 'travels/tour_detail.html', {'tour': tour, 'reviews': reviews, 'form': form})

def country_list(request):
    countries = Country.objects.all()
    return render(request, 'travels/country_list.html', {'countries': countries})

def city_list(request):
    cities = City.objects.select_related('country').all()
    return render(request, 'travels/city_list.html', {'cities': cities})

def about(request):
    return render(request, 'travels/about.html')

def contact(request):
    return render(request, 'travels/contact.html')

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            if not form.cleaned_data.get('remember_me'):
                request.session.set_expiry(0)
            login(request, user)
            return redirect('travels:home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'travels/register.html', {'form': form})

@login_required
def profile_settings(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfileSettingsForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Профиль обновлён!")
            return redirect('travels:profile_settings')
    else:
        form = ProfileSettingsForm(instance=profile)
    return render(request, 'travels/profile_settings.html', {'form': form})

def tour_search(request):
    form = TourSearchForm(request.GET or None)
    tours = Tour.objects.all()
    if form.is_valid():
        if form.cleaned_data['country']:
            tours = tours.filter(city__country=form.cleaned_data['country'])
        if form.cleaned_data['min_price']:
            tours = tours.filter(price__gte=form.cleaned_data['min_price'])
        if form.cleaned_data['max_price']:
            tours = tours.filter(price__lte=form.cleaned_data['max_price'])
        if form.cleaned_data['has_photo']:
            tours = tours.exclude(city__image='')
    return render(request, 'travels/tour_search.html', {'form': form, 'tours': tours})
# Create your views here.

from django.shortcuts import render, get_object_or_404
from .models import Brand, Car


def home(request):
    brands = Brand.objects.all()
    cars = Car.objects.all()
    return render(request, 'cars_app/home.html', {'brands': brands, 'cars': cars})


def car_detail(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    return render(request, 'cars_app/car_detail.html', {'car': car})
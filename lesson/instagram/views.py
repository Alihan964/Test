from django.shortcuts import render
from django.http import HttpResponse
import datetime

def home(request):
    coins = random.randint(1, 1000)
    return HttpResponse(f"Здравствуйет ваш счет {coins} Codecoin!")

def book_html(request):
    context = {'books': ['Властелин колец', '1984', 'Питон для детей']}
    return render(request, 'instagram/books.html', context)

def now(request):
    return HttpResponse(f"Сейчас {datetime.datetime.now().strftime('%H:%M:%S')}")

def hello(request):
    name = request.GET.get('name', 'Гость')
    return HttpResponse(f"Привет, {name}!")

import random
def joke(request):
    jokes = ["Байт — это укус программиста.", "Python — не только змея!", "Тостер — хлебный сервер."]
    return HttpResponse(random.choice(jokes))

def home_html(request):
    context = {'books': ['Властелин колец', '1984', 'Питон для детей']}
    return render(request, 'instagram/index.html', context)


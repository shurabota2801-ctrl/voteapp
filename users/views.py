from django.shortcuts import render
from django.contrib.auth import login, logout
from .forms import UserRegisterForm, UserAuthenticationForm
def index(request):
    context = {'title': 'Главная страница'}
    return render(request, 'index.html', context)

def register(request):
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return
    else:
        form = UserRegisterForm()
    return

def login(request):
    if request.method == "POST":
        form = UserAuthenticationForm(request=request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
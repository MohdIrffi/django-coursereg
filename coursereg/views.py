from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

def index(request):
    #Log in functionality
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        #Check if the user is in the database
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            messages.error(request, 'Invalid username or password.')
            return redirect('index')
    else:
        return render(request, 'index.html', {})

def logout_user(request):
    logout(request)
    return redirect('index')

def register_user(request):
    return render(request, 'register.html', {})


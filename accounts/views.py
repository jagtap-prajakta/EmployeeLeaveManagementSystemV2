from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages


def user_login(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        print("Username:", username)
        print("Password:", password)

        user = authenticate(
            username=username,
            password=password
        )
        print("Authenticated User:", user)

        if user is not None:
            login(request, user)

            messages.success(request, "Login successful!")

            return redirect('dashboard')

        else:

            return render(request, 'accounts/login.html', {
                'error': 'Invalid Username or Password'
            })

    return render(request, 'accounts/login.html')


def user_logout(request):
    logout(request)

    messages.success(request, "Logged out successfully!")

    return redirect('login')
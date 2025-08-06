from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from .forms import Signupfrom

def signup(request):
    if request.method == "POST":
        form = Signupfrom(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")

    else:
        form = Signupfrom()

    return render(request, "signup.html", {"form":form})

def signin(request):
    eror = ""
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(username=username,password=password)
        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            eror = "Invalid Details"
    return render(request, "signin.html",{"eror":eror})


def signout(request):
    logout(request)
    return redirect("home")


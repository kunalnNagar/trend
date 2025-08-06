from django.shortcuts import render
from main.models import Category, Itmes
from cart.models import Cartitem


def home(request):
    cartno = ""
    if request.user.is_authenticated:
        cartno = Cartitem.objects.filter(cart__user = request.user).count()
        
    data3 = Itmes.objects.all().order_by("?")[:8]
    data1 = Itmes.objects.filter(itemcategory__name='BED')
    data2 = Itmes.objects.filter(itemcategory__name='CHAIR')
    return render(request, "index.html", {"data3":data3, "data1":data1, "data2":data2, "cartno":cartno})

def details(request, id):
    cartno = ""
    if request.user.is_authenticated:
        cartno = Cartitem.objects.filter(cart__user = request.user).count()
    detail = Itmes.objects.filter(id = id)
    other = Itmes.objects.all().order_by("?")[:4]
    return render(request, "details.html", {"detail":detail, "other":other,"cartno":cartno})
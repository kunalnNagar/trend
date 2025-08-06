from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User
from main.models import Itmes
from django.contrib.auth.decorators import login_required
from .models import Cart, Cartitem
from .form import OrderForm

@login_required
def cartdetail(request):
    cart_item = Cartitem.objects.filter(cart__user = request.user)
    cartno = Cartitem.objects.filter(cart__user = request.user).count()        

    total_quantity = 0
    for cart in cart_item:
        total_quantity += cart.quantity 

    total_price = 0
    for cart in cart_item:
        total_price += cart.quantity * cart.product.itemprice

    return render(request, "cart.html",{"cart_item":cart_item, "total_quantity":total_quantity,"total_price":total_price, "cartno":cartno})

@login_required
def add_to_cart(request, pro_id):
    product = get_object_or_404(Itmes, id=pro_id)
    cart, _ = Cart.objects.get_or_create(user = request.user)

    cart_item, created = Cartitem.objects.get_or_create(cart=cart, product=product)

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect(cartdetail)

@login_required
def remove_item(request, item_id):
    item = get_object_or_404(Cartitem, id=item_id, cart__user = request.user)
    item.delete()

    return redirect(cartdetail)

@login_required
def update_quantity(request, item_id, action):
    item = get_object_or_404(Cartitem, id=item_id, cart__user = request.user)

    if action == "increase":
        item.quantity += 1
    elif action == "decrease" and item.quantity>1:
        item.quantity -= 1
    item.save()

    return redirect(cartdetail)

@login_required
def order(request):
    error = ""
    o_form = OrderForm()
    cartno = Cartitem.objects.filter(cart__user = request.user).count()        
    cart_item = Cartitem.objects.filter(cart__user = request.user)
    total_quantity = 0
    for cart in cart_item:
        total_quantity += cart.quantity 

    
    total_price = 0
    for cart in cart_item:
        total_price += cart.quantity * cart.product.itemprice


    if request.method == "POST":
        o_form = OrderForm(request.POST)
        cart_item = Cartitem.objects.filter(cart__user = request.user)
        if o_form.is_valid():
            o_form.save()
            cart_item.delete()
            return redirect("/")
        else:
            error = "invalid Details"
    return render(request, "order.html", {"error":error, "o_form":o_form,"total_price":total_price, "cartno":cartno})

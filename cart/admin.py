from django.contrib import admin
from .models import Cart, Cartitem, Order

@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ["user","created"]

@admin.register(Cartitem)
class CartitemAdmin(admin.ModelAdmin):
    list_display = ["cart","product","quantity"]

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["name",]
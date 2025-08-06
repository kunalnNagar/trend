from django.urls import path
from . import views

urlpatterns = [
    path("cart/", views.cartdetail , name="cart"),
    path("order/", views.order , name="order"),
    path("add_to_cart/<int:pro_id>/", views.add_to_cart , name="add_to_cart"),
    path("remove_item/<int:item_id>/", views.remove_item , name="remove_item"),
    path("update_quantity/<int:item_id>/<str:action>/", views.update_quantity , name="update_quantity"),
]

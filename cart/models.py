from django.db import models
from django.contrib.auth.models import User
from main.models import Itmes

class Cart(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username
    
class Cartitem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    product = models.ForeignKey(Itmes, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)


class Order(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)
    address = models.TextField()
    pincode = models.CharField(max_length=10)
    payment_method = models.CharField(max_length=20, choices=(
        ('COD', 'Cash on Delivery'),
        ('ONLINE', 'Online Payment')
    ))
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name
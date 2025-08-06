from django import forms
from .models import Order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['name', 'phone', 'address', 'pincode', 'payment_method']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': "form-control",
                'placeholder':'Enter your Name...'
            }),
            'phone': forms.TextInput(attrs={
                'class': "form-control",
                'placeholder':'Enter your Phone No....'
            }),
            'pincode': forms.TextInput(attrs={
                'class': "form-control",
                'placeholder':'Enter your City PinCode...'
            }),
            'payment_method': forms.Select(attrs={
                'class': "form-control",
            }),
            'address': forms.TextInput(attrs={
                'class':'form-control',
                'placeholder':'Enter your Full Address...'
            })
        }


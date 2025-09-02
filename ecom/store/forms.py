from django import forms
from .models import Product

class ProductImageForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['image']
        widgets = {
            'image': forms.FileInput(attrs={'class': 'form-control'})
        }

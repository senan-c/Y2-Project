from django import forms
from .models import Product, Review

class CologneForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ["size", "price", "stock", "available"]

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ["review"]
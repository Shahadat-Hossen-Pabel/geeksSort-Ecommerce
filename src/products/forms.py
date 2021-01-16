from django import forms
from django.forms import ModelForm, inlineformset_factory
from .models import Product, ProductImage


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        exclude = ['vendor', 'slug']


class ProductImageForm(forms.ModelForm):
    class Meta:
        model = ProductImage
        exclude = ['product', 'image_sm']



def get_product_image_formset(ext): 
	return inlineformset_factory(Product, ProductImage, form=ProductImageForm, extra=ext)

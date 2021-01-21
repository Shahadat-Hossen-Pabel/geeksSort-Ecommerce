from django import forms
from django.forms import ModelForm, inlineformset_factory
from .models import (
	Product, 
	ProductImage, 
	Category, 
	SubCategory, 
	ProductCategory,
	ProductSize,
	ProductColor,
	)


class ProductSizeForm(forms.ModelForm):
    class Meta:
        model = ProductSize
        exclude = ()


class ProductColorForm(forms.ModelForm):
    class Meta:
        model = ProductColor
        exclude = ()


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



class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        exclude = ['slug']

class SubCategoryForm(forms.ModelForm):
    class Meta:
        model = SubCategory
        exclude = ['slug']

class ProductCategoryForm(forms.ModelForm):
    class Meta:
        model = ProductCategory
        exclude = ['slug']







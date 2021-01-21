from django import forms
from django.forms import ModelForm, inlineformset_factory, TextInput, RadioSelect
from .models import (
	ProductSlider, 
	FreeShippingSettings, 
	GlossaryShippingArea, 
	SiteLogoAndTitle,
	CouponCode
	)

class SliderForm(forms.ModelForm):
	class Meta:
		model = ProductSlider
		exclude = ()
		widgets = {
			'image': forms.FileInput()
		}

class CouponCodeForm(forms.ModelForm):
	class Meta:
		model = CouponCode
		exclude = ()


class FreeShippingSettingsForm(forms.ModelForm):
	class Meta:
		model = FreeShippingSettings
		exclude = ()

class GlossaryShippingAreaForm(forms.ModelForm):
	class Meta:
		model = GlossaryShippingArea
		exclude = ()


class SiteLogoAndTitleForm(forms.ModelForm):
	class Meta:
		model = SiteLogoAndTitle
		exclude = ()
		widgets = {
			'logo': forms.FileInput()
		}
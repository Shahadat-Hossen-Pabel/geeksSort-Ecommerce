from django.shortcuts import render
from dashboard.models import ProductSlider

def home(request):
	template_name = "home.html"
	sliders = ProductSlider.objects.filter(hide_slider=False)
	context = {
		"sliders":sliders,
	}
	return render(request,template_name,context)
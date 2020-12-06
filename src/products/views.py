from django.shortcuts import render

# Create your views here.


def product_details(request, slug):
	template_name = "products/product_details.html"
	context= {}
	return render(request, template_name,context)
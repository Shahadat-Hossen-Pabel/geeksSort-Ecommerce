from django.shortcuts import render

# Create your views here.


def cart(request):
	template_name = "orders/cart.html"
	context= {}
	return render(request, template_name,context)


def review_cart(request):
	template_name = "orders/review_cart.html"
	context= {}
	return render(request, template_name,context)
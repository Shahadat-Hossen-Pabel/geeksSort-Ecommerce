from django.shortcuts import render
from .models import Product, Category, SubCategory, ProductCategory
from orders.models import Cart
# Create your views here.


def product_details(request, slug):
	template_name = "products/product_details.html"
	product = Product.objects.get(slug=slug)
	try:
		get_cart_session_id = request.session['cart_id']
	except Exception as e:
		get_cart_session_id = None

	if get_cart_session_id:
		try:
			cart_obj = Cart.objects.get(id=get_cart_session_id)
			this_product_exists = cart_obj.cartproduct_set.filter(product=product).exists()
		except Exception as e:
			this_product_exists = False
	else:
		this_product_exists = False


	context= {
		"product":product,
		"this_product_exists":this_product_exists,
	}
	return render(request, template_name,context)

def category_details(request, slug):
	template_name = "products/product_category_view.html"
	products = []
	try:
		category = Category.objects.get(slug=slug)
	except Exception as e:
		category = None

	if category:
		products = Product.objects.filter(category__sub_category__category=category)

	context= {
		"products":products,
	}
	return render(request, template_name,context)

def sub_category_details(request, slug):
	template_name = "products/product_category_view.html"
	products = []
	try:
		category = SubCategory.objects.get(slug=slug)
	except Exception as e:
		category = None

	if category:
		products = Product.objects.filter(category__sub_category=category)

	context= {
		"products":products,
	}
	return render(request, template_name,context)

def product_category_details(request, slug):
	template_name = "products/product_category_view.html"
	try:
		products = Product.objects.filter(category__slug=slug)
	except Exception as e:
		products = []
	
	context= {
		"products":products,
	}
	return render(request, template_name,context)






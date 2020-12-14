from django.shortcuts import render
from .models import Product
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



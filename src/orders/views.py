from django.shortcuts import render, redirect
from django.template.loader import render_to_string
from django.http import JsonResponse
from .models import Cart, CartProduct, DeliveryAddress
from products.models import Product

from .forms import DeliveryAddressForm

# Create your views here.

def add_to_cart(request):
	data = dict()
	if request.method == "POST":
		product = Product.objects.get(id=int(request.POST.get("product")))
		quantity = request.POST.get("quantity")
		size = request.POST.get("size") or ""
		color = request.POST.get("color") or ""
		try:
			get_cart_session_id = request.session['cart_id']
			cart_obj = Cart.objects.get(id=int(get_cart_session_id))
			if request.user.is_authenticated and not cart_obj.user:
				cart_obj.user = request.user
				cart_obj.save()
		except Exception as e:
			if request.user.is_authenticated:
				cart_obj = Cart.objects.create(user=request.user)
			else:
				cart_obj = Cart.objects.create()

			request.session['cart_id'] = cart_obj.id

		CartProduct.objects.create(
			cart=cart_obj,
			product=product,
			product_price=product.price,
			quantity=int(quantity),
			color=color,
			size=size
		)

		data["cart_item"] = cart_obj.cartproduct_set.count()

	return JsonResponse(data)



def remove_form_cart(request):
	data = dict()
	if request.method == "POST":
		product = Product.objects.get(id=int(request.POST.get("product")))
		try:
			get_cart_session_id = request.session['cart_id']
			cart_obj = Cart.objects.get(id=int(get_cart_session_id))
			cart_obj.cartproduct_set.get(product=product).delete()
			data["cart_item"] = cart_obj.cartproduct_set.count()
			data["cart_found"] = True
		except Exception as e:
			data["cart_found"] = False
	return JsonResponse(data)



def cart(request):
	template_name = "orders/cart.html"
	try:
		get_cart_session_id = request.session['cart_id']
		cart_obj = Cart.objects.get(id=int(get_cart_session_id))
	except Exception as e:
		cart_obj = None

	context= {
		"cart_obj":cart_obj,
	}
	return render(request, template_name,context)

def update_cart_qty(request):
	data = dict()
	if request.method == "POST":
		state = request.POST.get("state")
		product = request.POST.get("product")
		if state == "add":
			try:
				get_cart_session_id = request.session['cart_id']
				cart_obj = Cart.objects.get(id=int(get_cart_session_id))
				cart_product = cart_obj.cartproduct_set.get(product__id=int(product))
				cart_product.quantity = cart_product.quantity + 1
				cart_product.save()
			except Exception as e:
				pass
		if state == "sub":
			try:
				get_cart_session_id = request.session['cart_id']
				cart_obj = Cart.objects.get(id=int(get_cart_session_id))
				cart_product = cart_obj.cartproduct_set.get(product__id=product)
				if cart_product.quantity > 1:
					cart_product.quantity = cart_product.quantity - 1
					cart_product.save()
			except Exception as e:
				pass

		try:
			data['cart_product_total'] = cart_product.get_price()
			data['cart_total'] = float(cart_obj.cart_total_anount())
			print(float(cart_obj.cart_total_anount()))
		except Exception as e:
			data['cart_product_total'] = "0"
			data['cart_total'] = "0"

		return JsonResponse(data)



def delivery_info(request):
	template_name = "orders/delivery_info.html"
	try:
		get_cart_session_id = request.session['cart_id']
		cart_obj = Cart.objects.get(id=int(get_cart_session_id))
	except Exception as e:
		cart_obj = None

	# DeliveryAddressForm
	try:
		delivery_info = DeliveryAddress.objects.get(user=request.user)
		form = DeliveryAddressForm(instance=delivery_info)
	except Exception as e:
		delivery_info = None
		form = DeliveryAddressForm()

	context= {
		"delivery_info":delivery_info,
		"form":form,
		"cart_obj":cart_obj,
	}
	return render(request, template_name,context)


def create_or_update_delivery_address_to_payment(request):
	if request.method == "POST":
		try:
			delivery_info = DeliveryAddress.objects.get(user=request.user)
			form = DeliveryAddressForm(request.POST, instance=delivery_info)
		except Exception as e:
			form = DeliveryAddressForm(request.POST)

		if form.is_valid():
			print("valid form")
			form = form.save()
			form.user = request.user
			form.save()
		else:
			print(form.errors)

	return redirect("/order/order-summery-and-payment-confirmation/")


def order_summery_and_payment(request):
	template_name = "orders/order_summery_and_payment.html"
	try:
		get_cart_session_id = request.session['cart_id']
		cart_obj = Cart.objects.get(id=int(get_cart_session_id))
	except Exception as e:
		cart_obj = None

	delivery_info = DeliveryAddress.objects.get(user=request.user)
	context= {
		"cart_obj":cart_obj,
		"delivery_info":delivery_info,
	}
	return render(request, template_name,context)



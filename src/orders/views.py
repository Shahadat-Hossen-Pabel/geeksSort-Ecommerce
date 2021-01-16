from django.shortcuts import render, redirect
from django.template.loader import render_to_string
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.urls import reverse
from django.conf import settings
from paypal.standard.forms import PayPalPaymentsForm
from .models import (
	Cart, 
	CartProduct, 
	DeliveryAddress, 
	Order, 
	VendorOrder,
	VendorOrderProduct,
	OrderDeliveryInfo,
	OrderDeliveryMethod
	)
from products.models import Product
import random
import string
from .forms import DeliveryAddressForm
from vendors.models import Vendor

from dashboard.models import FreeShippingSettings, GlossaryShippingSettings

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

def remove_form_cart_by_id(request,id):
	product = Product.objects.get(id=int(id))
	try:
		get_cart_session_id = request.session['cart_id']
		cart_obj = Cart.objects.get(id=int(get_cart_session_id))
		cart_obj.cartproduct_set.get(product=product).delete()
	except Exception as e:
		pass
	return redirect('/order/cart/')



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
		qty = request.POST.get("qty")
		product = request.POST.get("product")
		try:
			get_cart_session_id = request.session['cart_id']
			cart_obj = Cart.objects.get(id=int(get_cart_session_id))
			cart_product = cart_obj.cartproduct_set.get(product__id=int(product))
			cart_product.quantity = int(qty)
			cart_product.save()
		except Exception as e:
			pass

		try:
			data['cart_product_total'] = cart_product.get_price()
			data['cart_total'] = float(cart_obj.cart_subtotal_amount())
		except Exception as e:
			data['cart_product_total'] = "0"
			data['cart_total'] = "0"
			print("error")

		return JsonResponse(data)


@login_required
def delivery_info(request):
	template_name = "orders/delivery_info.html"
	try:
		get_cart_session_id = request.session['cart_id']
		cart_obj = Cart.objects.get(id=int(get_cart_session_id))
	except Exception as e:
		return redirect("/")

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


def get_random_string():
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(12))

ORDER_ADDRESS_FORMAT = '''
Personal Info:
First Name: {}
Last Name: {}
Email: {}
Phone: {}

Delivery Info:
Address: {}
City: {}
State: {}
Country: {}
Zip: {}

'''.strip()

@login_required
def create_shipping_details(request):
	try:
		get_cart_session_id = request.session['cart_id']
		cart_obj = Cart.objects.get(id=int(get_cart_session_id))
	except Exception as e:
		return redirect("/")

	if request.method == "POST":
		try:
			delivery_info = DeliveryAddress.objects.get(user=request.user)
			form = DeliveryAddressForm(request.POST, instance=delivery_info)
		except Exception as e:
			form = DeliveryAddressForm(request.POST)

		if form.is_valid():
			print("valid form")
			delivery_info = form.save()
			delivery_info.user = request.user
			delivery_info.save()
		else:
			print(form.errors)

	return redirect("/order/shipping-method/")

@login_required
def shipping_method(request):
	template_name = "orders/shipping_method.html"
	free_shipping = False
	try:
		get_cart_session_id = request.session['cart_id']
		cart_obj = Cart.objects.get(id=int(get_cart_session_id))
	except Exception as e:
		return redirect("/")

	free_shipping_settings = FreeShippingSettings.objects.last()

	if cart_obj.cart_subtotal_amount() >= free_shipping_settings.amount:
		free_shipping = True


	context= {
		"cart_obj":cart_obj,
		"free_shipping":free_shipping,
		"free_shipping_settings":free_shipping_settings,
	}
	return render(request, template_name,context)

@login_required
def add_shipping_method_and_create_order(request):
	try:
		get_cart_session_id = request.session['cart_id']
		cart_obj = Cart.objects.get(id=int(get_cart_session_id))
	except Exception as e:
		return redirect("/")

	if request.method == "POST":
		delivery_info = DeliveryAddress.objects.get(user=request.user)
		
		order = Order.objects.create(
			id_no = get_random_string(),
			user = request.user,
			is_paid = False,
			)

		OrderDeliveryMethod.objects.create(
			order = order,
			shipping_method = "Express shipping (Free Shipping)",
			delivery_time = "8 - 10 days",
			handling_fee = 0
		)

		OrderDeliveryInfo.objects.create(
			order = order,
			address=ORDER_ADDRESS_FORMAT.format(
				delivery_info.first_name,
				delivery_info.last_name,
				delivery_info.email,
				delivery_info.phone,
				delivery_info.address,
				delivery_info.city,
				delivery_info.state,
				delivery_info.country,
				delivery_info.zipcode
				)
			)

		for vendor in cart_obj.cartproduct_set.values('product__vendor').distinct():
			vendor = Vendor.objects.get(id=vendor['product__vendor'])
			vendor_order = VendorOrder.objects.create(
				main_order=order,
				vendor= vendor
				)

			for product in cart_obj.cartproduct_set.filter(product__vendor=vendor):
				VendorOrderProduct.objects.create(
					vendor_order = vendor_order,
					product = product.product,
					product_price = product.product_price,
					quantity = product.quantity,
					color = product.color,
					size = product.size,
					delivery_status = 'pending'
				)

		cart_obj.status = "ordered"
		cart_obj.save()
		# del request.session['cart_id']

		return redirect("/order/{}/payment-and-order-confirmation/".format(order.id))


@login_required
def order_summery_and_payment(request, id):
	template_name = "orders/order_summery_and_payment.html"
	try:
		order = Order.objects.get(id=id)
	except Exception as e:
		return redirect("/")

	delivery_info = OrderDeliveryInfo.objects.get(order=order)


	paypal_dict = {
		"business": settings.PAYPAL_PAYMENT_ACCOUNT,
		"amount": order.get_order_total(),
		"item_name": "id#{}".format(order.id_no),
		"invoice": "inv#{}".format(order.id),
		"notify_url": request.build_absolute_uri(reverse('paypal-ipn')),
		"return": request.build_absolute_uri(reverse('successful_payment', args=[order.id])),
		"cancel_return": request.build_absolute_uri(reverse('cancel_payment', args=[order.id])),
	}

	form = PayPalPaymentsForm(initial=paypal_dict)

	context= {
		"form":form,
		"order":order,
		"delivery_info":delivery_info,
	}

	return render(request, template_name,context)

@login_required
def successful_payment(request, id):
	template_name = "orders/payment_successful.html"
	order = Order.objects.get(id=id)
	order.is_paid = True
	order.save()
	context ={
		"order":order,
	}
	return render(request, template_name, context)

@login_required
def cancel_payment(request, id):
	template_name = "orders/payment_cancel.html"
	order = Order.objects.get(id=id)
	order.is_paid = False
	order.save()
	context ={
		"order":order,
	}
	return render(request, template_name, context)



# def create_order(request, cart_id):
# 	cart_obj = Cart.objects.get(id=cart_id)
# 	order = Order.objects.create(
# 		id_no = get_random_string(),
# 		user = request.user
# 		)

# 	OrderDeliveryInfo.objects.create(
# 		order = order,
# 		address=ORDER_ADDRESS_FORMAT.format(
# 			request.user.deliveryaddress.first_name,
# 			request.user.deliveryaddress.last_name,
# 			request.user.deliveryaddress.email,
# 			request.user.deliveryaddress.phone,
# 			request.user.deliveryaddress.address,
# 			request.user.deliveryaddress.city,
# 			request.user.deliveryaddress.state,
# 			request.user.deliveryaddress.country,
# 			request.user.deliveryaddress.zipcode
# 			)
# 		)

# 	for vendor in cart_obj.cartproduct_set.values('product__vendor').distinct():
# 		vendor = Vendor.objects.get(id=vendor['product__vendor'])
# 		vendor_order = VendorOrder.objects.create(
# 			main_order=order,
# 			vendor= vendor
# 			)

# 		for product in cart_obj.cartproduct_set.filter(product__vendor=vendor):
# 			VendorOrderProduct.objects.create(
# 				vendor_order = vendor_order,
# 				product = product.product,
# 				product_price = product.product_price,
# 				quantity = product.quantity,
# 				color = product.color,
# 				size = product.size,
# 				delivery_status = 'pending'
# 			)

# 	cart_obj.status = "ordered"
# 	cart_obj.save()
# 	del request.session['cart_id']

# 	return redirect("/myaccount/{}/order-details/".format(order.id))



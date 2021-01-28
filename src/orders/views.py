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

from dashboard.models import FreeShippingSettings, GlossaryShippingArea

from .usps_api_request import get_shipping_slots

# Create your views here.

def add_to_cart(request):
	data = dict()
	if request.method == "POST":
		product = Product.objects.get(id=int(request.POST.get("product")))
		redirect_url = "/product/{}/".format(product.slug)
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
			product_price=product.get_price(),
			quantity=int(quantity),
			color=color,
			size=size
		)

		data["cart_item"] = cart_obj.cartproduct_set.count()

	return redirect(redirect_url)


def remove_form_cart(request,id):
	product = Product.objects.get(id=int(id))
	redirect_url = "/product/{}/".format(product.slug)
	try:
		get_cart_session_id = request.session['cart_id']
		cart_obj = Cart.objects.get(id=int(get_cart_session_id))
		cart_obj.cartproduct_set.get(product=product).delete()
		redirect_url = "/product/{}/".format(product.slug)
	except Exception as e:
		data["cart_found"] = False

	return redirect(redirect_url)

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


def apply_promo_code(request):
	from dashboard.models import CouponCode
	if request.method == "POST":
		code = request.POST.get("promo")
		try:
			get_code_obj = CouponCode.objects.get(coupon_code=code, deactivate=False)
		except Exception as e:
			get_code_obj = None

		if get_code_obj:
			try:
				get_cart_session_id = request.session['cart_id']
				cart_obj = Cart.objects.get(id=int(get_cart_session_id))
				cart_obj.promo_code = get_code_obj.coupon_code
				cart_obj.save()
			except Exception as e:
				return redirect("/")

	return redirect(request.META.get('HTTP_REFERER'))

def remove_promo_code(request):
	try:
		get_cart_session_id = request.session['cart_id']
		cart_obj = Cart.objects.get(id=int(get_cart_session_id))
		cart_obj.promo_code = None
		cart_obj.save()
	except Exception as e:
		return redirect("/")

	return redirect(request.META.get('HTTP_REFERER'))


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

def express_shipping_cost(amount):
	if amount <= 9:
		return 2.00
	if amount >= 10 and amount <=20:
		return 3.00
	elif amount >= 21 and amount <=30:
		return 4.00
	elif amount >= 31 and amount <=40:
		return 5.00
	elif amount >= 41 and amount <=50:
		return 6.00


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
	express_shipping = False
	express_shipping_amount = 0.0
	free_shipping_in_zip = False
	usps_shipping = False
	try:
		get_cart_session_id = request.session['cart_id']
		cart_obj = Cart.objects.get(id=int(get_cart_session_id))
	except Exception as e:
		return redirect("/")

	ship_to = DeliveryAddress.objects.get(user=request.user)
	user_zipcode = ship_to.zipcode.strip()
	zipcodes = []

	if cart_obj.is_express_shipping_product_in_cart():
		express_shipping = True
		express_shipping_amount = express_shipping_cost(int(cart_obj.cart_subtotal_amount()))

	free_shipping_settings = FreeShippingSettings.objects.last()

	if free_shipping_settings.apply_for_all:
		free_shipping_in_zip = False
	else:
		if free_shipping_settings.zipcodes:
			free_shipping_in_zip = True
			zipcode = free_shipping_settings.zipcodes.split(",")
			for code in zipcode:
				zipcodes.append(code.strip())

	if free_shipping_in_zip:
		if cart_obj.cart_subtotal_amount() >= free_shipping_settings.amount and user_zipcode in zipcodes:
			free_shipping = True
	else:
		if cart_obj.cart_subtotal_amount() >= free_shipping_settings.amount:
			free_shipping = True

	if not free_shipping and not express_shipping:
		try:
			shipping_data = get_shipping_slots(ship_to)
			if shipping_data['meta']['code'] == 200:
				usps_shipping = shipping_data['data']['rates']
			else:
				express_shipping = True
		except Exception as e:
			express_shipping = True
			usps_shipping = False

	elif free_shipping and express_shipping:
		express_shipping = False

	print(free_shipping)
	print(usps_shipping)
	print(express_shipping)

	context= {
		"cart_obj":cart_obj,
		"free_shipping":free_shipping,
		"free_shipping_settings":free_shipping_settings,
		"usps_shipping":usps_shipping,
		"express_shipping":express_shipping,
		"express_shipping_amount":express_shipping_amount,
	}
	return render(request, template_name,context)

@login_required
def add_shipping_method(request):
	try:
		get_cart_session_id = request.session['cart_id']
		cart_obj = Cart.objects.get(id=int(get_cart_session_id))
	except Exception as e:
		return redirect("/")

	if request.method == "POST":
		shipping_method  = request.POST.get('shipping-method')
		delivery_method, delivery_time, delivery_amount= shipping_method.split(",")
		cart_obj.delivery_method = delivery_method
		cart_obj.delivery_time = delivery_time
		cart_obj.delivery_amount = delivery_amount
		cart_obj.save()

		return redirect("/order/payment-and-order-confirmation/") 


@login_required
def order_summery_and_payment(request):
	template_name = "orders/order_summery_and_payment.html"
	try:
		get_cart_session_id = request.session['cart_id']
		cart_obj = Cart.objects.get(id=int(get_cart_session_id))
	except Exception as e:
		return redirect("/")

	delivery_info = DeliveryAddress.objects.get(user=request.user)


	# paypal_dict = {
	# 	"business": settings.PAYPAL_PAYMENT_ACCOUNT,
	# 	"amount": order.get_order_total(),
	# 	"item_name": "id#{}".format(order.id_no),
	# 	"invoice": "inv#{}".format(order.id),
	# 	"notify_url": request.build_absolute_uri(reverse('paypal-ipn')),
	# 	"return": request.build_absolute_uri(reverse('successful_payment', args=[order.id])),
	# 	"cancel_return": request.build_absolute_uri(reverse('cancel_payment', args=[order.id])),
	# }

	# form = PayPalPaymentsForm(initial=paypal_dict)

	context= {
		# "form":form,
		"cart_obj":cart_obj,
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



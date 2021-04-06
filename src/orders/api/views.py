from rest_framework.views import APIView
from rest_framework.decorators import api_view
from rest_framework.response import Response
from ..models import (
	Cart, 
	CartProduct, 
	DeliveryAddress, 
	Order,
	OrderStatus,
	VendorOrder,
	VendorOrderProduct,
	OrderDeliveryInfo,
	BillingAddress
	)
from products.models import Product, ProductReview
from products.forms import ProductReviewForm
import random
import string
from ..forms import (
	DeliveryAddressForm, 
	PayPalPaymentsForm, 
	CancelOrderForm,
	BillingAddressForm
)


@api_view(['POST'])
def cart_products_api(request):
	if request.method == "POST":
		cart = request.data.get("cart")
		cart_details = []
		try:
			cart_obj = Cart.objects.get(id=int(cart))
			for product in cart_obj.cartproduct_set.all():
				cart_details.append({
						"id": product.product.id,
						"name": product.product.name,
						"price": product.product.price,
						"sell_price": product.product_price,
						"color": product.color,
						"quantity":product.quantity,
						"size": product.size,
						"is_discounted": True if product.product.discount_percentage > 0 else False,
						"discount_percentage": product.product.discount_percentage,
						"image": "{}{}".format(request.build_absolute_uri('/')[:-1],product.product.image.url)
				})

			return Response(cart_details)

		except Exception as e:
			print(e)
			return Response({"status": "Empty Cart"})
				
		return Response({"status": "Promo Code Applied"})

	return Response({"status": "Bad Request"})






def get_random_string():
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(12))


@api_view(['POST'])
def add_to_cart(request):
	data = dict()
	if request.method == "POST":
		print(request.data)
		print(request.data.get("product"))
		print(request.data.get("quantity"))
		print(request.data.get("size"))
		print(request.data.get("color"))
		print(request.data.get("cart"))

		product = Product.objects.get(id=request.data.get("product"))
		quantity = request.data.get("quantity")
		size = request.data.get("size") or ""
		color = request.data.get("color") or ""
		cart = request.data.get("cart") or None
		try:
			cart_obj = Cart.objects.get(id=int(cart))
			if request.user.is_authenticated and not cart_obj.user:
				cart_obj.user = request.user
				cart_obj.save()
		except Exception as e:
			if request.user.is_authenticated:
				cart_obj = Cart.objects.create(user=request.user, id_no=get_random_string())
			else:
				cart_obj = Cart.objects.create(id_no=get_random_string())

		pro_existis = CartProduct.objects.filter(cart=cart_obj, product=product).exists()
		if not pro_existis:
			CartProduct.objects.create(
				cart=cart_obj,
				product=product,
				product_price=product.get_price(),
				quantity=int(quantity),
				color=color,
				size=size,
				tax_amount=product.tax_amount
			)

		
		return Response({"status": "Added to Cart", "cart":cart_obj.id})

	return Response({"status": "Bad Request"})


@api_view(['POST'])
def remove_form_cart(request):
	if request.method == "POST":
		product = Product.objects.get(id=int(request.data.get("product")))
		cart = request.data.get("cart")
		try:
			cart_obj = Cart.objects.get(id=int(cart))
			cart_obj.cartproduct_set.get(product=product).delete()
			return Response({"status": "Remove to Cart"})
		except Exception as e:
			return Response({"status": "Bad Request"})

	return Response({"status": "Bad Request"})




@api_view(['POST'])
def apply_promo_code(request):
	from dashboard.models import CouponCode
	if request.method == "POST":
		code = request.data.get("promo")
		cart = request.data.get("cart")
		try:
			get_code_obj = CouponCode.objects.get(coupon_code=code, deactivate=False)
		except Exception as e:
			get_code_obj = None

		if get_code_obj:
			try:
				cart_obj = Cart.objects.get(id=int(cart))
				cart_obj.promo_code = get_code_obj.coupon_code
				cart_obj.save()
			except Exception as e:
				return Response({"status": "Bad Request"})
				
		return Response({"status": "Promo Code Applied"})

	return Response({"status": "Bad Request"})





@api_view(['GET'])
def remove_promo_code(request):
	try:
		get_cart_session_id = request.session['cart_id']
		cart_obj = Cart.objects.get(id=int(get_cart_session_id))
		cart_obj.promo_code = None
		cart_obj.save()
	except Exception as e:
		return Response({"status": "Bad Request"})

	return Response({"status": "Remove Promo Code"})




from orders.models import (
	Cart, 
	Order,
	VendorOrderProduct
)
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.contrib.auth.forms import PasswordChangeForm, SetPasswordForm
from products.models import ProductWishList


@api_view(['GET'])
def get_order_history(request):
	order_history = []
	orders = Order.objects.filter(user=request.user)
	for order in orders:
		order_history.append({
			"order_did": order.id,
			"order_id_no": order.id_no,
			"created_at": order.created_at,
			"promo_code": order.promo_code,
			"delivery_method": order.delivery_method,
			"delivery_time": order.delivery_time + " days",
			"delivery_amount": order.delivery_amount,
			"is_paid": order.is_paid,
			"is_complete": order.is_complete,
			"payment_id": order.payment_id,
			"order_subtotal_amount": order.order_subtotal_amount(),
			"get_order_subtotal_with_promo": order.get_order_subtotal_with_promo(),
			"get_order_total": order.get_order_total(),
			"get_order_total_with_promo": order.get_order_total_with_promo(),
			"get_promo_amount": order.get_promo_amount(),
			"get_promo_percentage": order.get_promo_percentage(),
			"is_valid_promo": order.is_valid_promo(),
			"get_tax_total": order.get_tax_total(),


		})
	return Response(order_history)


@api_view(['GET'])
def get_order_details(request,id):
	order_history = {}
	try:
		order = Order.objects.get(user=request.user, id=id)
		order_history = {
			"order_did": order.id,
			"order_id_no": order.id_no,
			"created_at": order.created_at,
			"promo_code": order.promo_code,
			"delivery_method": order.delivery_method,
			"delivery_time": order.delivery_time,
			"delivery_amount": order.delivery_amount,
			"payment_id": order.payment_id,
			"address": order.orderdeliveryinfo.address,
			"products": []
		}

		for product in VendorOrderProduct.objects.filter(vendor_order__main_order=order):
			order_history['products'].append({
				"id": product.product.id,
				"name": product.product.name,
				"product_price": product.product_price,
				"quantity": product.quantity,
				"color": product.color,
				"size": product.size,
				"vendor": product.vendor_order.vendor.company_name
				})
	except Exception as e:
		print(e)

	return Response(order_history)




@api_view(['GET'])
def get_product_wishlist(request):
	product_wishList = []
	wishLists = ProductWishList.objects.filter(user=request.user)
	for wishlist in wishLists:
		try:
			product_wishList.append({
				"id": wishlist.product.id,
				"name": wishlist.product.name,
				"price": wishlist.product.price,
				"sell_price": wishlist.product.sell_price,
				"is_discounted": True if wishlist.product.discount_percentage > 0 else False,
				"discount_percentage": wishlist.product.discount_percentage,
				"vendor": wishlist.product.vendor.company_name,
				"image": "{}{}".format(request.build_absolute_uri('/')[:-1],wishlist.product.image_sm.url)
			})
		except Exception as e:
			print(e)

	return Response(product_wishList)




@api_view(['POST'])
def change_password_api_view(request):
	if request.method == 'POST':
		form = PasswordChangeForm(request.user, request.data)
		if form.is_valid():
			user = form.save()
			return Response({"status": "success"})
		else:
			return Response({"status": "wrong info"})
	return Response({"status": "Bad Request"})







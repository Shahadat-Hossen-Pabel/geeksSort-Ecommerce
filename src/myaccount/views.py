from django.shortcuts import render
from orders.models import Order
from django.conf import settings
from django.urls import reverse
from paypal.standard.forms import PayPalPaymentsForm
# Create your views here.

from products.models import ProductWishList

def myaccount(request):
	template_name = "myaccount/profile.html"
	context = {}
	return render(request, template_name, context)


def order_history(request):
	template_name = "myaccount/order_history.html"
	orders = Order.objects.filter(user=request.user)
	context = {
		'orders':orders
	}
	return render(request, template_name, context)


def order_details(request, id):
	template_name = "myaccount/order_details.html"
	order = Order.objects.get(id=id)
	if not order.is_paid:
		paypal_dict = {
			"business": settings.PAYPAL_PAYMENT_ACCOUNT,
			"amount": order.get_order_total(),
			"item_name": "id#{}".format(order.id_no),
			"invoice": "inv{}".format(order.id),
			"notify_url": request.build_absolute_uri(reverse('paypal-ipn')),
			"return": request.build_absolute_uri(reverse('successful_payment', args=[order.id])),
			"cancel_return": request.build_absolute_uri(reverse('cancel_payment', args=[order.id])),
		}
		form = PayPalPaymentsForm(initial=paypal_dict)
	else:
		form = None

	context = {
		'order':order,
		'form':form
	}
	return render(request, template_name, context)


def product_wish_list(request):
	template_name = "myaccount/product_wishlist_view.html"
	products = ProductWishList.objects.filter(user=request.user)
	context= {
		"products":products,
	}
	return render(request, template_name,context)






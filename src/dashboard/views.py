from django.shortcuts import render, redirect
from products.models import Product
from products.forms import ProductForm, get_product_image_formset

from vendors.models import Vendor
from orders.models import Order
from django.contrib.auth.models import User
from django.db import transaction
from django.core.paginator import Paginator
# Create your views here.

def dashboard_home(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

# FOR VENDOR/SELLER
def my_pending_orders(request):
	template_name = "dashboard/seller/my_pending_order.html"
	orders = Order.objects.filter(cart__user=request.user, order_status="pending")
	context = {
		"orders":orders,
	}
	return render(request, template_name, context)


def my_orders(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)


def my_products(request):
	template_name = "dashboard/seller/my_products.html"
	page_number = request.GET.get('page')
	all_products = Product.objects.filter(vendor=request.user.vendor).order_by("-id")
	paginator = Paginator(all_products, 20)
	products = paginator.get_page(page_number)
	context = {
		"products":products,
	}
	return render(request, template_name, context)

def create_my_product(request):
	template_name = "dashboard/seller/create_my_product.html"
	if request.method == "POST":
		form = ProductForm(request.POST, request.FILES or None)
		ProductImageForm = get_product_image_formset(0)
		image_form = ProductImageForm(request.POST, request.FILES or None, prefix='productimage_set')
		if form.is_valid() and image_form.is_valid():
			form.instance.vendor = request.user.vendor
			form = form.save()
			with transaction.atomic():
				image_form.instance = form
				image_form = image_form.save()
			return redirect("/dashboard/my-product/")
		else:
			print(form.errors)
			print(image_form.errors)
	else:
		form = ProductForm()
		ProductImageForm = get_product_image_formset(5)
		image_form = ProductImageForm()
	context = {
		"form":form,
		'image_form': image_form
	}
	return render(request, template_name, context)

def update_my_product(request, id):
	template_name = "dashboard/seller/create_my_product.html"
	product = Product.objects.get(id=id)
	if request.method == "POST":
		form = ProductForm(request.POST, request.FILES or None, instance=product)
		ProductImageForm = get_product_image_formset(0)
		image_form = ProductImageForm(request.POST, request.FILES or None, prefix='productimage_set', instance=product)
		if form.is_valid() and image_form.is_valid():
			form.instance.vendor = request.user.vendor
			form = form.save()
			with transaction.atomic():
				image_form.instance = form
				image_form = image_form.save()
			return redirect("/dashboard/my-product/")
		else:
			print(form.errors)
			print(image_form.errors)
	else:
		form = ProductForm(instance=product)
		ProductImageForm = get_product_image_formset(5)
		image_form = ProductImageForm(instance=product)
	context = {
		"form":form,
		'image_form': image_form
	}
	return render(request, template_name, context)

# FOR SUPER USER


# CATEGORY
def category_list(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)


def category_create(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

def category_update(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

# SUB CATEGORY

def sub_category_list(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)


def sub_category_create(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

def sub_category_update(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

# PRODUCT CATEGORY

def product_category_list(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)


def product_category_create(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

def product_category_update(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)


# PRODUCTS
def product_list(request):
	template_name = "dashboard/product_list.html"
	page_number = request.GET.get('page')
	all_products = Product.objects.all().order_by("-id")
	paginator = Paginator(all_products, 20)
	products = paginator.get_page(page_number)
	context = {
		"products":products,
	}
	return render(request, template_name, context)


def product_create(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

def product_update(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)


# VENDOR

def vendor_list(request):
	template_name = "dashboard/vendor_list.html"
	page_number = request.GET.get('page')
	all_vendors = Vendor.objects.all().order_by("-id")
	paginator = Paginator(all_vendors, 20)
	vendors = paginator.get_page(page_number)
	context = {
		"vendors":vendors,
	}
	return render(request, template_name, context)

def vendor_details(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

# USERS

def user_list(request):
	template_name = "dashboard/user_list.html"
	page_number = request.GET.get('page')
	all_users = User.objects.all().order_by("-id")
	paginator = Paginator(all_users, 20)
	users = paginator.get_page(page_number)
	context = {
		"users":users,
	}
	return render(request, template_name, context)

def user_details(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)


# ORDERS

def orders_list(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

def orders_details(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)








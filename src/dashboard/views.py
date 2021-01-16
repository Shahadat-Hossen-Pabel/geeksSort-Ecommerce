from django.shortcuts import render, redirect
from products.models import Product, Category, SubCategory, ProductCategory
from products.forms import ProductForm, get_product_image_formset
from django.utils import timezone
from vendors.models import Vendor
from orders.models import Order, VendorOrder
from django.contrib.auth.models import User
from django.db import transaction
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.db.models import Sum

# Create your views here.

@login_required(login_url='/account/vendor/login/')
def dashboard_home(request):
	template_name = "dashboard/dashboard_home.html"
	orders = VendorOrder.objects.filter(vendor__user=request.user)
	orders_total = VendorOrder.objects.filter(is_complete=True)
	orders_today = orders_total.filter(main_order__created_at=timezone.now())
	orders_sell = sum([item.order_subtotal_amount() for item in orders_total])
	orders_today_sell = sum([item.order_subtotal_amount() for item in orders_today])

	pending_orders = orders.filter(is_complete=False, main_order__is_paid=True)
	print(pending_orders)
	context = {
		"orders_total":orders_total.count(),
		"orders_sell":orders_sell,
		"orders_today":orders_today.count(),
		"orders_today_sell":orders_today_sell,
		"pending_orders":pending_orders,
	}
	return render(request, template_name, context)

@login_required(login_url='/account/vendor/login/')
def dashboard_settings(request):
	template_name = "dashboard/owner/dashboard_settings.html"

	context = {

	}
	return render(request, template_name, context)




# FOR VENDOR/SELLER
@login_required(login_url='/account/vendor/login/')
def my_pending_orders(request):
	template_name = "dashboard/seller/my_pending_order.html"
	orders = VendorOrder.objects.filter(
		vendor__user=request.user, 
		is_complete=False,
		main_order__is_paid=True
		)
	context = {
		"orders":orders,
	}
	return render(request, template_name, context)

@login_required(login_url='/account/vendor/login/')
def my_orders(request):
	template_name = "dashboard/seller/my_orders.html"
	orders = VendorOrder.objects.filter(
		vendor__user=request.user, 
		is_complete=True,
		main_order__is_paid=True
		)
	context = {
		"orders":orders,
	}
	return render(request, template_name, context)

@login_required(login_url='/account/vendor/login/')
def my_orders_details(request, id):
	template_name = "dashboard/seller/my_orders_drtails.html"
	order = VendorOrder.objects.get(id=id)
	context = {
		"order":order,
	}
	return render(request, template_name, context)


@login_required(login_url='/account/vendor/login/')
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

@login_required(login_url='/account/vendor/login/')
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

@login_required(login_url='/account/vendor/login/')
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
@login_required(login_url='/account/vendor/login/')
def category_list(request):
	template_name = "dashboard/owner/category_list.html"
	categorys = Category.objects.all().order_by("-id")
	context = {
		"categorys":categorys,
	}
	return render(request, template_name, context)

@login_required(login_url='/account/vendor/login/')
def category_create(request):
	template_name = "dashboard/owner/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

@login_required(login_url='/account/vendor/login/')
def category_update(request):
	template_name = "dashboard/owner/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

# SUB CATEGORY
@login_required(login_url='/account/vendor/login/')
def sub_category_list(request):
	template_name = "dashboard/owner/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

@login_required(login_url='/account/vendor/login/')
def sub_category_create(request):
	template_name = "dashboard/owner/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

@login_required(login_url='/account/vendor/login/')
def sub_category_update(request):
	template_name = "dashboard/owner/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

# PRODUCT CATEGORY
@login_required(login_url='/account/vendor/login/')
def product_category_list(request):
	template_name = "dashboard/owner/dashboard_home.html"
	context = {}
	return render(request, template_name, context)


@login_required(login_url='/account/vendor/login/')
def product_category_create(request):
	template_name = "dashboard/owner/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

@login_required(login_url='/account/vendor/login/')
def product_category_update(request):
	template_name = "dashboard/owner/dashboard_home.html"
	context = {}
	return render(request, template_name, context)


# PRODUCTS
@login_required(login_url='/account/vendor/login/')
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


@login_required(login_url='/account/vendor/login/')
def product_create(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)


@login_required(login_url='/account/vendor/login/')
def product_update(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)


# VENDOR
@login_required(login_url='/account/vendor/login/')
def vendor_list(request):
	template_name = "dashboard/owner/vendor_list.html"
	page_number = request.GET.get('page')
	all_vendors = Vendor.objects.all().order_by("-id")
	paginator = Paginator(all_vendors, 20)
	vendors = paginator.get_page(page_number)
	context = {
		"vendors":vendors,
	}
	return render(request, template_name, context)


@login_required(login_url='/account/vendor/login/')
def vendor_details(request):
	template_name = "dashboard/owner/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

# USERS
@login_required(login_url='/account/vendor/login/')
def user_list(request):
	template_name = "dashboard/owner/user_list.html"
	page_number = request.GET.get('page')
	all_users = User.objects.all().order_by("-id")
	paginator = Paginator(all_users, 20)
	users = paginator.get_page(page_number)
	context = {
		"users":users,
	}
	return render(request, template_name, context)


@login_required(login_url='/account/vendor/login/')
def user_details(request):
	template_name = "dashboard/owner/dashboard_home.html"
	context = {}
	return render(request, template_name, context)


# ORDERS
@login_required(login_url='/account/vendor/login/')
def orders_list(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)


@login_required(login_url='/account/vendor/login/')
def orders_details(request, id):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)








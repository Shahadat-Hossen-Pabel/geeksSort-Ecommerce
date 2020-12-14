from django.shortcuts import render
from products.models import Product
from vendors.models import Vendor
from django.contrib.auth.models import User

from django.core.paginator import Paginator
# Create your views here.

def dashboard_home(request):
	template_name = "dashboard/dashboard_home.html"
	context = {}
	return render(request, template_name, context)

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








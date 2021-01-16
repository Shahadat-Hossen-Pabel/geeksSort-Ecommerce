from django.shortcuts import render
from .models import (
	Product, 
	Category, 
	SubCategory, 
	ProductCategory, 
	ProductWishList,
	ProductSize,
	ProductColor,
	)
from vendors.models import Vendor
from orders.models import Cart
from django.http import JsonResponse
from django.core.paginator import Paginator
from django.db.models import Q
# Create your views here.

def product_global_filter(request):
	template_name = "products/filter_products.html"
	search_q = request.GET.get('q')
	page_number = request.GET.get('page')

	category = request.GET.get('category')
	subcategory = request.GET.get('subcategory')
	innercaegory = request.GET.get('innercaegory')
	size = request.GET.get('size')
	color = request.GET.get('color')
	brand = request.GET.get('brand')
	price_min = request.GET.get('price_min')
	price_max = request.GET.get('price_max')

	if search_q:
		all_products = Product.objects.filter(
			Q(name__icontains=search_q)|
			Q(short_description__icontains=search_q)|
			Q(description__icontains=search_q)|
			Q(vendor__first_name__icontains=search_q)|
			Q(vendor__middle_name__icontains=search_q)|
			Q(vendor__last_name__icontains=search_q)|
			Q(vendor__company_name__icontains=search_q)
			).distinct().order_by("?")

	all_products = Product.objects.filter(
		Q(category__sub_category__category__name__in=category.split(","))|
		Q(category__sub_category__name__in=subcategory.split(","))|
		Q(category__name__in=innercaegory.split(","))
		# Q(size__size__in=size.split(","))|
		# Q(color__color__in=color.split(","))|
		# Q(price__gte=float(price_min))|
		# Q(price__lte=float(price_max))
		).distinct()
	
	paginator = Paginator(all_products, 20)
	products = paginator.get_page(page_number)

	categorys = Category.objects.all()
	sub_categorys = SubCategory.objects.all()
	inner_categorys = ProductCategory.objects.all()
	product_sizes = ProductSize.objects.all()
	product_colors = ProductColor.objects.all()
	vendors = Vendor.objects.filter(active=True)

	context = {
		"products":products,
		"categorys":categorys,
		"sub_categorys":sub_categorys,
		"inner_categorys":inner_categorys,
		"product_sizes":product_sizes,
		"product_colors":product_colors,
		"vendors":vendors,
		"search_q":search_q,
	}
	return render(request, template_name, context)


def search_product(request):
	template_name = "products/search_products.html"
	page_number = request.GET.get('page')
	search_q = request.GET.get('q')
	if search_q:
		all_products = Product.objects.filter(
			Q(name__icontains=search_q)|
			Q(short_description__icontains=search_q)|
			Q(description__icontains=search_q)|
			Q(vendor__first_name__icontains=search_q)|
			Q(vendor__middle_name__icontains=search_q)|
			Q(vendor__last_name__icontains=search_q)|
			Q(vendor__company_name__icontains=search_q)
			).distinct().order_by("?")
	else:
		all_products = Product.objects.all().order_by("?")

	paginator = Paginator(all_products, 20)
	products = paginator.get_page(page_number)
	context = {
		"products":products,
		"search_q":search_q,
	}
	return render(request, template_name, context)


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

	try:
		in_wish_list = ProductWishList.objects.get(user=request.user, product=product)
		in_wish_list = True
	except Exception as e:
		in_wish_list = False

	context= {
		"product":product,
		"this_product_exists":this_product_exists,
		"in_wish_list":in_wish_list,
	}
	return render(request, template_name,context)

def category_details(request, slug):
	template_name = "products/product_category_view.html"
	page_number = request.GET.get('page')
	products = []
	category_name = ""
	try:
		category = Category.objects.get(slug=slug)
	except Exception as e:
		category = None

	if category:
		all_products = Product.objects.filter(category__sub_category__category=category)
		paginator = Paginator(all_products, 20)
		products = paginator.get_page(page_number)
		category_name = category.name


	categorys = Category.objects.all()
	sub_categorys = SubCategory.objects.all()
	inner_categorys = ProductCategory.objects.all()
	product_sizes = ProductSize.objects.all()
	product_colors = ProductColor.objects.all()
	vendors = Vendor.objects.filter(active=True)
	
	context = {
		"products":products,
		"category_name":category_name,
		"categorys":categorys,
		"sub_categorys":sub_categorys,
		"inner_categorys":inner_categorys,
		"product_sizes":product_sizes,
		"product_colors":product_colors,
		"vendors":vendors,
	}

	return render(request, template_name,context)

def sub_category_details(request, slug):
	template_name = "products/product_category_view.html"
	page_number = request.GET.get('page')
	products = []
	category_name = ""
	try:
		category = SubCategory.objects.get(slug=slug)
	except Exception as e:
		category = None

	if category:
		all_products = Product.objects.filter(category__sub_category=category)
		paginator = Paginator(all_products, 20)
		products = paginator.get_page(page_number)
		category_name = category.name

	categorys = Category.objects.all()
	sub_categorys = SubCategory.objects.all()
	inner_categorys = ProductCategory.objects.all()
	product_sizes = ProductSize.objects.all()
	product_colors = ProductColor.objects.all()
	vendors = Vendor.objects.filter(active=True)
	
	context = {
		"products":products,
		"category_name":category_name,
		"categorys":categorys,
		"sub_categorys":sub_categorys,
		"inner_categorys":inner_categorys,
		"product_sizes":product_sizes,
		"product_colors":product_colors,
		"vendors":vendors,
	}

	return render(request, template_name,context)

def product_category_details(request, slug):
	template_name = "products/product_category_view.html"
	page_number = request.GET.get('page')
	products = []
	category_name = ""
	try:
		category = ProductCategory.objects.get(slug=slug)
	except Exception as e:
		category = None
	print(category)
	if category:
		all_products = Product.objects.filter(category=category)
		paginator = Paginator(all_products, 20)
		products = paginator.get_page(page_number)
		category_name = category.name

	categorys = Category.objects.all()
	sub_categorys = SubCategory.objects.all()
	inner_categorys = ProductCategory.objects.all()
	product_sizes = ProductSize.objects.all()
	product_colors = ProductColor.objects.all()
	vendors = Vendor.objects.filter(active=True)
	
	context = {
		"products":products,
		"category_name":category_name,
		"categorys":categorys,
		"sub_categorys":sub_categorys,
		"inner_categorys":inner_categorys,
		"product_sizes":product_sizes,
		"product_colors":product_colors,
		"vendors":vendors,
	}
	return render(request, template_name,context)


def product_wish_list(request):
	template_name = "products/product_wishlist_view.html"
	products = ProductWishList.objects.filter(user=request.user)
	context= {
		"products":products,
	}
	return render(request, template_name,context)


def add_to_wishlist(request, id):
	data = dict()
	try:
		product = Product.objects.get(id=id)
		ProductWishList.objects.create(
			user=request.user,
			product=product
			)
		data['status'] = "ok"
	except Exception as e:
		data['status'] = "not_ok"
	return JsonResponse(data)


def remove_from_wishlist(request, id):
	data = dict()
	try:
		ProductWishList.objects.get(
			user=request.user,
			product__id=id
			).delete()
		data['status'] = "ok"
	except Exception as e:
		data['status'] = "not_ok"
	return JsonResponse(data)


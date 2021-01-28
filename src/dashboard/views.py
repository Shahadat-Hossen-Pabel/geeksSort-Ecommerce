from django.shortcuts import render, redirect
from products.models import (
	Product, Category, 
	SubCategory, 
	ProductCategory,
	ProductSize,
	ProductColor,
	ProductCommissionPercentage
)
from products.forms import (
	ProductForm, 
	get_product_image_formset,
	CategoryForm,
	SubCategoryForm,
	ProductCategoryForm,
	ProductSizeForm,
	ProductColorForm,
	ProductCommissionPercentageForm,
)

from django.utils import timezone
from vendors.models import Vendor
from orders.models import Order, VendorOrder
from django.template.loader import render_to_string
from django.http import JsonResponse
from django.contrib.auth.models import User
from django.db import transaction
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.contrib.auth.decorators import user_passes_test
from django.db.models import Sum, Q
from django_datatables_view.base_datatable_view import BaseDatatableView
from .models import (
	ProductSlider, 
	FreeShippingSettings, 
	GlossaryShippingArea, 
	SiteLogoAndTitle,
	CouponCode
	)
from .forms import (
	SliderForm, 
	FreeShippingSettingsForm, 
	GlossaryShippingAreaForm, 
	SiteLogoAndTitle,
	SiteLogoAndTitleForm,
	CouponCodeForm
	)

from auth.vendor_permission import vendor_permission_requird, super_user_permission_requird

# Create your views here.

@vendor_permission_requird
@login_required(login_url='/account/vendor/login/')
def vendor_dashboard_home(request):
	template_name = "dashboard/dashboard_home.html"
	orders = VendorOrder.objects.filter(vendor__user=request.user)
	orders_total = VendorOrder.objects.filter(is_complete=True)
	orders_today = orders_total.filter(main_order__created_at=timezone.now())
	try:
		orders_sell = sum([item.order_subtotal_amount() for item in orders_total])
		orders_today_sell = sum([item.order_subtotal_amount() for item in orders_today])
	except Exception as e:
		orders_sell = 0
		orders_today_sell = 0
	pending_orders = orders.filter(is_complete=False, main_order__is_paid=True)
	context = {
		"orders_total":orders_total.count(),
		"orders_sell":orders_sell,
		"orders_today":orders_today.count(),
		"orders_today_sell":orders_today_sell,
		"pending_orders":pending_orders,
		"vendor_menu":True,
		"admin_menu":False,
	}
	return render(request, template_name, context)

@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def admin_dashboard_home(request):
	template_name = "dashboard/dashboard_home.html"
	orders = VendorOrder.objects.filter(vendor__user=request.user)
	orders_total = VendorOrder.objects.filter(is_complete=True)
	orders_today = orders_total.filter(main_order__created_at=timezone.now())
	try:
		orders_sell = sum([item.order_subtotal_amount() for item in orders_total])
		orders_today_sell = sum([item.order_subtotal_amount() for item in orders_today])
	except Exception as e:
		orders_sell = 0
		orders_today_sell = 0
	pending_orders = orders.filter(is_complete=False, main_order__is_paid=True)
	context = {
		"orders_total":orders_total.count(),
		"orders_sell":orders_sell,
		"orders_today":orders_today.count(),
		"orders_today_sell":orders_today_sell,
		"pending_orders":pending_orders,
		"vendor_menu":False,
		"admin_menu":True,	
	}
	return render(request, template_name, context)


# FOR VENDOR/SELLER
@vendor_permission_requird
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
		"vendor_menu":True,
		"admin_menu":False,
	}
	return render(request, template_name, context)


class OrdersListJson(BaseDatatableView):
	order_columns = [
		"main_order__id_no",
		"main_order__user",
		"main_order",
		"main_order__created_at",
		"main_order",
		"main_order"
	]

	def get_initial_queryset(self):
		condition = self.request.GET.get("condition")
		if condition == "pending":
			return VendorOrder.objects.filter(vendor__user=self.request.user, 
				is_complete=False,main_order__is_paid=True).order_by("-id")
		else:
			return VendorOrder.objects.filter(vendor__user=self.request.user, 
				is_complete=True,main_order__is_paid=True).order_by("-id")

	def filter_queryset(self, qs):
		return qs

	def prepare_results(self, qs):
		json_data = []
		for item in qs:
			button = '<button class="btn btn-info btn-sm" onclick="loadOption(this)" target_url="/dashboard/vendor/my-order/{}/details/">View</button>'.format(item.id)
			json_data.append([
				item.main_order.id_no,
				item.main_order.user.username,
				# item.main_order.get_order_total(),
				"-",
				"-",
				"-",
				button
			])
		return json_data


@vendor_permission_requird
@login_required(login_url='/account/vendor/login/')
def my_orders_details(request, id):
	data = dict()
	template_name = "dashboard/seller/my_orders_drtails.html"
	order = VendorOrder.objects.get(id=id)
	context = {
		"order":order,
	}
	data['html_form'] = render_to_string(template_name, context, request=request)
	return JsonResponse(data)



@vendor_permission_requird
@login_required(login_url='/account/vendor/login/')
def my_cancel_orders(request):
	template_name = "dashboard/seller/my_cancel_orders.html"
	orders = VendorOrder.objects.filter(
		vendor__user=request.user, 
		is_complete=False,
		main_order__is_paid=True
		)
	context = {
		"orders":orders,
		"vendor_menu":True,
		"admin_menu":False,
	}
	return render(request, template_name, context)


@vendor_permission_requird
@login_required(login_url='/account/vendor/login/')
def my_orders(request):
	template_name = "dashboard/seller/my_orders.html"
	context = {
		"vendor_menu":True,
		"admin_menu":False,
	}
	return render(request, template_name, context)


@vendor_permission_requird
@login_required(login_url='/account/vendor/login/')
def my_active_products(request):
	template_name = "dashboard/seller/my_active_products.html"
	context = {
		"vendor_menu":True,
		"admin_menu":False,
	}
	return render(request, template_name, context)


@vendor_permission_requird
@login_required(login_url='/account/vendor/login/')
def my_unapproved_products(request):
	template_name = "dashboard/seller/my_unapproved_products.html"
	context = {
		"vendor_menu":True,
		"admin_menu":False,
	}
	return render(request, template_name, context)


@vendor_permission_requird
@login_required(login_url='/account/vendor/login/')
def my_inactive_products(request):
	template_name = "dashboard/seller/my_inactive_products.html"
	context = {
		"vendor_menu":True,
		"admin_menu":False,
	}
	return render(request, template_name, context)

class ProductListJson(BaseDatatableView):
	order_columns = [
		"id",
		"image",
		"name",
		"category",
		"price",
		"discount_percentage",
		"discount_percentage",
		"size__size",
		"color__color",
		"productcommissionpercentage",
		"stock",
		"id",
		"id",
	]

	def get_initial_queryset(self):
		condition = self.request.GET.get("condition")
		if condition == "Active":
			return Product.objects.filter(vendor=self.request.user.vendor, approved=True, deactivate=False).order_by("-id")
		elif condition == "Inactive":
			return Product.objects.filter(vendor=self.request.user.vendor, approved=True, deactivate=True).order_by("-id")
		elif condition == "Unapproved":
			return Product.objects.filter(vendor=self.request.user.vendor,approved=False).order_by("-id")

	def filter_queryset(self, qs):
		search = self.request.POST.get('search[value]', None)
		if search:
		    qs = qs.filter(
				Q(name__icontains=search)|
				Q(price__icontains=search)|
				Q(discount_percentage__icontains=search)|
				Q(category__name__icontains=search)|
				Q(category__sub_category__name__icontains=search)|
				Q(category__sub_category__category__name__icontains=search)|
				Q(size__size__icontains=search)|
				Q(color__color__icontains=search)|
				Q(stock__icontains=search)|
				Q(width__icontains=search)|
				Q(height__icontains=search)|
				Q(depth__icontains=search)|
				Q(weight__icontains=search)
		    ).distinct()

		return qs

	def prepare_results(self, qs):
		json_data = []
		for item in qs:
			try:
				product_image_html = '<img src="{}" style="width: 30px;">'.format(item.image_sm.url)
			except Exception as e:
				product_image_html = '<img src="{}" style="width: 30px;">'.format(item.image.url)

			try:
				product_commission = item.productcommissionpercentage.commission
			except Exception as e:
				product_commission = "-"

			action_button = '''
				<a href="/dashboard/vendor/my-product/update/{}/">
					<button type="button" class="btn btn-info btn-sm">Edit</button>
				</a>
				<button type="button" class="btn btn-info btn-sm">View</button>
			'''.format(item.id)

			json_data.append([
				item.id,
				product_image_html,
				"{}".format(item.name),
				"{}".format(item.category),
				"${}".format(item.price),
				"{}%".format(item.discount_percentage),
				"${}".format(item.get_sell_price()),
				", ".join(item.get_size_list()) if item.size else "-",
				", ".join(item.get_color_list()) if item.color else "-",
				product_commission,
				item.total_order(),
				item.stock,
				action_button
			])

		return json_data


@vendor_permission_requird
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
		'image_form': image_form,
		"vendor_menu":True,
		"admin_menu":False,
	}
	return render(request, template_name, context)


@vendor_permission_requird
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
		'image_form': image_form,
		"vendor_menu":True,
		"admin_menu":False,
	}
	return render(request, template_name, context)


# FOR SUPER USER

# CATEGORYS
@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def product_categorys(request):
	template_name = "dashboard/owner/product_categorys.html"
	categorys = Category.objects.all().order_by("-id")
	sub_categorys = SubCategory.objects.all().order_by("-id")
	product_categorys = ProductCategory.objects.all().order_by("-id")

	cat_form = CategoryForm()
	subcat_form = SubCategoryForm()
	productcat_form = ProductCategoryForm()

	context = {
		"vendor_menu":False,
		"admin_menu":True,
		"categorys":categorys,
		"sub_categorys":sub_categorys,
		"product_categorys":product_categorys,
		"cat_form":cat_form,
		"subcat_form":subcat_form,
		"productcat_form":productcat_form,
	}
	return render(request, template_name, context)


@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def category_create(request):
	if request.method == "POST":
		form = CategoryForm(request.POST)
		if form.is_valid():
			form.save()

	return redirect("/dashboard/admin/categorys/")

@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def category_update(request,id):
	data = dict()
	category = Category.objects.get(id=id)
	if request.method == "POST":
		form = CategoryForm(request.POST, instance=category)
		if form.is_valid():
			form.save()
			return redirect("/dashboard/admin/categorys/")

	template_name = "dashboard/owner/category_update.html"
	context = {
		"form": CategoryForm(instance=category),
		"category":category,
	}
	data['html_form'] = render_to_string(template_name, context, request=request)
	return JsonResponse(data)


# SUB CATEGORY
@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def subcategory_create(request):
	if request.method == "POST":
		form = SubCategoryForm(request.POST)
		if form.is_valid():
			form.save()

	return redirect("/dashboard/admin/categorys/")

@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def subcategory_update(request,id):
	data = dict()
	subcategory = SubCategory.objects.get(id=id)
	if request.method == "POST":
		form = SubCategoryForm(request.POST, instance=subcategory)
		if form.is_valid():
			form.save()
			return redirect("/dashboard/admin/categorys/")

	template_name = "dashboard/owner/subcategory_update.html"
	context = {
		"form": SubCategoryForm(instance=subcategory),
		"subcategory":subcategory,
	}
	data['html_form'] = render_to_string(template_name, context, request=request)
	return JsonResponse(data)

# PRODUCT CATEGORY
@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def product_category_create(request):
	if request.method == "POST":
		form = ProductCategoryForm(request.POST)
		if form.is_valid():
			form.save()

	return redirect("/dashboard/admin/categorys/")

@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def product_category_update(request,id):
	data = dict()
	product_category = ProductCategory.objects.get(id=id)
	if request.method == "POST":
		form = ProductCategoryForm(request.POST, instance=product_category)
		if form.is_valid():
			form.save()
			return redirect("/dashboard/admin/categorys/")

	template_name = "dashboard/owner/product_category_update.html"
	context = {
		"form": ProductCategoryForm(instance=product_category),
		"product_category":product_category,
	}
	data['html_form'] = render_to_string(template_name, context, request=request)
	return JsonResponse(data)

#COLOR AND SIZE
@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def product_colors_and_sizes(request):
	template_name = "dashboard/owner/product_colors_and_sizes.html"
	sizes = ProductSize.objects.all().order_by("-id")
	colors = ProductColor.objects.all().order_by("-id")
	size_form = ProductSizeForm()
	color_form = ProductColorForm()
	context = {
		"vendor_menu":False,
		"admin_menu":True,
		"colors":colors,
		"sizes":sizes,
		"color_form":color_form,
		"size_form":size_form,
	}
	return render(request, template_name, context)

@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def product_size_create(request):
	if request.method == "POST":
		form = ProductSizeForm(request.POST)
		if form.is_valid():
			form.save()

	return redirect("/dashboard/admin/product-colors-and-sizes/")

@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def product_size_update(request, id):
	data = dict()
	size = ProductSize.objects.get(id=id)
	if request.method == "POST":
		form = ProductSizeForm(request.POST, instance=size)
		if form.is_valid():
			form.save()
			return redirect("/dashboard/admin/product-colors-and-sizes/")

	template_name = "dashboard/owner/product_size_update.html"
	context = {
		"form": ProductSizeForm(instance=size),
		"size":size,
	}
	data['html_form'] = render_to_string(template_name, context, request=request)
	return JsonResponse(data)



@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def product_color_create(request):
	if request.method == "POST":
		form = ProductColorForm(request.POST)
		if form.is_valid():
			form.save()

	return redirect("/dashboard/admin/product-colors-and-sizes/")

@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def product_color_update(request, id):
	data = dict()
	color = ProductColor.objects.get(id=id)
	if request.method == "POST":
		form = ProductColorForm(request.POST, instance=color)
		if form.is_valid():
			form.save()
			return redirect("/dashboard/admin/product-colors-and-sizes/")

	template_name = "dashboard/owner/product_color_update.html"
	context = {
		"form": ProductColorForm(instance=color),
		"color":color,
	}
	data['html_form'] = render_to_string(template_name, context, request=request)
	return JsonResponse(data)


# PRODUCTS
@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def product_list(request):
	template_name = "dashboard/owner/product_list.html"
	context = {
		"vendor_menu":False,
		"admin_menu":True,
	}
	return render(request, template_name, context)

@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def product_request(request):
	template_name = "dashboard/owner/product_request.html"
	context = {
		"vendor_menu":False,
		"admin_menu":True,
	}
	return render(request, template_name, context)

@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def declined_product_request(request):
	template_name = "dashboard/owner/declined_product_request.html"
	context = {
		"vendor_menu":False,
		"admin_menu":True,
	}
	return render(request, template_name, context)

@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def hidden_product_list(request):
	template_name = "dashboard/owner/hidden_product_list.html"
	context = {
		"vendor_menu":False,
		"admin_menu":True,
	}
	return render(request, template_name, context)


class AllProductListJson(BaseDatatableView):
	order_columns = [
		"id",
		"image",
		"name",
		"Vendor",
		"category",
		"price",
		"discount_percentage",
		"discount_percentage",
		"size__size",
		"color__color",
		"productcommissionpercentage",
		"stock",
		"id",
	]

	def get_initial_queryset(self):
		self.condition = self.request.GET.get("condition")
		print(self.condition)
		if self.condition == "active":
			print(Product.objects.filter(approved=True, deactivate=False, rejected=False).order_by("-id"))
			return Product.objects.filter(approved=True, deactivate=False, rejected=False).order_by("-id")
		if self.condition == "unapproved":
			return Product.objects.filter(approved=False, deactivate=False, rejected=False).order_by("-id")
		if self.condition == "rejected":
			return Product.objects.filter(rejected=True).order_by("-id")
		if self.condition == "deactivate":
			return Product.objects.filter(approved=True, deactivate=True, rejected=False).order_by("-id")

	def filter_queryset(self, qs):
		search = self.request.POST.get('search[value]', None)
		if search:
			qs = qs.filter(
				Q(name__icontains=search)|
				Q(price__icontains=search)|
				Q(discount_percentage__icontains=search)|
				Q(category__name__icontains=search)|
				Q(category__sub_category__name__icontains=search)|
				Q(category__sub_category__category__name__icontains=search)|
				Q(size__size__icontains=search)|
				Q(color__color__icontains=search)|
				Q(stock__icontains=search)|
				Q(width__icontains=search)|
				Q(height__icontains=search)|
				Q(depth__icontains=search)|
				Q(weight__icontains=search)
		    ).distinct()

		return qs

	def prepare_results(self, qs):
		json_data = []
		for item in qs:
			if self.condition == "active":
				action_buttons = '''
				<button class="btn btn-info btn-sm" target_url="/dashboard/admin/product_option/{}/" 
				onclick="loadOption(this);">Option</button>
				<a href="/product/{}/" target="_blank">
				<button class="btn btn-info btn-sm">View</button>
				</a>
				'''.format(item.id, item.slug)

			if self.condition == "unapproved":
				action_buttons = '''
				<button class="btn btn-info btn-sm" target_url="/dashboard/admin/product_option/{}/" 
				onclick="loadOption(this);">Option</button>
				<a href="/product/{}/" target="_blank">
				<button class="btn btn-info btn-sm">View</button>
				</a>
				'''.format(item.id, item.slug)

			if self.condition == "rejected":
				action_buttons = '''
				<button class="btn btn-info btn-sm" target_url="/dashboard/admin/product_option/{}/" 
				onclick="loadOption(this);">Option</button>
				<a href="/product/{}/" target="_blank">
				<button class="btn btn-info btn-sm">View</button>
				</a>
				'''.format(item.id, item.slug)

			if self.condition == "deactivate":
				action_buttons = '''
				<a href="/product/{}/">
				<button class="btn btn-info btn-sm">View</button>
				</a>
				'''.format(item.slug)

			try:
				product_image_html = '<img src="{}" style="width: 30px;">'.format(item.image_sm.url)
			except Exception as e:
				product_image_html = '<img src="{}" style="width: 30px;">'.format(item.image.url)

			try:
				product_commission = item.productcommissionpercentage.commission
			except Exception as e:
				product_commission = "-"


			json_data.append([
				item.id,
				product_image_html,
				"{}".format(item.name),
				"{}".format(item.vendor.company_name),
				"{}".format(item.category),
				"${}".format(item.price),
				"{}%".format(item.discount_percentage),
				"${}".format(item.get_sell_price()),
				", ".join(item.get_size_list()) if item.size else "-",
				", ".join(item.get_color_list()) if item.color else "-",
				product_commission,
				item.stock,
				action_buttons
			])
		return json_data


@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def product_option(request, id):
	data = dict()
	product = Product.objects.get(id=id)
	template_name = "dashboard/owner/product_option_modal.html"
	try:
		pcp = ProductCommissionPercentage.objects.get(product=product)
	except Exception as e:
		pcp = ProductCommissionPercentage.objects.create(product=product)

	form = ProductCommissionPercentageForm(instance=pcp)
	context = {
		"product":product,
		"form":form,
	}
	data['option_html'] = render_to_string(template_name, context, request=request)
	return JsonResponse(data)


@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def product_commission_update(request, id):
	product = Product.objects.get(id=id)
	if request.method == "POST":
		form = ProductCommissionPercentageForm(request.POST,instance=product.productcommissionpercentage)
		if form.is_valid():
			form.save()

		product.approved = True
		product.save()

	return redirect(request.META.get('HTTP_REFERER'))

@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def product_rejected(request, id):
	product = Product.objects.get(id=id)
	product.rejected = True
	product.save()
	return redirect(request.META.get('HTTP_REFERER'))

# VENDOR
@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def vendor_list(request):
	template_name = "dashboard/owner/vendor_list.html"
	context = {
		"vendor_menu":False,
		"admin_menu":True,
	}
	return render(request, template_name, context)


@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def deactivate_vendor_list(request):
	template_name = "dashboard/owner/deactivate_vendor_list.html"
	context = {
		"vendor_menu":False,
		"admin_menu":True,
	}
	return render(request, template_name, context)


class VendorListJson(BaseDatatableView):
	order_columns = [
		"id",
		"first_name",
		"last_name",
		"company_name",
		"email",
		"phone",
		"country",
		"state",
		"city",
		"zipcode",
		"address",
		"id"
	]

	def get_initial_queryset(self):
		self.active_status = self.request.GET.get("active")
		return Vendor.objects.filter(active=self.active_status).order_by("-id")

	def filter_queryset(self, qs):
		search = self.request.POST.get('search[value]', None)
		if search:
			qs = qs.filter(
				Q(id__icontains=search)|
				Q(first_name__icontains=search)|
				Q(last_name__icontains=search)|
				Q(company_name__icontains=search)|
				Q(email__icontains=search)|
				Q(phone__icontains=search)|
				Q(country__icontains=search)|
				Q(state__icontains=search)|
				Q(city__icontains=search)|
				Q(zipcode__icontains=search)|
				Q(address__icontains=search)
		    ).distinct()

		return qs

	def prepare_results(self, qs):
		json_data = []
		for item in qs:
			if self.active_status == "True":
				action_button = '''
					<a href="/dashboard/admin/vendor_active_deactive/{}/">
						<button type="button" class="btn btn-info btn-sm">Deactivate</button>
					</a>
				'''.format(item.id)
			else:
				action_button = '''
					<a href="/dashboard/admin/vendor_active_deactive/{}/">
						<button type="button" class="btn btn-info btn-sm">Make Active</button>
					</a>
				'''.format(item.id)

			json_data.append([
				item.id,
				item.first_name,
				item.last_name,
				item.company_name,
				item.email,
				item.phone,
				item.country,
				item.state,
				item.city,
				item.zipcode,
				item.address,
				action_button
			])
		return json_data



@login_required(login_url='/account/vendor/login/')
def vendor_active_deactive(request, id):
	vendor = Vendor.objects.get(id=id)
	vendor.active = not vendor.active
	vendor.save()
	return redirect(request.META.get('HTTP_REFERER'))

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
@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def orders_list(request):
	template_name = "dashboard/owner/orders_list.html"
	context = {
		"vendor_menu":False,
		"admin_menu":True,
	}
	return render(request, template_name, context)

@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def pending_orders_list(request):
	template_name = "dashboard/owner/pending_orders_list.html"
	context = {
		"vendor_menu":False,
		"admin_menu":True,
	}
	return render(request, template_name, context)

@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def cancel_orders_list(request):
	template_name = "dashboard/owner/orders_list.html"
	context = {
		"vendor_menu":False,
		"admin_menu":True,
	}
	return render(request, template_name, context)


#admin order
class OrderListJson(BaseDatatableView):
	order_columns = [
		"id_no",
		"user",
		"created_at",
		"users",
		"users",
		"users",
		"users"
	]

	def get_initial_queryset(self):
		condition = self.request.GET.get("condition")
		if  condition == "pending":
			return Order.objects.filter(is_paid=True, is_complete=False).order_by("-id")
		else:
			return Order.objects.filter(is_paid=True, is_complete=True).order_by("-id")

	def filter_queryset(self, qs):
		return qs
		# try:
		#     search = literal_eval(self.request.POST.get('search[value]', None))
		# except Exception as e:
		#     search = None

		# if search:
		#     qs = qs.filter(
		#         Q(specific_id__icontains=search['value'])|
		#         Q(patient_name__icontains=search['value'])|
		#         Q(cycle__icontains=search['value'])
		#     )

	def prepare_results(self, qs):
		json_data = []
		for item in qs:
			button = '<button class="btn btn-info btn-sm" onclick="loadOption(this)" target_url="/dashboard/admin/admin_orders/{}/details/">View</button>'.format(item.id)
			try:
				order_total = item.get_order_total()
			except Exception as e:
				order_total = 0

			json_data.append([
				item.id_no,
				item.user.username,
				item.created_at,
				"x",
				order_total,
				"x",
				button
			])
		return json_data


@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def orders_details(request, id):
	data = dict()
	template_name = "dashboard/owner/orders_drtails.html"
	order = Order.objects.get(id=id)
	context = {
		"order":order,
	}
	data['html_form'] = render_to_string(template_name, context, request=request)
	return JsonResponse(data)


#Coupons
@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def coupons(request):
	template_name = "dashboard/owner/coupons.html"
	coupons = CouponCode.objects.all().order_by("-id")
	form = CouponCodeForm()
	context = {
		"vendor_menu":False,
		"admin_menu":True,
		"coupons":coupons,
		"form":form,
	}
	return render(request, template_name, context)

@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def coupons_create(request):
	if request.method == "POST":
		form = CouponCodeForm(request.POST)
		if  form.is_valid():
			form.save()
	return redirect("/dashboard/admin/coupons/")


@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def coupons_update(request, id):
	data = dict()
	coupon = CouponCode.objects.get(id=id)
	if request.method == "POST":
		form = CouponCodeForm(request.POST, instance=coupon)
		if  form.is_valid():
			form.save()
		return redirect("/dashboard/admin/coupons/")

	template_name = "dashboard/owner/coupon_update.html"
	context = {
		"form": CouponCodeForm(instance=coupon),
		"coupon":coupon,
	}
	data['html_form'] = render_to_string(template_name, context, request=request)
	return JsonResponse(data)

# SETTINGS
@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def dashboard_properties(request):
	template_name = "dashboard/owner/properties.html"
	logo_title_obj = SiteLogoAndTitle.objects.last()
	if logo_title_obj:
		logo_form = SiteLogoAndTitleForm(instance=logo_title_obj)
	else:
		logo_form = SiteLogoAndTitleForm()

	context = {
		"vendor_menu":False,
		"admin_menu":True,
		"logo_form":logo_form,
		"logo_title_obj":logo_title_obj,
	}
	return render(request, template_name, context)


@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def dashboard_properties_logo_create_update(request):
	logo_title_obj = SiteLogoAndTitle.objects.last()
	if logo_title_obj:
		logo_form = SiteLogoAndTitleForm(request.POST, request.FILES or None, instance=logo_title_obj)
	else:
		logo_form = SiteLogoAndTitleForm(request.POST, request.FILES or None)

	if  logo_form.is_valid():
		logo_form.save()

	return redirect("/dashboard/admin/properties/")



@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def dashboard_shipping_method(request):
	template_name = "dashboard/owner/shipping_method.html"
	free_shipping_obj = FreeShippingSettings.objects.last()
	glossary_obj = GlossaryShippingArea.objects.last()

	if glossary_obj:
		glossary_form = GlossaryShippingAreaForm(instance=glossary_obj)
	else:
		glossary_form = GlossaryShippingAreaForm()

	if free_shipping_obj:
		free_form = FreeShippingSettingsForm(instance=free_shipping_obj)
	else:
		free_form = FreeShippingSettingsForm()

	context = {
		"free_shipping_obj":free_shipping_obj,
		"glossary_obj":glossary_obj,
		"glossary_form":glossary_form,
		"free_form":free_form,
		"vendor_menu":False,
		"admin_menu":True,
	}
	return render(request, template_name, context)


@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def dashboard_free_shipping_create_or_update(request):
	free_shipping_obj = FreeShippingSettings.objects.last()
	if request.method == "POST":
		if free_shipping_obj:
			form = FreeShippingSettingsForm(request.POST, instance=free_shipping_obj)
		else:
			form = FreeShippingSettingsForm(request.POST)
		if  form.is_valid():
			form.save()
	return redirect("/dashboard/admin/shipping_method/")


@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def dashboard_glossary_zipcode_create_or_update(request):
	glossary_obj = GlossaryShippingArea.objects.last()
	if request.method == "POST":
		if glossary_obj:
			form = GlossaryShippingAreaForm(request.POST, instance=glossary_obj)
		else:
			form = GlossaryShippingAreaForm(request.POST)
		if  form.is_valid():
			form.save()
	return redirect("/dashboard/admin/shipping_method/")


#DASHBOARD SLIDER
@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def dashboard_slider(request):
	template_name = "dashboard/owner/slider.html"
	sliders = ProductSlider.objects.all()
	form = SliderForm()
	context = {
		"sliders":sliders,
		"vendor_menu":False,
		"admin_menu":True,
		"form":form,
	}
	return render(request, template_name, context)


@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def dashboard_slider_create(request):
	if request.method == "POST":
		form = SliderForm(request.POST, request.FILES or None)
		if  form.is_valid():
			form.save()
	return redirect("/dashboard/admin/sliders/")


@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def dashboard_slider_update(request, id):
	data = dict()
	slider = ProductSlider.objects.get(id=id)
	if request.method == "POST":
		form = SliderForm(request.POST, request.FILES or None, instance=slider)
		if  form.is_valid():
			form.save()
		return redirect("/dashboard/admin/sliders/")

	template_name = "dashboard/owner/slider_update.html"
	context = {
		"form": SliderForm(instance=slider),
		"slider":slider,
	}
	data['html_form'] = render_to_string(template_name, context, request=request)
	return JsonResponse(data)


@super_user_permission_requird
@login_required(login_url='/account/vendor/login/')
def dashboard_slider_delete(request, id):
	slider = ProductSlider.objects.get(id=id)
	slider.delete()
	return redirect("/dashboard/admin/sliders/")










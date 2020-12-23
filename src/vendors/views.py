from django.shortcuts import render
from django.core.paginator import Paginator
from products.models import Product
from .models import Vendor
# Create your views here.

def vendor_details(request,id):
	template_name = "vendors/vendor_details.html"
	vendor = Vendor.objects.get(id=id)
	page_number = request.GET.get('page')
	all_products = Product.objects.filter(vendor=vendor).order_by("-id")
	paginator = Paginator(all_products, 20)
	products = paginator.get_page(page_number)
	context = {
		"products":products,
		"vendor_name":vendor.company_name,
	}
	return render(request, template_name, context)

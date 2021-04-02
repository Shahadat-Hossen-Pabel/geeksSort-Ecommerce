from rest_framework.views import APIView
from rest_framework.response import Response
from products.models import (
	Category, 
	Product,
	SubCategory,
	ProductCategory
	)
from rest_framework.pagination import PageNumberPagination
from django.core.paginator import Paginator
# from rest_framework.permissions import IsAuthenticated




class HomeView(APIView):
	def get(self, request, format=None):
		content = {'category':[]}
		for category in Category.objects.all().order_by("position"):
			if category.show_product_by_subcategory:
				for subcategory in category.subcategory_set.all():
					if subcategory.product_count() > 0:
						category_dict = {}
						category_dict["name"] = subcategory.name
						category_dict["id"] = subcategory.id
						category_dict["is_sub_category"] = True
						category_dict["products"] = []
						for product in subcategory.get_product_list():
							product_list = {}
							product_list["name"] = product.name[:25]
							product_list["id"] = product.id
							product_list["price"] = product.price
							product_list["sell_price"] = product.sell_price
							product_list["is_discounted"] = True if product.discount_percentage > 0 else False
							product_list["discount_percentage"] = product.discount_percentage
							product_list["image"] = "{}{}".format(self.request.build_absolute_uri('/')[:-1],product.image_sm.url)
							category_dict["products"].append(product_list)
						content['category'].append(category_dict)

			else:
				if category.product_count() > 0:
					category_dict = {}
					category_dict["name"] = category.name
					category_dict["id"] = category.id
					category_dict["is_sub_category"] = False
					category_dict["products"] = []
					for product in category.get_product_list():
						product_list = {}
						product_list["name"] = product.name[:25]
						product_list["id"] = product.id
						product_list["price"] = product.price
						product_list["sell_price"] = product.sell_price
						product_list["is_discounted"] = True if product.discount_percentage > 0 else False
						product_list["discount_percentage"] = product.discount_percentage
						product_list["image"] = "{}{}".format(self.request.build_absolute_uri('/')[:-1],product.image_sm.url)
						category_dict["products"].append(product_list)
					content['category'].append(category_dict)
		return Response(content)


class ProductDetailsView(APIView):
	def get(self, request, pk, format=None):
		content = {}
		try:
			product = Product.objects.get(pk=pk)
		except Exception as e:
			product = None

		if product:
			content["name"] = product.name
			content["id"] = product.id
			content["price"] = product.price
			content["sell_price"] = product.sell_price
			content["is_discounted"] = True if product.discount_percentage > 0 else False
			content["discount_percentage"] = product.discount_percentage
			content["vendor"] = product.vendor.get_name()
			content["vendor_id"] = product.vendor.id
			content["category_id"] = product.category.id
			content["category_name"] = product.category.name
			content["short_description"] = product.short_description
			content["description"] = product.description
			content["is_show_size"] = product.is_size()
			content["is_show_color"] = product.is_color()
			content["is_out_of_stock"] = True if product.stock < 2 else False
			content["stock"] = product.stock
			content["images"] = []
			content["size"] = product.get_size_list()
			content["color"] = product.get_color_list()
			content["images"].append({
				"image_url": "{}{}".format(self.request.build_absolute_uri('/')[:-1],product.image.url),
				"color": ""
				})
			for img in product.productimage_set.all():
				content["images"].append({
					"image_url": "{}{}".format(self.request.build_absolute_uri('/')[:-1],img.image.url),
					"color": img.color.color if img.color else ""
					})
		return Response(content)





class ProductCategoryDetailsView(APIView):

	def get(self, request, pk, format=None):
		content = {
		'subcategorys':[],
		'products':[]
		}
		

		try:
			category = Category.objects.get(id=pk)
		except Exception as e:
			category = None

		for subcategory in category.subcategory_set.all():
			content["subcategorys"].append({
				"name": subcategory.name,
				"id": subcategory.id,
				})

		if category.product_count() > 0:
			content["name"] = category.name
			content["cat_id"] = category.id

			page_number = self.request.GET.get('page')
			paginator = Paginator(category.get_product_list(), 10)
			products = paginator.get_page(page_number)
			content['total_page_number'] = paginator.num_pages
			content['current_number'] = int(page_number) if page_number else 1
			content['total_page'] = paginator.num_pages
			content['current_page'] = self.request.build_absolute_uri("?")[:-1] + "/?page={}".format(int(page_number) if page_number else 1)
			content['next_page'] = self.request.build_absolute_uri("?")[:-1] + "/?page={}".format(int(page_number)+1 if page_number else 2)

			for product in products:
				product_list = {}
				product_images = []
				product_list["name"] = product.name
				product_list["id"] = product.id
				product_list["price"] = product.price
				product_list["sell_price"] = product.sell_price
				product_list["is_discounted"] = True if product.discount_percentage > 0 else False
				product_list["discount_percentage"] = product.discount_percentage
				product_images.append({
					"image_url": "{}{}".format(self.request.build_absolute_uri('/')[:-1],product.image.url),
					"color": ""
					})

				for image in product.productimage_set.all():
					product_images.append({
						"image_url": "{}{}".format(self.request.build_absolute_uri('/')[:-1],image.image.url),
						"color": image.color.color if image.color else ""
						})

				product_list["images"] = product_images 
				content["products"].append(product_list)

		return Response(content)


class ProductSubCategoryDetailsView(APIView):
	def get(self, request, pk, format=None):
		content = {
		'products':[],
		'inner_subcategorys':[]
		}

		try:
			subcategory = SubCategory.objects.get(id=pk)
		except Exception as e:
			subcategory = None

		for product_category in subcategory.productcategory_set.all():
			content["inner_subcategorys"].append({
				"name": subcategory.name,
				"id": subcategory.id,
				})

		if subcategory.product_count() > 0:
			content["name"] = subcategory.name
			content["cat_id"] = subcategory.id

			page_number = self.request.GET.get('page')
			paginator = Paginator(subcategory.get_product_list(), 10)
			products = paginator.get_page(page_number)
			content['total_page_number'] = paginator.num_pages
			content['current_number'] = int(page_number) if page_number else 1
			content['total_page'] = paginator.num_pages
			content['current_page'] = self.request.build_absolute_uri("?")[:-1] + "/?page={}".format(int(page_number) if page_number else 1)
			content['next_page'] = self.request.build_absolute_uri("?")[:-1] + "/?page={}".format(int(page_number)+1 if page_number else 2)

			for product in products:
				product_list = {}
				product_images = []
				product_list["name"] = product.name
				product_list["id"] = product.id
				product_list["price"] = product.price
				product_list["sell_price"] = product.sell_price
				product_list["is_discounted"] = True if product.discount_percentage > 0 else False
				product_list["discount_percentage"] = product.discount_percentage
				product_images.append({
					"image_url": "{}{}".format(self.request.build_absolute_uri('/')[:-1],product.image.url),
					"color": ""
					})

				for image in product.productimage_set.all():
					product_images.append({
						"image_url": "{}{}".format(self.request.build_absolute_uri('/')[:-1],image.image.url),
						"color": image.color.color if image.color else ""
						})

				product_list["images"] = product_images 
				content["products"].append(product_list)

		return Response(content)



class ProductInnerCategoryDetailsView(APIView):
	def get(self, request, pk, format=None):
		content = {
		'products':[]
		}

		try:
			innercategory = ProductCategory.objects.get(id=pk)
		except Exception as e:
			innercategory = None

		if innercategory.product_count() > 0:
			content["name"] = innercategory.name
			content["cat_id"] = innercategory.id

			page_number = self.request.GET.get('page')
			paginator = Paginator(innercategory.get_product_list(), 10)
			products = paginator.get_page(page_number)
			content['total_page_number'] = paginator.num_pages
			content['current_number'] = int(page_number) if page_number else 1
			content['total_page'] = paginator.num_pages
			content['current_page'] = self.request.build_absolute_uri("?")[:-1] + "/?page={}".format(int(page_number) if page_number else 1)
			content['next_page'] = self.request.build_absolute_uri("?")[:-1] + "/?page={}".format(int(page_number)+1 if page_number else 2)
			
			for product in products:
				product_list = {}
				product_images = []
				product_list["name"] = product.name
				product_list["id"] = product.id
				product_list["price"] = product.price
				product_list["sell_price"] = product.sell_price
				product_list["is_discounted"] = True if product.discount_percentage > 0 else False
				product_list["discount_percentage"] = product.discount_percentage
				product_images.append({
					"image_url": "{}{}".format(self.request.build_absolute_uri('/')[:-1],product.image.url),
					"color": ""
					})

				for image in product.productimage_set.all():
					product_images.append({
						"image_url": "{}{}".format(self.request.build_absolute_uri('/')[:-1],image.image.url),
						"color": image.color.color if image.color else ""
						})

				product_list["images"] = product_images 
				content["products"].append(product_list)

		return Response(content)





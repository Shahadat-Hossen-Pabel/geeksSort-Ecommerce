from rest_framework.views import APIView
from rest_framework.response import Response
from products.models import Category, Product
# from rest_framework.permissions import IsAuthenticated


class HomeView(APIView):
	def get(self, request, format=None):
		content = {'category':[]}
		for category in Category.objects.all().order_by("?"):
			if category.show_product_by_subcategory:
				for subcategory in category.subcategory_set.all():
					if subcategory.product_count() > 0:
						category_dict = {}
						category_dict["name"] = subcategory.name
						category_dict["id"] = subcategory.name
						category_dict["is_sub_Category"] = True
						category_dict["products"] = []
						for product in subcategory.get_product_list():
							product_list = {}
							product_list["name"] = product.name
							product_list["id"] = product.id
							product_list["price"] = product.price
							product_list["image"] = "{}{}".format(self.request.build_absolute_uri('/')[:-1],product.image.url)
							category_dict["products"].append(product_list)
						content['category'].append(category_dict)

			else:
				if category.product_count() > 0:
					category_dict = {}
					category_dict["name"] = category.name
					category_dict["id"] = category.name
					category_dict["is_sub_Category"] = True
					category_dict["products"] = []
					for product in category.get_product_list():
						product_list = {}
						product_list["name"] = product.name
						product_list["id"] = product.id
						product_list["price"] = product.price
						product_list["image"] = "{}{}".format(self.request.build_absolute_uri('/')[:-1],product.image.url)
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
			content["vendor"] = product.vendor.get_name()
			content["vendor_id"] = product.vendor.id
			content["category"] = product.category.id
			content["category_id"] = product.category.name
			content["short_description"] = product.short_description
			content["description"] = product.description
			content["is_show_size"] = product.is_size()
			content["is_show_color"] = product.is_color()
			content["out_of_stock"] = product.out_of_stock
			content["images"] = []
			content["size"] = product.get_size_list()
			content["color"] = product.get_color_list()
			content["images"].append("{}{}".format(self.request.build_absolute_uri('/')[:-1],product.image.url))
			for img in product.productimage_set.all():
				content["images"].append("{}{}".format(self.request.build_absolute_uri('/')[:-1],img.image.url))
		
		return Response(content)




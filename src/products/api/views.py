from rest_framework.views import APIView
from rest_framework.response import Response
from products.models import Category
# from rest_framework.permissions import IsAuthenticated


class HomeView(APIView):
	def get(self, request, format=None):
		content = {
		    'category':[]
		}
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
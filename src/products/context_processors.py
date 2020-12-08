from .models import Category, SubCategory, ProductCategory

def categories(request):
	return {'categories': Category.objects.all()}
from django.db import models
from vendors.models import Vendor
# Create your models here.


class Category(models.Model):
	name = models.CharField(max_length=200)
	slug = models.SlugField(max_length=200, unique=True, null=True, blank=True)

	def __str__(self):
		return self.name


class SubCategory(models.Model):
	category = models.ForeignKey(Category, on_delete=models.CASCADE)
	name = models.CharField(max_length=200)
	slug = models.SlugField(max_length=200, unique=True, null=True, blank=True)

	def __str__(self):
		return self.name


class ProductCategory(models.Model):
	sub_category = models.ForeignKey(SubCategory, on_delete=models.CASCADE)
	name = models.CharField(max_length=200)
	slug = models.SlugField(max_length=200, unique=True, null=True, blank=True)

	def __str__(self):
		return self.name


class ProductSize(models.Model):
	size = models.CharField(max_length=200)
	def __str__(self):
		return self.size

class ProductColor(models.Model):
	color = models.CharField(max_length=200)
	def __str__(self):
		return self.color


class Product(models.Model):
	vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE)
	name = models.CharField(max_length=250)
	slug = models.SlugField(max_length=250, unique=True, null=True, blank=True)
	price = models.DecimalField(max_digits=19, decimal_places=2)
	quantity = models.PositiveIntegerField(default=1)
	category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE)
	short_description = models.TextField()
	description = models.TextField()
	size = models.ManyToManyField(ProductSize, blank=True)
	color = models.ManyToManyField(ProductColor, blank=True)
	is_show_size = models.BooleanField(default=False)
	is_show_color = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return self.name


class ProductImage(models.Model):
	product = models.ForeignKey(Product, on_delete=models.CASCADE)
	image = models.ImageField(upload_to="product_image")

	def __str__(self):
		return self.product.name


class ProductReview(models.Model):
	product = models.ForeignKey(Product, on_delete=models.CASCADE)
	start = models.CharField(max_length=10)
	comment = models.TextField(null=True, blank=True)

	def __str__(self):
		return self.product.name



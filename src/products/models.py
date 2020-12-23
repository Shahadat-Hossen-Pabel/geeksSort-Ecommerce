from django.db import models
from vendors.models import Vendor
from django.contrib.auth.models import User
from django.utils.text import slugify
from ckeditor_uploader.fields import RichTextUploadingField
# Create your models here.


class Category(models.Model):
	name = models.CharField(max_length=200)
	slug = models.SlugField(max_length=200, unique=True, null=True, blank=True)
	show_product_by_subcategory = models.BooleanField(default=False)

	def __str__(self):
		return self.name

	def product_count(self):
		return Product.objects.filter(category__sub_category__category=self).count()

	def get_product(self):
		product_group = []
		products = Product.objects.filter(category__sub_category__category=self).order_by("?")
		product_group.append(products[:6])
		product_group.append(products[6:12])
		product_group.append(products[12:18])
		return product_group

	def get_product_list(self):
		return Product.objects.filter(category__sub_category__category=self).order_by("?")[:18]


class SubCategory(models.Model):
	category = models.ForeignKey(Category, on_delete=models.CASCADE)
	name = models.CharField(max_length=200)
	slug = models.SlugField(max_length=200, unique=True, null=True, blank=True)

	def __str__(self):
		return "{} - {}".format(self.category.name, self.name)

	def product_count(self):
		return Product.objects.filter(category__sub_category=self).count()


	def get_product(self):
		product_group = []
		products = Product.objects.filter(category__sub_category=self).order_by("?")
		product_group.append(products[:6])
		product_group.append(products[6:12])
		product_group.append(products[12:18])
		return product_group

	def get_product_list(self):
		return Product.objects.filter(category__sub_category=self).order_by("?")[:18]



class ProductCategory(models.Model):
	sub_category = models.ForeignKey(SubCategory, on_delete=models.CASCADE)
	name = models.CharField(max_length=200)
	slug = models.SlugField(max_length=200, unique=True, null=True, blank=True)

	def __str__(self):
		return "{} - {} - {}".format(self.sub_category.category.name,self.sub_category.name ,self.name)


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
	price = models.DecimalField(max_digits=19, decimal_places=2, default=0.00)
	image = models.ImageField(upload_to="product_image")
	category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE)
	short_description = models.TextField()
	description = RichTextUploadingField()
	size = models.ManyToManyField(ProductSize, blank=True)
	color = models.ManyToManyField(ProductColor, blank=True)
	out_of_stock = models.BooleanField(default=False)
	deactivate = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def save(self, *args, **kwargs):
		self.slug = slugify(self.name)
		super().save(*args, **kwargs)


	def __str__(self):
		return self.name

	def is_size(self):
		return True if self.size.count() > 0 else False

	def is_color(self):
		return True if self.color.count() > 0 else False

	def get_releted_products(self):
		return self.category.product_set.exclude(id=self.id).order_by("?")[:6]

	def get_size_list(self):
		return self.size.values_list('size', flat=True)

	def get_color_list(self):
		return self.color.values_list('color', flat=True)

	def total_order(self):
		return self.vendororderproduct_set.count()

	def total_review(self):
		return 0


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


class ProductWishList(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE)
	product = models.ForeignKey(Product, on_delete=models.CASCADE)

	def __str__(self):
		return self.product.name









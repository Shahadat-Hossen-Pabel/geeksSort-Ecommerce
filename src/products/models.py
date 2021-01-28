from django.db import models
from vendors.models import Vendor
from django.contrib.auth.models import User
from django.utils.text import slugify
from PIL import Image
from io import BytesIO
from django.core.files import File
from ckeditor_uploader.fields import RichTextUploadingField
# Create your models here.


class Category(models.Model):
	name = models.CharField(max_length=200)
	slug = models.SlugField(max_length=200, unique=True, null=True, blank=True)
	show_product_by_subcategory = models.BooleanField(default=False)
	express_shipping = models.BooleanField(default=False)

	def __str__(self):
		return self.name

	def product_count(self):
		return Product.objects.filter(category__sub_category__category=self).count()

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

	def get_product_list(self):
		return Product.objects.filter(category__sub_category=self).order_by("?")[:18]


class ProductCategory(models.Model):
	sub_category = models.ForeignKey(SubCategory, on_delete=models.CASCADE)
	name = models.CharField(max_length=200)
	slug = models.SlugField(max_length=200, unique=True, null=True, blank=True)

	def __str__(self):
		return "{} - {} - {}".format(self.sub_category.category.name,self.sub_category.name ,self.name)

	def product_count(self):
		return Product.objects.filter(category=self).count()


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
	discount_percentage = models.PositiveIntegerField(default=0)
	discount_price = models.DecimalField(max_digits=19, decimal_places=2, null=True, blank=True)
	image = models.ImageField(upload_to="product_image")
	image_sm = models.ImageField(upload_to='product_image', null=True, blank=True)
	category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE)
	short_description = models.TextField(null=True, blank=True)
	description = RichTextUploadingField()
	size = models.ManyToManyField(ProductSize, blank=True)
	color = models.ManyToManyField(ProductColor, blank=True)
	stock = models.PositiveIntegerField(default=500)
	

	width  = models.DecimalField(max_digits=19, decimal_places=2, null=True, blank=True) #cm
	height  = models.DecimalField(max_digits=19, decimal_places=2, null=True, blank=True) #cm
	depth = models.DecimalField(max_digits=19, decimal_places=2, null=True, blank=True) #cm
	weight = models.DecimalField(max_digits=19, decimal_places=2, null=True, blank=True) #ib

	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	approved = models.BooleanField(default=False)
	deactivate = models.BooleanField(default=False)
	rejected = models.BooleanField(default=False)

	def __init__(self, *args, **kwargs):
		super(Product, self).__init__(*args, **kwargs)
		self.old_image = self.image

	def get_price(self):
		if self.is_discount_available():
			return self.discount_price
		else:
			return self.price

	def __str__(self):
		return self.name

	def get_sell_price(self):
		price = self.price
		discount_price = self.discount_percentage * self.price / 100
		return price - discount_price

	def is_discount_available(self):
		if self.discount_percentage > 0 and self.price > 0 and self.discount_price:
			return True
		else:
			return False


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


	def image_compression(self,image):
		sm_size = 480, 480
		# new_image_name = image.name.split("/")[-1].split(".")[0]
		new_image_name = slugify(image.name.split(".")[0])

		base_image = Image.open(image)

		fill_color = '#ffffff'
		if base_image.mode in ('RGBA', 'LA'):
			background = Image.new(base_image.mode[:-1], base_image.size, fill_color)
			background.paste(base_image, base_image.split()[-1])
			base_image = background

		im2 = base_image.copy()

		im_lg = BytesIO()
		im_sm = BytesIO()

		base_image.save(im_lg, format="webp", optimize=True, quality=75)

		im2.thumbnail(sm_size)
		im2.save(im_sm, format="webp", quality=85)

		new_name_lg = "{}_l.webp".format(new_image_name)
		new_name_sm = "{}_m.webp".format(new_image_name)

		base_img = File(im_lg, name=new_name_lg)
		sm_image = File(im_sm, name=new_name_sm)

		return base_img, sm_image

	def save(self, *args, **kwargs):
		self.slug = slugify(self.name)
		if self.discount_percentage > 0 and self.price > 0:
			self.discount_price = self.get_sell_price()

		if not self.pk:
			base_img, sm_image = self.image_compression(self.image)
			self.image = base_img
			self.image_sm = sm_image
		else:
			if not self.old_image == self.image:
				base_img, sm_image = self.image_compression(self.image)
				self.image = base_img
				self.image_sm = sm_image
			else:
				print("yesss same")

		super().save(*args, **kwargs)


class ProductCommissionPercentage(models.Model):
	product = models.OneToOneField(Product, on_delete=models.CASCADE)
	commission = models.DecimalField(max_digits=19, decimal_places=2, default=2.00)

	def __str__(self):
		return self.product.name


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









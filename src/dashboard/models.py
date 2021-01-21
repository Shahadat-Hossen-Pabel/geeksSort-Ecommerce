from django.db import models
from products.models import Category
# Create your models here.

class SiteLogoAndTitle(models.Model):
	logo = models.ImageField(upload_to="logo", null=True, blank=True)
	title = models.CharField(max_length=200)

	def __str__(self):
		return str(self.title)


class FreeShippingSettings(models.Model):
	amount = models.DecimalField(max_digits=19, decimal_places=2, default=49.00)
	shipping_name = models.CharField(max_length=200, default="Express shipping")
	delivery_time = models.CharField(max_length=200, default="8 - 10 days")
	zipcodes = models.TextField(null=True, blank=True)
	apply_for_all = models.BooleanField(default=False)

	def __str__(self):
		return str(self.amount)

class GlossaryShippingArea(models.Model):
	zipcodes = models.TextField()

	def __str__(self):
		return self.zipcodes

class ProductSlider(models.Model):
	title = models.CharField(max_length=250)
	description = models.TextField(null=True, blank=True)
	button_name = models.CharField(max_length=250, null=True, blank=True, default='Shop Now')
	button_link = models.URLField(max_length=250, null=True, blank=True)
	image = models.ImageField(upload_to="slider_image", null=True, blank=True)
	show_button = models.BooleanField(default=True)
	show_slider = models.BooleanField(default=True)

	def __str__(self):
		return self.title



AMOUNT_CHOICES = (
	("Percentage", "Percentage"),
	("Money", "Money")
)

class CouponCode(models.Model):
	coupon_code = models.CharField(max_length=250, unique=True)
	coupon_amount = models.DecimalField(max_digits=19, decimal_places=2, default=0)
	coupon_amount_in = models.CharField(max_length=250, choices=AMOUNT_CHOICES, default="Percentage")
	cupon_for = models.ManyToManyField(Category, blank=True)
	all_applicable = models.BooleanField(default=True)
	deactivate = models.BooleanField(default=False)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return self.coupon_code

	def get_status(self):
		return "Deactivate" if self.deactivate else "Active"

	def get_total_used(self):
		return "0"

	def get_cupon_for(self):
		if self.cupon_for and self.all_applicable:
			return "Any Products"
		elif self.cupon_for and not self.all_applicable:
			return self.cupon_for
		else:
			return "Any Products"




from django.db import models

# Create your models here.


class FreeShippingSettings(models.Model):
	amount = models.DecimalField(max_digits=19, decimal_places=2, default=49.00)
	shipping_name = models.CharField(max_length=200, default="Express shipping")
	delivery_time = models.CharField(max_length=200, default="8 - 10 days")
	zipcodes = models.TextField(null=True, blank=True)
	apply_for_all = models.BooleanField(default=False)

	def __str__(self):
		return str(self.amount)

class GlossaryShippingSettings(models.Model):
	zipcodes = models.TextField()

	def __str__(self):
		return self.zipcodes

class ProductSlider(models.Model):
	title = models.CharField(max_length=250)
	description = models.TextField(null=True, blank=True)
	button_name = models.CharField(max_length=250, null=True, blank=True, default='Shop Now')
	button_link = models.URLField(max_length=250, null=True, blank=True)
	image = models.ImageField(upload_to="slider_image")
	hide_button = models.BooleanField(default=False)
	hide_slider = models.BooleanField(default=False)

	def __str__(self):
		return self.title
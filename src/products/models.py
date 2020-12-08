from django.db import models

# Create your models here.


class Category(models.Model):
	name = models.CharField(max_length=200)

	def __str__(self):
		return self.name


class SubCategory(models.Model):
	category = models.ForeignKey(Category, on_delete=models.CASCADE)
	name = models.CharField(max_length=200)

	def __str__(self):
		return self.name


class ProductCategory(models.Model):
	sub_category = models.ForeignKey(SubCategory, on_delete=models.CASCADE)
	name = models.CharField(max_length=200)

	def __str__(self):
		return self.name


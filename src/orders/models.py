from django.db import models
from products.models import Product
from django.contrib.auth.models import User
# Create your models here.

CART_STATUS = (
	("pending","pending"),
	("ordered","ordered"),
)

ORDER_STATUS = (
	("pending","pending"),
	("confirm","confirm"),
	("shipment","shipment"),
	("delivered","delivered"),
	("cancel","cancel"),
)


class Cart(models.Model):
	user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
	status = models.CharField(max_length=200, choices=CART_STATUS, default='pending')
	cart_date_time = models.DateTimeField(auto_now_add=True)
	cart_total = models.DecimalField(max_digits=19, decimal_places=2, default=0)

	def __str__(self):
		return str(self.id)

	def cart_total_anount(self):
		return self.cartproduct_set.aggregate(
			total=models.Sum(models.F('product_price') * models.F('quantity'), output_field=models.FloatField()))['total']


class CartProduct(models.Model):
	cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
	product = models.ForeignKey(Product, on_delete=models.CASCADE)
	product_price = models.DecimalField(max_digits=19, decimal_places=2)
	quantity = models.PositiveIntegerField()
	color = models.CharField(max_length=200, null=True, blank=True)
	size = models.CharField(max_length=200, null=True, blank=True)

	def __str__(self):
		return str(self.id)

	def get_price(self):
		return self.quantity * self.product_price


class Order(models.Model):
	id_no = models.CharField(max_length=200, unique=True)
	cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
	order_status = models.CharField(max_length=200, choices=ORDER_STATUS, default='pending')
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return str(self.id)











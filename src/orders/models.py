from django.db import models
from products.models import Product
from django.contrib.auth.models import User
from vendors.models import STATE_LIST_CHOICES, COUNTRY_CHOICES, Vendor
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

	def cart_subtotal_amount(self):
		return self.cartproduct_set.aggregate(
			total=models.Sum(models.F('product_price') * models.F('quantity'), output_field=models.FloatField()))['total']

	def cart_total_qty(self):
		return self.cartproduct_set.aggregate(
			qty=models.Sum(models.F('quantity'), output_field=models.IntegerField()))['qty']

	def get_tax_total(self):
		return self.cart_subtotal_amount() * 8.87 / 100

	def get_delivery_total(self):
		return 50.0

	def get_cart_total(self):
		return self.cart_subtotal_amount() + self.get_tax_total()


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
	user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
	created_at = models.DateTimeField(auto_now_add=True)
	is_paid = models.BooleanField(default=False)

	def __str__(self):
		return str(self.id)

	def payment_status(self):
		if self.is_paid:
			return "Paid"
		else:
			return "Unpaid"

	def order_subtotal_amount(self):
		total = 0.0
		for order in self.vendororder_set.all():
			total = total + order.vendororderproduct_set.aggregate(
				total=models.Sum(models.F('product_price') * models.F('quantity'), output_field=models.FloatField()))['total']

		return total

	def order_total_qty(self):
		total = 0
		for order in self.vendororder_set.all():
			total = total + order.vendororderproduct_set.aggregate(
			qty=models.Sum(models.F('quantity'), output_field=models.IntegerField()))['qty']

		return total

	def get_tax_total(self):
		return self.order_subtotal_amount() * 8.87 / 100

	def get_delivery_total(self):
		return 50.0

	def get_order_total(self):
		return self.order_subtotal_amount() + self.get_tax_total()
		

class VendorOrder(models.Model):
	main_order = models.ForeignKey(Order, on_delete=models.CASCADE)
	vendor = models.ForeignKey(Vendor, on_delete=models.CASCADE)
	is_complete = models.BooleanField(default=False)

	def __str__(self):
		return str(self.id)

	def order_subtotal_amount(self):
		try:
			return self.vendororderproduct_set.aggregate(
			total=models.Sum(models.F('product_price') * models.F('quantity'), output_field=models.FloatField()))['total']
		except Exception as e:
			return 0

	def order_total_qty(self):
		return self.vendororderproduct_set.aggregate(
			qty=models.Sum(models.F('quantity'), output_field=models.IntegerField()))['qty']

	def get_tax_total(self):
		try:
			return self.order_subtotal_amount() * 8.87 / 100
		except Exception as e:
			return 0

	def get_delivery_total(self):
		return 50.0

	def get_order_total(self):
		try:
			return self.order_subtotal_amount() + self.get_tax_total() + self.get_delivery_total()
		except Exception as e:
			return 0


class VendorOrderProduct(models.Model):
	vendor_order = models.ForeignKey(VendorOrder, on_delete=models.CASCADE)
	product = models.ForeignKey(Product, on_delete=models.CASCADE)
	product_price = models.DecimalField(max_digits=19, decimal_places=2)
	quantity = models.PositiveIntegerField()
	color = models.CharField(max_length=200, null=True, blank=True)
	size = models.CharField(max_length=200, null=True, blank=True)
	delivery_status = models.CharField(max_length=200, choices=ORDER_STATUS, default='pending')

	def __str__(self):
		return str(self.id)

	def get_price(self):
		return self.quantity * self.product_price

class OrderDeliveryMethod(models.Model):
	order = models.OneToOneField(Order, on_delete=models.CASCADE)
	shipping_method = models.CharField(max_length=200)
	delivery_time = models.CharField(max_length=200)
	handling_fee = models.DecimalField(max_digits=19, decimal_places=2)

	def __str__(self):
		return str(self.order.id_no)

class OrderDeliveryInfo(models.Model):
	order = models.OneToOneField(Order, on_delete=models.CASCADE)
	address = models.TextField()
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return str(self.order.id_no)


class DeliveryAddress(models.Model):
	user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
	first_name = models.CharField(max_length=200)
	last_name = models.CharField(max_length=200)
	email = models.EmailField()
	phone = models.CharField(max_length=200)
	country = models.CharField(max_length=200, choices=COUNTRY_CHOICES, default="United States")
	state = models.CharField(max_length=200, choices=STATE_LIST_CHOICES)
	city = models.CharField(max_length=200)
	address = models.TextField()
	zipcode = models.CharField(max_length=200)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return "{} {}".format(self.first_name, self.last_name)

	def get_name(self):
		return "{} {}".format(self.first_name, self.first_name)




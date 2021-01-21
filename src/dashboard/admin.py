from django.contrib import admin

from .models import FreeShippingSettings, GlossaryShippingArea, ProductSlider, CouponCode

# Register your models here.


admin.site.register(FreeShippingSettings)
admin.site.register(GlossaryShippingArea)
admin.site.register(ProductSlider)
admin.site.register(CouponCode)
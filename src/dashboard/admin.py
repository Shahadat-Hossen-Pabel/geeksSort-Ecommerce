from django.contrib import admin

from .models import FreeShippingSettings, GlossaryShippingSettings, ProductSlider

# Register your models here.


admin.site.register(FreeShippingSettings)
admin.site.register(GlossaryShippingSettings)
admin.site.register(ProductSlider)
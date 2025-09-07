from django.contrib import admin
from .models import Product  # Your model

class ProductAdmin(admin.ModelAdmin):  # Correct parent class
    list_display = ('product_name', 'price', 'stock', 'category', 'is_available', 'created_date', 'modified_date')
    prepopulated_fields = {'slug': ('product_name',)}
    list_editable = ('price', 'stock', 'is_available')

admin.site.register(Product, ProductAdmin)  # Correct registration

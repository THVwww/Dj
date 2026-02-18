from django.contrib import admin
from .models import Category, Brand, Product

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']

@admin.register(Brand)
class BrandAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'price', 'quantity', 'category', 'brand', 'image_preview']
    search_fields = ['name']
    list_filter = ['category', 'brand']
    
    def image_preview(self, obj):
        if obj.image:
            return "✓ Есть"
        return "✗ Нет"
    image_preview.short_description = "Фото"
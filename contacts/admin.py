from django.contrib import admin
from .models import Category, Contact

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'created_at')

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'phone', 'category', 'created_at')
    list_filter = ('category',)
    search_fields = ('full_name', 'phone')
from rest_framework import serializers
from .models import Contact, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class ContactSerializer(serializers.ModelSerializer):
    category_name = serializers.ReadOnlyField(source='category.name') # Kategoriyani nomi bilan ko'rish uchun

    class Meta:
        model = Contact
        fields = [
            'id', 'full_name', 'phone', 'email', 
            'image', 'category', 'category_name', 
            'address', 'notes', 'created_at'
        ]
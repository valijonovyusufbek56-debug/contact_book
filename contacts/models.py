from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Kategoriya nomi")
    created_at = models.DateTimeField(auto_now_add=True)

    def __clstr__(self):
        return self.name

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"


class Contact(models.Model):
    full_name = models.CharField(max_length=255, verbose_name="Ism va Familiya")
    phone = models.CharField(max_length=20, verbose_name="Telefon raqami")
    email = models.EmailField(blank=True, null=True, verbose_name="Email")
    image = models.ImageField(upload_to='contacts/', blank=True, null=True, verbose_name="Rasm")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='contacts', verbose_name="Kategoriya")
    address = models.TextField(blank=True, null=True, verbose_name="Manzil")
    notes = models.TextField(blank=True, null=True, verbose_name="Izoh")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = "Kontakt"
        verbose_name_plural = "Kontaktlar"
        ordering = ['-created_at'] # Yangi qo'shilganlar tepada turadi
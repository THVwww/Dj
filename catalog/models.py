from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Категория")
    
    def __str__(self):
        return self.name

class Brand(models.Model):
    name = models.CharField(max_length=100, verbose_name="Бренд")
    
    def __str__(self):
        return self.name

class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="Наименование")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, verbose_name="Бренд")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    size = models.IntegerField(verbose_name="Размер")
    material = models.CharField(max_length=100, verbose_name="Материал")
    quantity = models.IntegerField(verbose_name="Остаток", default=0)
    image = models.ImageField(upload_to='products/', null=True, blank=True, verbose_name="Изображение")  # ← Добавить
    
    def __str__(self):
        return f"{self.name} ({self.size})"
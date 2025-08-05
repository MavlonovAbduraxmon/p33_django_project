from django.db import models
from django.db.models import Model, FloatField, ForeignKey, CASCADE, ImageField
from django.db.models.fields import TextField


# Create your models here.


class Category(Model):
    name = models.CharField(max_length=255)

    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"

    def __str__(self):
        return self.name


class Product(Model):
    name = models.CharField(max_length=255)
    price = FloatField()
    image = ImageField(upload_to='products/', null=True, blank=True)
    description = TextField()
    category = ForeignKey("apps.Category", CASCADE)

    def __str__(self):
        return self.name
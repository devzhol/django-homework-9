from django.db import models


class Product(models.Model):
    CATEGORY_CHOICES = [
        ('phone', 'Телефон'),
        ('laptop', 'Ноутбук'),
        ('tablet', 'Планшет'),
    ]

    name = models.CharField(max_length=100)
    price = models.IntegerField()
    category = models.CharField(
        max_length=20,
        choices=CATEGORY_CHOICES
    )

    def __str__(self):
        return f'{self.name} - {self.category}'
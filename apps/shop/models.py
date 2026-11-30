from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()

class Product(models.Model):
    product_name = models.CharField(max_length = 200, verbose_name = 'Товар:')
    text = models.TextField(verbose_name = 'описание')
    price = models.DecimalField(max_digits = 10, decimal_places = 2)
    created_at = models.DateTimeField(auto_now_add = True)
    author = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='products'
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'товар' 
        verbose_name_plural = 'товары'
        db_table = 'blog_products'

    def __str__(self):
        return self.product_name
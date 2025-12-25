from django.db import models

# Create your models here.
class ProductModel(models.Model):
    """Models pro product."""

    name = models.CharField(max_length=255, blank=False, null=False, default='Sem Nome')
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    created_in = models.DateTimeField(auto_now=True)
    updated_in = models.DateTimeField(null=True, blank=True)
    active = models.BooleanField(default=True)


    def __str__(self):
        return self.name
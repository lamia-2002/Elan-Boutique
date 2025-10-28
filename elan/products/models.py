from django.db import models

# Create your models here.

class ProductDetailModel(models.Model):
    title = models.CharField(
        max_length=100,
        db_column="TITLE"
    )
    description = models.TextField()
    mrp_price = models.DecimalField(max_digits=10, decimal_places=2)
    is_active = models.BooleanField(default=True)


class ProductVariantModel(models.Model):
    SIZE_CHOICES = [
        ('S', 'Small'),
        ('M', 'Medium'),
        ('L', 'Large'),
        ('XL', 'XL'),
        ('XXL', 'XXL'),
        ('XXXL', 'XXXL'),
    ] 
    STATUS_CHOICES = [
        ('in_stock', 'In Stock'),
        ('out_of_stock', 'Out of Stock'),
    ]
    product = models.ForeignKey(
        ProductDetailModel,
        on_delete=models.CASCADE,
        related_name='ProductVariantModel_product'
    )
    size = models.CharField(
        choices=SIZE_CHOICES,
        max_length=100
    )
    stock_qty = models.PositiveIntegerField(default=0)
    status = models.CharField(choices=STATUS_CHOICES,max_length=50)

    class Meta:
        unique_together =("product",'size')

class ProductImagesModel(models.Model):
    product = models.ForeignKey(
        ProductDetailModel,
        on_delete=models.CASCADE,
        related_name='ProductImagesModel_product'
    )
    image = models.ImageField(upload_to='product_images/')
    is_primary = models.BooleanField(default=False)
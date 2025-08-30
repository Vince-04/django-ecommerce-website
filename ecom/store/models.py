from django.db import models
from django.contrib.auth.models import User
import datetime

class Category (models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Customer (models.Model):
    user = models.OneToOneField(User, null=True, blank=True, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    phone = models.CharField(max_length=15, blank=True, null=True)
    email = models.EmailField(unique=True, max_length=100)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class Product (models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(default=0.00, max_digits=6, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, default=1)
    description = models.CharField(max_length=200, blank=True, null=True, default="")
    image = models.ImageField(upload_to='uploads/product/', blank=True, null=True)

    def __str__(self):
        return self.name

class Order (models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    address = models.CharField(max_length=200, blank=True, null=True, default="")
    phone = models.CharField(max_length=11, blank=True, null=True, default="")
    date = models.DateField(default=datetime.datetime.today)
    status = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.product.name} - {self.customer.first_name}"
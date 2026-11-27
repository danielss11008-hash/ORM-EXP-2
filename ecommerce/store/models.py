from django.db import models # type: ignore
from django.contrib import admin # type: ignore

class Ecom_DB(models.Model):
    Product_name = models.CharField(max_length=20)
    S_no = models.IntegerField (primary_key=True)
    Product_type = models.CharField(max_length=20)
    Price = models.CharField(max_length=20)
    Year = models.IntegerField()

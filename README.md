# Ex02 Django ORM Web Application
## Date: 26/10/2026

## AIM
To develop a Django Application to store and retrieve data from a E-Commerce Website Database for Amazon or Flipkart using Object Relational Mapping(ORM).


## ENTITY RELATIONSHIP DIAGRAM



## DESIGN STEPS

### STEP 1:
Clone the problem from GitHub

### STEP 2:
Create a new app in Django project

### STEP 3:
Enter the code for admin.py and models.py

### STEP 4:
Execute Django admin and create details for 10 books

## PROGRAM

### models.py
```python
from django.db import models # type: ignore
from django.contrib import admin # type: ignore

class Ecom_DB(models.Model):
    Product_name = models.CharField(max_length=20)
    S_no = models.IntegerField (primary_key=True)
    Product_type = models.CharField(max_length=20)
    Price = models.CharField(max_length=20)
    Year = models.IntegerField()
```

### admin.py
```python
from django.contrib import admin # type: ignore
from .models import Ecom_DB

class Ecom_DBAdmin(admin.ModelAdmin):
    list_display=["Product_name","S_no","Product_type","Price","Year"]

admin.site.register(Ecom_DB, Ecom_DBAdmin)
```

## OUTPUT

Include the screenshot of your admin page.

![Server Output](server_output.png)

![Admin Page Output](admin_output.png)


## RESULT
Thus the program for creating E-commerce website database using ORM hass been executed successfully

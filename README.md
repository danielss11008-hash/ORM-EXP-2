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

admins.py:
from django.contrib import admin # type: ignore
from .models import Ecom_DB

class Ecom_DBAdmin(admin.ModelAdmin):
    list_display=["Product_name","S_no","Product_type","Price","Year"]

admin.site.register(Ecom_DB, Ecom_DBAdmin)

models.py:
from django.db import models # type: ignore
from django.contrib import admin # type: ignore

class Ecom_DB(models.Model):
    Product_name = models.CharField(max_length=20)
    S_no = models.IntegerField (primary_key=True)
    Product_type = models.CharField(max_length=20)
    Price = models.CharField(max_length=20)
    Year = models.IntegerField()

~~~





## OUTPUT

<img width="731" height="416" alt="Screenshot 2026-11-27 080530" src="https://github.com/user-attachments/assets/13230c39-da83-40a6-966c-c7cfeda06648" />

<img width="848" height="405" alt="Screenshot 2026-11-27 080513" src="https://github.com/user-attachments/assets/f202a315-b2c1-44aa-9659-7210a22888c6" />


Include the screenshot of your admin page.


## RESULT
Thus the program for creating E-commerce website database using ORM hass been executed successfully

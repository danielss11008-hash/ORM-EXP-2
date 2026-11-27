from django.contrib import admin # type: ignore
from .models import Ecom_DB

class Ecom_DBAdmin(admin.ModelAdmin):
    list_display=["Product_name","S_no","Product_type","Price","Year"]

admin.site.register(Ecom_DB, Ecom_DBAdmin)
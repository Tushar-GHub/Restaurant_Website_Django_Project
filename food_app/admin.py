from django.contrib import admin
from .models import FoodCategories,FoodItem
# Register your models here.

admin.site.register(FoodCategories)

admin.site.register(FoodItem)


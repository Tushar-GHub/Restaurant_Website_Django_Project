from django.db import models

# Create your models here.
class FoodCategories(models.Model):
    category_name = models.CharField(max_length=100,unique=True)
    category_image = models.ImageField(upload_to='food_category_images',max_length=250,blank=True,null=True)

    class Meta:
        db_table = 'FoodCategories'
        verbose_name = 'FoodCategories'

    def __str__(self):  
        return self.category_name
    

class FoodItem(models.Model):
    category = models.ForeignKey(FoodCategories, on_delete=models.CASCADE,related_name='food_item')
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=6,decimal_places=2)
    is_veg = models.BooleanField(default=True)
    image = models.ImageField(upload_to='food_item_images/',max_length=250,blank=True,null=True)

    class Meta:
        db_table = 'FoodItem'
        verbose_name = 'FoodItem'

    def __str__(self):
        return self.name
    
    
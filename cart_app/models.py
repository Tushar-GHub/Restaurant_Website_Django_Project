from django.db import models
from auth_app.models import CustomUserModel
from food_app.models import FoodItem

# Create your models here.
class CartModel(models.Model):
    user = models.OneToOneField(CustomUserModel, on_delete=models.CASCADE, related_name='cart', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.email
    
    class Meta:
        db_table = 'Cart'
        verbose_name = 'Cart'

class CartItemsModel(models.Model): 
    cart = models.ForeignKey(CartModel, on_delete=models.CASCADE, related_name='cartitems')
    food_item = models.ForeignKey(FoodItem, on_delete=models.CASCADE, related_name='fooditem')
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return self.food_item.name
    
    class Meta:
        db_table = 'CartItem'
        verbose_name = 'CartItem'

    # def merge_quantity(self, quantity):
    #     current_quantity = self.quantity
    #     new_quantity = current_quantity + quantity
    #     self.quantity = new_quantity
    #     self.save()

from django.db import models
from auth_app.models import CustomUserModel
from food_app.models import FoodItem

class Order(models.Model):
    user = models.ForeignKey(CustomUserModel,on_delete=models.CASCADE)
    amount= models.DecimalField(max_digits=8,decimal_places=2)

    status_choices = {"success": "SUCCESS",
                      "failure": "FAILURE",
                      "pending": "PENDING"}
    status = models.CharField(max_length=10,choices=status_choices,default="pending")

    provider_order_id = models.CharField(max_length=40,null=False,blank=False)
    payment_id = models.CharField(max_length=36,null=False,blank=False)
    signature_id = models.CharField(max_length=128, null=False, blank=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "Orders"
        verbose_name = "Orders"

    def __str__(self):
        return self.user.email

class OrderItems(models.Model):
    order = models.ForeignKey(Order,on_delete=models.CASCADE,related_name="orderitems")
    food_item = models.ForeignKey(FoodItem,on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()

    class Meta:
        db_table = "OrderItems"
        verbose_name = "OrderItems"

    def __str__(self):
        return self.food_item.name

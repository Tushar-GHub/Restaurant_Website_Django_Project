from .models import CartModel,CartItemsModel
from food_app.models import FoodItem

def add_item_to_cart(request, food_item, quantity):
    cart, _ = CartModel.objects.get_or_create(user=request.user)
    
    cart_item, created = CartItemsModel.objects.get_or_create(cart=cart,food_item=food_item)

    if not created:
        cart_item.quantity += quantity
    else:
        cart_item.quantity = quantity

    cart_item.save()

def calculate_total_fooditem_price(request, cart_items, quantity):
    for item in cart_items:
        price = cart_items.food_item.price
        quantity = quantity
        total_item_price = price * quantity

    

    
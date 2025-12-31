from .sessionutils import get_session_cart, clear_session_cart
from .models import CartModel,CartItemsModel
from food_app.models import FoodItem

def merge_session_cart_to_db(request):
    '''
    This function takes cart data from session 
    and puts it into database when the user logs in
    '''
    if not request.user.is_authenticated:
        return 
    
    session_cart_data = get_session_cart(request)
    if not session_cart_data:
        return 

    if session_cart_data:
        for item_id,quantity in session_cart_data.items():

            cart, _ = CartModel.objects.get_or_create(user=request.user)
            cart_item, created = CartItemsModel.objects.get_or_create(cart=cart,
                                        food_item_id=int(item_id))
            if not created:
                cart_item.quantity += quantity
            else:
                cart_item.quantity = quantity

            cart_item.save

    clear_session_cart(request)



            # print(item_id,'----------')
            # try:
            #     cart_item = CartItemsModel.objects.get(cart=cart,
            #                             food_item=int(item_id))
            #     print(cart_item,'--------')
            #     if cart_item:
            #         cart_item.merge_quantity(quantity)
            # except: 
            #     cart_item = CartItemsModel.objects.create(cart=cart,
            #                             food_item=int(item_id),
            #                             quantity=quantity)

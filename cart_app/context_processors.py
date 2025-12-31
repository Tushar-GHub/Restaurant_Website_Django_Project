from .models import CartModel

def cart_count(request):
        if request.user.is_authenticated:
            try:
                cart = CartModel.objects.select_related().get(user=request.user)
                cart_items = cart.cartitems.all()
                num_items = len(cart_items)

            except CartModel.DoesNotExist:
                num_items = 0
            request.cart_items_num = num_items

        else:
            # Handle session-based cart for anonymous users
            cart = request.session.get('cart', {})
            num_items = sum(item['quantity'] for item in cart.values())
            request.cart_items_num = num_items
        # return {'cart_item_count': num_items}

def show_cart_count(request):
     cart_items_count = getattr(request, "cart_items_num", 0)
     return {'cart_item_count': cart_items_count}
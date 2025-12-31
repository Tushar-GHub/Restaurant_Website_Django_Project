# CART_SESSION_ID is not a preexisting key in request.session dict object
# but it is declared here to make another dict inside request.session dict
# which will store all information related to the anonymous user cart_info
   
CART_SESSION_ID = 'cart'


def get_session_cart(request):
    '''
    checks for CART_SESSION_ID in request.session dict object
    , if not found creates an empty dictionary.

    Like ->  request.session = {...,'cart': {},.....}
    '''
    return request.session.get(CART_SESSION_ID, {})

def add_item_to_session_cart(request,food_item_id, quantity):
    '''
    if the user surfs the food website and decides to add_item to cart
    this function will check for any prexisting cart or create a new one
    . Then a key named 'food_item_id' will be created in 'cart' dict. Note about 
    sessions: Sessions always store keys as str and don't accept numeric values
    '''
    cart = get_session_cart(request)
    food_item_id = str(food_item_id)
    # {'food_item_id':'qunatity'}
    # {'1':3}
    cart[food_item_id] = cart.get(food_item_id, 0) + quantity
    request.session[CART_SESSION_ID] = cart
    # print(request.session[CART_SESSION_ID],'--------------------THE CARTTTTTTTT')
    request.session.modified = True 

def clear_session_cart(request):
    # cart = get_session_cart(request)

    # if cart:                        # Can be better, although this will work
    #     del cart
    if CART_SESSION_ID:
        del request.session[CART_SESSION_ID]
    request.session.modified = True
        
def remove_session_cart_item(request):
    cart = get_session_cart(request)
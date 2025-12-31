from .cart_merge import merge_session_cart_to_db
from .context_processors import cart_count


class CartMergeMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        
        if request.user.is_authenticated:
            merge_session_cart_to_db(request)
            cart_count(request)

        response = self.get_response(request)

        return response
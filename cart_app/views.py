from django.http import HttpResponse
from django.shortcuts import render,redirect
from django.template.loader import render_to_string
from django.views import View
from cart_app import sessionutils
from .models import CartModel, CartItemsModel
from food_app.models import FoodItem
from .sessionutils import *
from .utils import add_item_to_cart
from math import ceil


class GetCartView(View):
    def get(self, request):
        if request.user.is_authenticated:
            cart_info = CartModel.objects.select_related().get(user=request.user)
            print(cart_info.cartitems.all(),'###############################')
            cartitems_queryset = cart_info.cartitems.all()

            total_price = 0
            for i in cartitems_queryset:
                total_price = ceil(total_price + (i.food_item.price * i.quantity))

            return render(request, "cart_app/cart.html", {'cart_items': cartitems_queryset,
                                                         'total_price': total_price})
        else:
            print('======================================================')
            print("User is not authenticated")
            cart_info = get_session_cart(request) 
            print('Session Cart Items from GetCartView: ',cart_info.items())

            cart_item = []
            total_price = 0
            for food_id, quantity in cart_info.items():
                food_item = FoodItem.objects.get(id=food_id)
                total_price = ceil(total_price + (food_item.price * quantity) )
                abc = {food_item: quantity}
                cart_item.append(abc)

            print(cart_item,'CartItems')
            print("========================================================")
            return render(request, "cart_app/cart.html",{'cart_items':cart_item,
                                                         'total_price':total_price})
            

class AddToCartView(View):
    def post(self, request, id):
        print(dir(request))
        if request.headers.get("HX-Request"): 
            food_item = FoodItem.objects.get(id=id)
            if request.user.is_authenticated:
                add_item_to_cart(request, food_item, quantity=1)
            else:
                add_item_to_session_cart(request, food_item.id, quantity=1)
            # return render(request, "food_app/add_success.html", {'id':food_item.id})
            add_success_render = render(request, "food_app/add_success.html", {'id': food_item.id})
            header_render = render(request, "base_templates/header.html")

            return HttpResponse(f"{add_success_render.content.decode()}{header_render.content.decode()}")


class RemoveItemView(View):
    def post(self, request, id):
        if request.user.is_authenticated:
            cart_item = CartItemsModel.objects.filter(id=id)
            print(cart_item)
            cart_item.delete()
        else:
            cart = get_session_cart(request)
            food_id = str(id)
            cart.pop(food_id)
            request.session.modified = True 
            print(cart,"********************cart from Remove Item View")
        return redirect('cart')
    

class IncreaseQuantityView(View):
    def post(self, request, id):
        if request.user.is_authenticated:
            cart_item = CartItemsModel.objects.get(id=id)

            current_quantity = cart_item.quantity
            current_quantity += 1

            cart_item.quantity = current_quantity
            cart_item.save()
        else:
            cart = get_session_cart(request)
            food_id = str(id)
            cart[food_id] += 1
            request.session.modified = True 
        return redirect('cart')
    

class DecreaseQuantityView(View):
    def post(self, request, id):
        if request.user.is_authenticated:
            cart_item = CartItemsModel.objects.get(id=id)
            # print(cart_item.food_item.name)
            if cart_item.quantity == 1:
                cart_item = CartItemsModel.objects.filter(id=id)
                print(cart_item.delete())
                
            else:
                current_quantity = cart_item.quantity
                current_quantity -= 1

                cart_item.quantity = current_quantity
                cart_item.save()  
        else:
            cart = get_session_cart(request)
            food_id = str(id)

            if cart[food_id] == 1:
                cart.pop(food_id)
            else:
                cart[food_id] -= 1

            request.session.modified = True
        return redirect('cart')



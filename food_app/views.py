from django.shortcuts import render, redirect
from django.views import View
from .models import FoodCategories,FoodItem
from cart_app.models import CartItemsModel
from django.db.models import Q
# Create your views here.


class CategoriesView(View):
    def get(self, request):
        food_categories = FoodCategories.objects.all()

        return render(request, "food_app/food_categories.html",
                            {'food_category':food_categories}
                        )


class MenuView(View):
    def get(self, request, id):
        food_items = FoodItem.objects.filter(category_id=id)

        if request.user.is_authenticated:
            cart_items = CartItemsModel.objects.filter(cart__user=request.user)

            item_list = []
            print(food_items)

            for item in cart_items:
                data = FoodItem.objects.get(id=item.food_item.id)
                item_list.append(data)
            print(item_list)

            # if price and not veg_or_not:
            #     food_item = FoodItem.objects.filter(category_id=id,price=price)
            # if veg_or_not and not price:
            #     food_item = FoodItem.objects.filter(category_id=id,is_veg=veg_or_not)    
            # if not price or not veg_or_not:
            #     food_item = FoodItem.objects.filter(category_id=id)
            # if price and veg_or_not:
            #     food_item = FoodItem.objects.filter(category_id=id,price=price,is_veg=veg_or_not)

            return render(request, "food_app/food_menu.html",
                            {'food_items':food_items,
                             'cartitems':item_list}
                        )
        return render(request, "food_app/food_menu.html",
                            {'food_items':food_items}
                        )


class RemoveFoodItemView(View):
    def post(self, request, id):
        cart_item = CartItemsModel.objects.filter(food_item_id=id)
        item_id = cart_item.food_item_id
        if cart_item:
            cart_item.delete()
        
        return render(request, "food_app/add_to_cart.html",{'id': item_id})


class SearchView(View):
    def get(self, request):
        search = request.GET.get('search')
        search_result = FoodItem.objects.select_related().filter(
                                        Q(name__icontains=search) |
                                        Q(category__category_name__icontains=search)
                                    )
        return render(request, 'food_app/search.html',{'search':search_result})


class FilterView(View):
    def get(self, request):
        category_filter = request.GET.get('category-name')
        veg_or_not_filter = request.GET.get('veg-or-not')

        if not veg_or_not_filter:
            food_items = FoodItem.objects.select_related().all()

        if category_filter or veg_or_not_filter:
            food_items = FoodItem.objects.select_related().filter(
                                                    category__category_name=category_filter,
                                                    is_veg=veg_or_not_filter)
        
        return render(request, "food_menu.html",{'food_items': food_items})
    
    
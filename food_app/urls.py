from django.urls import path
from food_app import views
from cart_app.views import AddToCartView

urlpatterns = [ 
    # FOOD_APP Urls
    path('category/',views.CategoriesView.as_view(),name='category'),
    path('menu/<int:id>',views.MenuView.as_view(),name='menu'),
    path('search/',views.SearchView.as_view(),name='search'),
    path('add-item/<int:id>',AddToCartView.as_view(),name="addItems"),
    path('remove-fooditem/<int:id>',views.RemoveFoodItemView.as_view(),name="removeFoodItem")
]


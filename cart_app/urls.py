from django.urls import path
from cart_app import views

urlpatterns = [
    path('',views.GetCartView.as_view(),name="cart"),
    # path('add-item/',views.AddToCartView.as_view(),name="addItems"),
    path('remove-item/<int:id>',views.RemoveItemView.as_view(),name="remove"),
    path('inc-quantity/<int:id>',views.IncreaseQuantityView.as_view(),name="increase"),
    path('dec-quantity/<int:id>',views.DecreaseQuantityView.as_view(),name="decrease")
]
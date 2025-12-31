from django.urls import path
from payments_app import views

urlpatterns =[
    path('payment/',views.create_order_view,name="payment"),
    path('success/',views.payment_success_view,name="success"),
    path('orders/',views.display_order_view,name="orders")
]
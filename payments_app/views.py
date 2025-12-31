from django.shortcuts import render ,redirect
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from django.core.paginator import Paginator
from .models import Order, OrderItems
from cart_app.models import CartModel,CartItemsModel
import razorpay
from math import ceil
import json


client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID,settings.RAZORPAY_KEY_SECRET))

def create_order_view(request):
    if request.method=="POST":
        # cart_info = CartModel.objects.select_related().get(user=request.user)
        cartitems = CartItemsModel.objects.filter(cart__user=request.user)
        
        amount = 0
        for i in cartitems:
            amount = ceil(amount + (i.food_item.price * i.quantity))
        
        # amount = int(request.POST.get('total-price'))
        data = { "amount": amount * 100, "currency": "INR", "receipt": "order_rcptid_11" }
        razorpay_order = client.order.create(data=data) # Amount is in currency subunits. Default currency is INR. Hence, 50000 refers to 50000 paise
        
        order = Order.objects.create(user=request.user,amount=amount,provider_order_id=razorpay_order["id"])
        order.save()
        cart = CartModel.objects.get(user=request.user)
        cart_items = cart.cartitems.all()
        
        for item in cart_items:
            food_item = item.food_item
            quantity = item.quantity
            order_items = OrderItems(order=order,food_item=food_item,quantity=quantity)
            order_items.save()

        callback_url = "http://" + "127.0.0.1:8000" + "/payments/success/"
        print(razorpay_order,"This is razorpay order......")
        return render(request,"payments_app/payments.html",{"order_id": razorpay_order['id'],
                                                            "amount": data["amount"],
                                                    "callback_url": callback_url,
                                                    "razorpay_key": settings.RAZORPAY_KEY_ID})
    
    return render(request,"payments_app/payments.html")

@csrf_exempt
def payment_success_view(request):
    if request.method == "POST":
        try: 
            razorpay_payment_id = request.POST.get('razorpay_payment_id')
            razorpay_order_id = request.POST.get('razorpay_order_id')
            razorpay_signature = request.POST.get('razorpay_signature')

            razorpay_verify = client.utility.verify_payment_signature({
                "razorpay_payment_id" : razorpay_payment_id,
                "razorpay_order_id" : razorpay_order_id,
                "razorpay_signature" : razorpay_signature
            })

            order = Order.objects.get(provider_order_id=razorpay_order_id)
            order.payment_id = razorpay_payment_id
            order.signature_id = razorpay_signature
            order.status = "success"

            order.save()

            if razorpay_verify:
                user = order.user
                cart_items = CartItemsModel.objects.filter(cart__user=user)
                cart_items.delete()
            print("successful")
            return render(request, "payments_app/success.html")
        
        except:
            print(request.POST)
            metadata = json.loads(request.POST.get("error[metadata]"))
            razorpay_order_id = metadata.get("order_id")
            order = Order.objects.get(provider_order_id=razorpay_order_id)
            order.status = "failure"
            order.save()
            messages.error(request,"Payment was not completed. Please Try again.")
            return redirect('cart')
    return None

def display_order_view(request):
    if request.method == "GET":
        orders = Order.objects.select_related().filter(user=request.user) \
                            .exclude(status="pending").order_by("id")
        
        order_items_list = []

        for order in orders:
            order_items = {}
            items = order.orderitems.all()
            order_items[order] = items
            order_items_list.append(order_items)

        paginator = Paginator(order_items_list,6)

        page_number = request.GET.get("page")
        print(page_number)
        page_obj = paginator.get_page(page_number)

        return render(request, "payments_app/orders.html", {'page_obj':page_obj})


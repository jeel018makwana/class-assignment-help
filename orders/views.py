from django.shortcuts import render

def my_orders(request):
    return render(request, "orders/my_orders.html")
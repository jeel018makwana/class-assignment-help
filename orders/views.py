from django.shortcuts import render

def my_orders(request):
    return render(request, "orders/my_orders.html")

def submit_order(request):
    return render(request, "coming_soon.html", {"title": "Submit order"})
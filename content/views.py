from django.shortcuts import render

def home(request):
    return render(request, "content/home.html")

def services(request):
    return render(request, "coming_soon.html", {"title": "Services"})

def pricing(request):
    return render(request, "coming_soon.html", {"title": "Pricing"})

def faqs(request):
    return render(request, "coming_soon.html", {"title": "FAQs"})
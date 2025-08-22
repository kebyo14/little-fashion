from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def faq(request):
    return render(request, 'faq.html')

def products(request):
    return render(request, 'products.html')

def product_detail(request):
    return render(request, 'product-detail.html')

def sign_in(request):
    return render(request, 'sign-in.html')

def sign_up(request):
    return render(request, 'sign-up.html')

def contact(request):
    return render(request, 'contact.html')

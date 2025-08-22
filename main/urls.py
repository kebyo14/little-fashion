from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'), 
    path('about/', views.about, name='about'), 
    path('faq/', views.faq, name='faq'),  
    path('products/', views.products, name='products'),  
    path('product-detail/', views.product_detail, name='product_detail'), 
    path('sign-in/', views.sign_in, name='sign_in'),  
    path('sign-up/', views.sign_up, name='sign_up'),  
    path('contact/', views.contact, name='contact'),  
]

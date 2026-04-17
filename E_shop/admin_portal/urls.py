from django.urls import path
from . import views

urlpatterns = [
    path('', views.admin_dashboard, name='admin_dashboard'),
    path('login/', views.admin_login, name='admin_login'),
    path('logout/', views.admin_logout, name='admin_logout'),
    
    # Products
    path('products/', views.product_list, name='product_list'),
    path('products/add/', views.product_add, name='product_add'),
    path('products/edit/<int:pk>/', views.product_edit, name='product_edit'),
    path('products/delete/<int:pk>/', views.product_delete, name='product_delete'),
    
    # Categories
    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.category_add, name='category_add'),
    path('categories/edit/<int:pk>/', views.category_edit, name='category_edit'),
    path('categories/delete/<int:pk>/', views.category_delete, name='category_delete'),
    
    # Brands
    path('brands/', views.brand_list, name='brand_list'),
    path('brands/add/', views.brand_add, name='brand_add'),
    path('brands/edit/<int:pk>/', views.brand_edit, name='brand_edit'),
    path('brands/delete/<int:pk>/', views.brand_delete, name='brand_delete'),
    
    # Colours
    path('colours/', views.colour_list, name='colour_list'),
    path('colours/add/', views.colour_add, name='colour_add'),
    path('colours/edit/<int:pk>/', views.colour_edit, name='colour_edit'),
    path('colours/delete/<int:pk>/', views.colour_delete, name='colour_delete'),
    
    # Filter Prices
    path('price-filters/', views.filter_price_list, name='filter_price_list'),
    path('price-filters/add/', views.filter_price_add, name='filter_price_add'),
    path('price-filters/delete/<int:pk>/', views.filter_price_delete, name='filter_price_delete'),
    
    # Orders
    path('orders/', views.order_list, name='order_list'),
    path('orders/view/<int:pk>/', views.order_view, name='order_view'),
    path('orders/update/<int:pk>/', views.order_update, name='order_update'),
    
    # Users
    path('users/', views.user_list, name='user_list'),
    
    # Contact Us
    path('contacts/', views.contact_list, name='contact_list'),
    path('contacts/view/<int:pk>/', views.contact_view, name='contact_view'),
    path('contacts/delete/<int:pk>/', views.contact_delete, name='contact_delete'),
    
    # Feedback
    path('feedback/', views.feedback_list, name='feedback_list'),
    path('feedback/view/<int:pk>/', views.feedback_view, name='feedback_view'),
    path('feedback/delete/<int:pk>/', views.feedback_delete, name='feedback_delete'),
]
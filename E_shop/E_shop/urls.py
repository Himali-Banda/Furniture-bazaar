
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from .views import *
from django.conf.urls.static import static
from .views import export_to_excel
from django.contrib.auth import views as auth_views
from .views import import_from_excel



from.import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('admin-portal/', include('admin_portal.urls')),
    path('',views.HOME,name='home'),
    path('base/',views.BASE,name='base'),
    path('products/',views.PRODUCT,name='products'),
    path('products/<int:id>/',views.PRODUCT_DETAIL_PAGE,name='product_detail'),

    path('search/',views.SEARCH,name='search'),
    path('contact/',views.Contact_Page,name='contact'),
    
    path('reset_password/', auth_views.PasswordResetView.as_view(template_name='Registration/password_reset.html'), name="reset_password"), 
    path('reset_password_sent/', auth_views.PasswordResetDoneView.as_view(template_name='Registration/password_reset_done.html'), name="password_reset_done"), 
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='Registration/password_reset_confirm.html'), name="password_reset_confirm"), 
    path('reset_password_complete/', auth_views.PasswordResetCompleteView.as_view(template_name='Registration/password_reset_complete.html'), name="password_reset_complete"),
    path('register/',views.HandleRegister,name='register'),
    path('login/',views.HandleLogin,name='login'),
    path('logout/',views.HandleLogout,name='logout'),

    path('verify-otp/',views.verify_otp,name='verify_otp'),
    path('resend-otp/',views.resend_otp,name='resend_otp'),
    path('google-login/',views.social_login, {'provider': 'google'}, name='google_login'),
    path('facebook-login/',views.social_login, {'provider': 'facebook'}, name='facebook_login'),
    path('instagram-login/',views.social_login, {'provider': 'instagram'}, name='instagram_login'),


    #cart
    path('cart/add/<int:id>/', views.cart_add, name='cart_add'),
    path('cart/item_clear/<int:id>/', views.item_clear, name='item_clear'),
    path('cart/item_increment/<int:id>/',
         views.item_increment, name='item_increment'),
    path('cart/item_decrement/<int:id>/',
         views.item_decrement, name='item_decrement'),
    path('cart/cart_clear/', views.cart_clear, name='cart_clear'),
    path('cart/cart-detail/',views.cart_detail,name='cart_detail'),
    path('cart/checkout/',views.Check_out,name='checkout'),

    path('cart/checkout/placeorder',views.PLACE_ORDER,name='place_order'),

    path('success',views.success,name='success'),

    path('thank-you/',views.success,name='thank_you'),

    path('Your_Order',views.Your_Order,name='your_order'),
    path('order-tracking/', views.order_tracking, name='order_tracking'),
    path('order-tracking/<int:order_id>/', views.order_tracking, name='order_tracking_detail'),



    path('export/', export_to_excel, name='export_to_excel'),
    path('import/',views.import_from_excel, name='import_from_excel'),
 
    path('viewCategory/',views.viewCategory,name="viewCategory"),
#     path('addCategory/',views.addCategory,name="addCategory"),
    path('deleteCategory/<id>',views.deleteCategory,name="deleteCategory"),
    path('updateCategory/<id>',views.updateCategory,name="updateCategory"),
    path('bulkUpload/',views. bulk_upload,name='bulkUpload'),
    path('download_csv',views.download_csv,name="download_csv"),

    path('editProfile/',views.edit_profile ,name='editProfile'),

    path('generate-pdf/', views.generate_pdf, name='generate_pdf'),

    path('feedback/',views.Feed_back,name='feedback'),

    path('map/',views.Map,name='map'),

    # Wishlist URLs
    path('wishlist/add/<int:id>/', views.wishlist_add, name='wishlist_add'),
    path('wishlist/', views.wishlist_view, name='wishlist_view'),
    path('wishlist/remove/<int:id>/', views.wishlist_remove, name='wishlist_remove'),
    path('wishlist/clear/', views.wishlist_clear, name='wishlist_clear'),
    path('wishlist/add-to-cart/<int:id>/', views.wishlist_add_to_cart, name='wishlist_add_to_cart'),
    path('wishlist/count/', views.wishlist_count, name='wishlist_count'),

    

    


] + static(settings.MEDIA_URL,document_root = settings.MEDIA_ROOT)


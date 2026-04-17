from django.contrib import admin

# Register your models here.
from.models import *

class ImageTublerinline(admin.TabularInline):
    model = Images

class TagTublerinline(admin.TabularInline):
    model = Tag

class ProductAdmin(admin.ModelAdmin):
    inlines = [ImageTublerinline,TagTublerinline]


class OrderItemTublerinline(admin.TabularInline):
    model= OrderItem

class OrderAdmin(admin.ModelAdmin):
    inlines = [OrderItemTublerinline]
    list_display = ['id', 'firstname', 'phone', 'email', 'status', 'paid', 'date']
    search_fields = ['firstname', 'email', 'payment_id', 'id']
    list_filter = ['status', 'paid', 'date']
    readonly_fields = ['id', 'user', 'firstname', 'lastname', 'contry', 'address', 'city', 'state', 'postcode', 'phone', 'email', 'amout', 'payment_id', 'paid', 'date']
    
    fieldsets = (
        ('Order Information', {
            'fields': ('id', 'user', 'firstname', 'lastname', 'email', 'phone', 'date')
        }),
        ('Shipping Address', {
            'fields': ('contry', 'address', 'city', 'state', 'postcode')
        }),
        ('Payment Information', {
            'fields': ('amout', 'payment_id', 'paid')
        }),
        ('Shipping & Tracking', {
            'fields': ('status', 'tracking_number', 'shipping_carrier', 'estimated_delivery', 'shipped_date', 'delivered_date')
        }),
    )



admin.site.register(Images)
admin.site.register(Tag)

admin.site.register(Categories)
admin.site.register(Brand)
admin.site.register(Colour)
admin.site.register(Filter_Price)
admin.site.register(Product,ProductAdmin)
admin.site.register(Contact_us)


admin.site.register(Order,OrderAdmin)
admin.site.register(OrderItem)
admin.site.register(Wishlist)
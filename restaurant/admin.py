from django.contrib import admin
from .models import Restaurant, MenuCategory, MenuItem, Cart, CartItem, Order, OrderItem


# Inline admin for menu items inside restaurant
class MenuItemInline(admin.TabularInline):
    model = MenuItem
    extra = 1


class MenuCategoryInline(admin.TabularInline):
    model = MenuCategory
    extra = 1


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('name', 'owner', 'address', 'created_at')
    search_fields = ('name', 'owner__username')
    inlines = [MenuCategoryInline, MenuItemInline]


@admin.register(MenuCategory)
class MenuCategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'restaurant')
    search_fields = ('title',)
    list_filter = ('restaurant',)


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'restaurant', 'category', 'price', 'available')
    list_filter = ('restaurant', 'available', 'category')
    search_fields = ('title', 'restaurant__name')
    list_editable = ('price', 'available')


class CartItemInline(admin.TabularInline):
    model = CartItem
    extra = 0


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('user', 'created_at', 'updated_at')
    search_fields = ('user__username',)
    inlines = [CartItemInline]


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('cart', 'menu_item', 'quantity')
    list_filter = ('cart', 'menu_item')


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'restaurant', 'total_amount', 'status', 'created_at')
    list_filter = ('status', 'restaurant')
    search_fields = ('user__username', 'restaurant__name')
    inlines = [OrderItemInline]


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('order', 'menu_item', 'quantity', 'price')
    list_filter = ('order', 'menu_item')

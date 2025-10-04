from django.urls import path
from . import views

app_name = 'restaurant'

urlpatterns = [
    path('', views.menu_list, name='menu_list'),

    # Cart
    path('cart/', views.view_cart, name='view_cart'),
    path('cart/add/<int:item_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/remove/<int:cart_item_id>/', views.remove_from_cart, name='remove_from_cart'),

    # Checkout
    path('checkout/', views.checkout, name='checkout'),
    path('order/success/<int:order_id>/', views.order_success, name='order_success'),

    # Restaurant owner dashboard
    path('dashboard/<int:restaurant_id>/', views.restaurant_dashboard, name='dashboard'),
]

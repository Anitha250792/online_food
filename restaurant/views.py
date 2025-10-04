from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST

from .models import Restaurant, MenuItem, Cart, CartItem, Order, OrderItem
from .forms import CheckoutForm


def menu_list(request):
    restaurants = Restaurant.objects.prefetch_related('menu_items')
    return render(request, 'restaurant/menu_list.html', {'restaurants': restaurants})


@login_required
def view_cart(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    return render(request, 'restaurant/cart.html', {'cart': cart})


@login_required
@require_POST
def add_to_cart(request, item_id):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    item = get_object_or_404(MenuItem, pk=item_id, available=True)
    cart_item, created = CartItem.objects.get_or_create(cart=cart, menu_item=item)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('restaurant:view_cart')


@login_required
@require_POST
def remove_from_cart(request, cart_item_id):
    cart_item = get_object_or_404(CartItem, pk=cart_item_id, cart__user=request.user)
    cart_item.delete()
    return redirect('restaurant:view_cart')


@login_required
def checkout(request):
    cart = get_object_or_404(Cart, user=request.user)

    if not cart.items.exists():
        return redirect('restaurant:menu_list')

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            # Enforce single-restaurant carts (taking first item’s restaurant)
            first_item = cart.items.first().menu_item
            order.restaurant = first_item.restaurant
            order.total_amount = cart.total()
            order.save()

            for ci in cart.items.all():
                OrderItem.objects.create(
                    order=order,
                    menu_item=ci.menu_item,
                    quantity=ci.quantity,
                    price=ci.menu_item.price
                )

            # Example: Mock payment - directly mark as completed
            order.status = 'C'
            order.save()

            cart.items.all().delete()
            return redirect('restaurant:order_success', order_id=order.id)
    else:
        form = CheckoutForm()

    return render(request, 'restaurant/checkout.html', {'cart': cart, 'form': form})


@login_required
def order_success(request, order_id):
    order = get_object_or_404(Order, pk=order_id, user=request.user)
    return render(request, 'restaurant/order_success.html', {'order': order})


# Restaurant dashboard for owners
@login_required
def restaurant_dashboard(request, restaurant_id):
    restaurant = get_object_or_404(Restaurant, pk=restaurant_id, owner=request.user)
    orders = restaurant.orders.order_by('-created_at')
    menu_items = restaurant.menu_items.all()
    return render(
        request,
        'restaurant/dashboard.html',
        {'restaurant': restaurant, 'orders': orders, 'menu_items': menu_items}
    )

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from cart.cart import Cart
from .models import Order, OrderItem
from .forms import CheckoutForm

@login_required
def checkout(request):
    cart = Cart(request)
    if len(cart) == 0:
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart_detail')

    initial_data = {}
    if hasattr(request.user, 'profile'):
        p = request.user.profile
        initial_data = {
            'full_name': request.user.get_full_name() or request.user.username,
            'email': request.user.email,
            'address': p.address,
            'city': p.city,
            'country': p.country,
            'phone': p.phone,
        }

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                user=request.user,
                full_name=form.cleaned_data['full_name'],
                email=form.cleaned_data['email'],
                address=form.cleaned_data['address'],
                city=form.cleaned_data['city'],
                postal_code=form.cleaned_data['postal_code'],
                country=form.cleaned_data['country'],
                phone=form.cleaned_data['phone'],
                total_amount=cart.get_total_price(),
                status='pending',
            )
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity'],
                )
                # Decrease stock
                product = item['product']
                product.stock = max(0, product.stock - item['quantity'])
                if product.stock == 0:
                    product.available = False
                product.save()

            cart.clear()
            messages.success(request, f'Order #{order.id} placed successfully! Thank you!')
            return redirect('order_detail', pk=order.id)
    else:
        form = CheckoutForm(initial=initial_data)

    return render(request, 'orders/checkout.html', {'form': form, 'cart': cart})

@login_required
def order_detail(request, pk):
    order = get_object_or_404(Order, pk=pk, user=request.user)
    return render(request, 'orders/order_detail.html', {'order': order})

@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'orders/order_list.html', {'orders': orders})

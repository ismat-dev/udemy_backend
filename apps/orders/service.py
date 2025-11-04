from .models import Order, OrderItem, Cart

def checkout_cart(user):
    cart = Cart.objects.get(owner=user)
    items = cart.items.all()

    if not items.exists():
        raise ValueError("Cart bush!")
    
    total = sum([item.total_price for item in items])
    order = Order.objects.create(owner=user, total_amount=total)

    order.items.set(items)
    order.save()

    cart.delete()

    return order
    
def make_payment(order, amount, method):
    order.is_paid = True
    order.save()
    return order

from django.shortcuts import render
from.models import Order, OrderItem
from django.shortcuts import render, get_object_or_404
# Create your views here.

def order_detail(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'new_order.html', {'order':order})
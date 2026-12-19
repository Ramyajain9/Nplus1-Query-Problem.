
from django.http import JsonResponse
from .models import Order

def get_orders(request):
    orders = Order.objects.select_related('customer').all()

    data = []

    for order in orders:
        data.append({
            'order_id': order.id,
            'customer_name': order.customer.name,
            'order_date': str(order.order_date)
        })

    return JsonResponse(data, safe=False)

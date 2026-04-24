from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Order
from .redis_client import r

@api_view(['POST'])
def create_order(request):
    item = request.data.get('item_name')
    quantity = request.data.get('quantity')

    order = Order.objects.create(
        item_name=item,
        quantity=quantity
    )

    # Push order ID to Redis queue
    r.rpush("order_queue", order.id)

    return Response({
        "message": "Order created",
        "order_id": order.id
    })

import time
from .redis_client import r
from .models import Order

def process_order(order):
    print(f"Processing order {order.id}")

    # Simulate processing delay
    time.sleep(2)

    # Simulate failure condition
    if order.quantity > 5:
        raise Exception("Simulated failure")

    order.status = "COMPLETED"
    order.save()


def start_worker():
    print("Worker started...")

    while True:
        order_id = r.lpop("order_queue")

        if not order_id:
            time.sleep(1)
            continue

        order = Order.objects.get(id=int(order_id))

        # Idempotency check
        if order.status == "COMPLETED":
            continue

        try:
            order.status = "PROCESSING"
            order.save()

            process_order(order)

        except Exception as e:
            print("Error:", e)

            order.retry_count += 1

            if order.retry_count < 3:
                print("Retrying...")
                r.rpush("order_queue", order.id)
            else:
                print("Failed after retries")
                order.status = "FAILED"

            order.save()

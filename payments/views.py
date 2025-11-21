import stripe
from django.conf import settings
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from orders.models import Order

stripe.api_key = settings.STRIPE_SECRET_KEY


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_checkout_session(request):
    try:
        order = Order.objects.get(user=request.user, paid=False)

        if order.total <= 0:
            return Response({"error": "Корзина пуста"}, status=400)

        session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            mode='payment',

            line_items=[
                {
                    "price_data": {
                        "currency": "usd",
                        "product_data": {
                            "name": f"Order #{order.id}",
                        },
                        "unit_amount": int(order.total * 100),  # в центах
                    },
                    "quantity": 1,
                }
            ],

            success_url="https://yourdomain.com/success",
            cancel_url="https://yourdomain.com/cancel",

            metadata={
                "order_id": order.id
            }
        )

        return Response({"checkout_url": session.url})

    except Order.DoesNotExist:
        return Response({"error": "Нет активного заказа"}, status=404)
from django.shortcuts import render

# Create your views here.

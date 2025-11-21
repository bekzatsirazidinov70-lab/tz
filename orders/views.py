from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Order, OrderItem
from .serializers import OrderSerializer, OrderItemSerializer
from products.models import Product


class OrderViewSet(viewsets.ModelViewSet):
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # показываем только заказы текущего пользователя
        return Order.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    # получить текущий НЕОПЛАЧЕННЫЙ заказ (корзина)
    @action(detail=False, methods=['get'])
    def current(self, request):
        order, created = Order.objects.get_or_create(
            user=request.user,
            paid=False
        )
        return Response(OrderSerializer(order).data)

    # добавить товар в корзину
    @action(detail=False, methods=['post'])
    def add_item(self, request):
        product_id = request.data.get('product_id')
        quantity = int(request.data.get('quantity', 1))

        product = Product.objects.get(id=product_id)

        order, _ = Order.objects.get_or_create(user=request.user, paid=False)

        # если товар уже есть — увеличиваем
        item, created = OrderItem.objects.get_or_create(
            order=order,
            product=product,
            defaults={'price': product.price}
        )

        if not created:
            item.quantity += quantity

        item.price = product.price
        item.save()

        # пересчёт суммы заказа
        order.total = sum(i.quantity * i.price for i in order.items.all())
        order.save()

        return Response(OrderSerializer(order).data)

    # удалить товар из корзины
    @action(detail=False, methods=['post'])
    def remove_item(self, request):
        item_id = request.data.get('item_id')
        order = Order.objects.get(user=request.user, paid=False)

        OrderItem.objects.filter(id=item_id, order=order).delete()

        order.total = sum(i.quantity * i.price for i in order.items.all())
        order.save()

        return Response(OrderSerializer(order).data)

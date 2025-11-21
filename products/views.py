from django.shortcuts import render
from rest_framework import generics, viewsets, permissions
from .models import Product, Category
from .serializers import ProductSerializer, CategorySerializer

# create, read, update, delete -> viewsets

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer
    permission_classes = (permissions.IsAuthenticatedOrReadOnly,)

class PublicProductListCreateAPIView(generics.ListCreateAPIView):
    queryset = Product.objects.filter(is_active=True)
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        return serializer.save()



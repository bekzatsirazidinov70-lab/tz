from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PublicProductListCreateAPIView, ProductViewSet

router = DefaultRouter()
router.register(r'products', ProductViewSet, basename='product')
urlpatterns = [
    path('v1/', include(router.urls)),
    path('public/products', PublicProductListCreateAPIView.as_view()),
]
from rest_framework.generics import ListAPIView
from django.shortcuts import render

from .models import Product
from .serializers import ProductSerializer

class ProductListAPIView(ListAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    # 🔍 Filtering
    search_fields = ['name', 'category']

    # ↕ Ordering
    ordering_fields = ['price', 'name']

    
def home(request):
    products = Product.objects.all()
    return render(request, 'products/index.html', {'products': products})

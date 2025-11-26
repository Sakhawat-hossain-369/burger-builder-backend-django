from django.shortcuts import render
from rest_framework import viewsets
from .models import User, Order
from .serializer import UserSerializer, OrderSerializer
from rest_framework.permissions import IsAuthenticated

# Create your views here.


class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer


class OrderViewSet(viewsets.ModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        queryset = self.queryset.filter(user=user)
        id = self.request.query_params.get('id', None)
        # if id is not None:
        #     queryset = queryset.filter(id=id)
        return queryset

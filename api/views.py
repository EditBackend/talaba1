from django.shortcuts import render

# Create your views here.

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from .models import Talaba, Aloqa, Teg
from .serializers import TalabaSerializer, AloqaSerializer, TegSerializer


class TalabaViewSet(viewsets.ModelViewSet):
    queryset = Talaba.objects.all()
    serializer_class = TalabaSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]



class AloqaViewSet(viewsets.ModelViewSet):
    queryset = Aloqa.objects.all()
    serializer_class = AloqaSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]



class TegViewSet(viewsets.ModelViewSet):
    queryset = Teg.objects.all()
    serializer_class = TegSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

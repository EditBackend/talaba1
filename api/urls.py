from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TalabaViewSet, AloqaViewSet, TegViewSet

router = DefaultRouter()
router.register(r'talabalar', TalabaViewSet)
router.register(r'aloqalar', AloqaViewSet)
router.register(r'teglar', TegViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

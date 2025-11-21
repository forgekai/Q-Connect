from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PreguntaViewSet, random_preguntas

router = DefaultRouter()
router.register(r'preguntas', PreguntaViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('preguntas/random/', random_preguntas),
]

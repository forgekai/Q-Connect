from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Pregunta
from .serializers import PreguntaSerializer
import random

class PreguntaViewSet(viewsets.ModelViewSet):
    queryset = Pregunta.objects.all()
    serializer_class = PreguntaSerializer


@api_view(["GET"])
def random_preguntas(request):
    preguntas = list(Pregunta.objects.all())
    random.shuffle(preguntas)
    serializer = PreguntaSerializer(preguntas, many=True)
    return Response(serializer.data)

from rest_framework import viewsets
from .models import pacientes
from .serializers import pacientesSerializer

class pacientesViewSet(viewsets.ModelViewSet):
    queryset = pacientes.objects.all()
    serializer_class = pacientesSerializer

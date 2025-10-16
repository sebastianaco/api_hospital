from rest_framework import serializers
from .models import pacientes

class pacientesSerializer(serializers.ModelSerializer):
    class Meta:
        model = pacientes
        fields = '__all__'



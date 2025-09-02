from django.shortcuts import render
from.models import Persona, Tarea 
from .serializers import PersonaSerializer, TareaSerializer 
from rest_framework import generics, viewsets


# CRUD Personas
class PersonaViewSet(viewsets.ModelViewSet):
    queryset = Persona.objects.all()
    serializer_class = PersonaSerializer

# CRUD Tareas
class TareaViewSet(viewsets.ModelViewSet):
    queryset = Tarea.objects.all()
    serializer_class = TareaSerializer

# Filtros
class PersonaByDocumento(generics.ListAPIView):
    serializer_class = PersonaSerializer

    def get_queryset(self):
        documento = self.kwargs['documento']
        return Persona.objects.filter(documento=documento)

class TareasByFechaLimite(generics.ListAPIView):
    serializer_class = TareaSerializer

    def get_queryset(self):
        fecha = self.kwargs['fecha']
        return Tarea.objects.filter(fecha_limite=fecha)

class TareasByRangoFecha(generics.ListAPIView):
    serializer_class = TareaSerializer

    def get_queryset(self):
        inicio = self.kwargs['inicio']
        fin = self.kwargs['fin']
        return Tarea.objects.filter(fecha_limite__range=[inicio, fin])

class TareasByPersona(generics.ListAPIView):
    serializer_class = TareaSerializer

    def get_queryset(self):
        documento = self.kwargs['documento']
        return Tarea.objects.filter(persona__documento=documento)
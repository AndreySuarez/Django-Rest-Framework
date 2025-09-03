from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    PersonaViewSet, TareaViewSet,
    PersonaByDocumento, TareasByFechaLimite,
    TareasByRangoFecha, TareasByPersona
)


router = DefaultRouter()
router.register(r'personas', PersonaViewSet)
router.register(r'tareas', TareaViewSet)

urlpatterns=[
    path('', include(router.urls)),
    path('personas/documento/<str:documento>/', PersonaByDocumento.as_view()),
    path('tareas/fecha/<str:fecha>/', TareasByFechaLimite.as_view()),
    path('tareas/rango/<str:inicio>/<str:fin>/', TareasByRangoFecha.as_view()),
    path('tareas/persona/<str:documento>/', TareasByPersona.as_view()),
]
from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from pacientes.views import pacientesViewSet

router = routers.DefaultRouter()
router.register(r'pacientes', pacientesViewSet)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]

from django.urls import path
from .api_views import TareaViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register("tareas", TareaViewSet, basename="tarea")

urlpatterns = router.urls
